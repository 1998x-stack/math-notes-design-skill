#!/usr/bin/env python3
"""Inventory every canonical topic; separate candidate routing from actual asset presence and validation."""
import argparse,json,subprocess,re
from collections import Counter,defaultdict
from pathlib import Path,PurePosixPath
from topic_router import recommend
from parameterized_figures import SPECS
from figures import FIGURES
from figure_scene import OBJECTS
from legacy_formula_audit import classify
from semantic_triage import classify_semantics

VARIANTS={(l,p) for l in ('zh-CN','en') for p in ('xiaohongshu','douyin','wechat')}
STRATEGIES={
 'geometry-construction':['point','segment','polygon','foot','midpoint','intersection','bisector','angle','right-angle','equal-mark','parallel-mark'],
 'coordinate-geometry':['point','segment','circle','function','intersection'],
 'function-tangent':['function','curve-point','tangent'],
 'solid-schematic':['cuboid','pyramid','cone','cylinder','triangular-prism','horizontal-section'],
 'statistical-diagram':['scatter','histogram','boxplot','cumulative-frequency'],
}
def read_topics(root):
    paths=sorted(Path(root).rglob('*.jsonl'))
    if not paths:raise ValueError('no canonical topic JSONL')
    seen=set();rows=[];counts={}
    for f in paths:
        count=0
        for i,line in enumerate(f.read_text(encoding='utf-8').splitlines(),1):
            if not line.strip():continue
            d=json.loads(line);id=d.get('id')
            if not isinstance(id,str) or not id or id in seen:raise ValueError(f'invalid/duplicate ID {id} at {f}:{i}')
            if not isinstance(d.get('title'),str) or not isinstance(d.get('domain'),str):raise ValueError(f'invalid canonical topic {id}')
            seen.add(id);rows.append(d);count+=1
        counts[f.relative_to(root).as_posix()]=count
    return rows,counts
def inventory(paths,ids):
    slots=defaultdict(set)
    for raw in paths:
        p=PurePosixPath(raw);parts=p.parts
        if not parts or parts[0]!='notes':continue
        # A canonical topic ID occurs as a directory component, not a substring.
        for i in range(1,len(parts)-3):
            if parts[i] not in ids:continue
            v=(parts[i+1],parts[i+2])
            if v not in VARIANTS:continue
            rel='/'.join(parts[i+3:])
            slots[(parts[i],v)].add(rel)
            break
    return slots
def stage(t):
    return 'a-level' if t.get('kind')=='a_level' or t['id'].startswith('ALE-') else t.get('stage','unknown')
def coverage(topics,asset_paths,source=None):
    ids={t['id'] for t in topics};slots=inventory(asset_paths,ids);rows=[]
    for t in topics:
        route=recommend(t);kind=route['model'];field=route['input']
        if field=='figure_spec':
            if kind not in SPECS:raise ValueError('stale preset route: '+str(kind))
            objects=[kind]
        elif field=='figure_scene':
            objects=STRATEGIES.get(kind,[kind])
            if any(k not in OBJECTS for k in objects):raise ValueError('stale scene route: '+str(kind))
        else:objects=[]
        variants=[]
        for lang,platform in sorted(VARIANTS):
            files=slots[(t['id'],(lang,platform))]
            pngs=sum(bool(re.fullmatch(r'png/card-\d+\.png',p)) for p in files)
            missing=[p for p in ('content.json','note.html','publication.json','review.md','png/manifest.json') if p not in files]
            if not pngs:missing.append('png/card-*.png')
            variants.append({'language':lang,'platform':platform,'files_present':not missing,'missing':missing,'png_count':pngs})
        formulas=t.get('formulas') or []
        n=sum(v['files_present'] for v in variants)
        rows.append({'id':t['id'],'title':t['title'],'title_en':t.get('title_en',''),'stage':stage(t),'domain':t['domain'],
                     'route_status':route['status'],'input':field,'model':kind,'candidate_objects':objects,'alternatives':route['alternatives'],
                     'visual_fit':'UNVERIFIED','formula_count':len(formulas),'symbolic_status':'LEGACY_FORMULAS_UNASSESSED' if formulas else 'NO_FORMULAS_LISTED',
                     'source_math_review_status':t.get('math_review_status','unknown'),'source_notes_status':t.get('notes_status','unknown'),
                     'complete_file_slots':n,'expected_slots':6,'asset_status':'ALL_SIX_FILES_PRESENT' if n==6 else 'PARTIAL_FILES' if n else 'NO_COMPLETE_FILE_SLOT',
                     'variants':variants})
    def group(records):
        return {'topics':len(records),'routes':dict(sorted(Counter(x['route_status'] for x in records).items())),
                'formula_topics':sum(x['formula_count']>0 for x in records),'formula_entries':sum(x['formula_count'] for x in records),
                'expected_slots':6*len(records),'complete_file_slots':sum(x['complete_file_slots'] for x in records),
                'all_six_file_topics':sum(x['complete_file_slots']==6 for x in records),'partial_file_topics':sum(0<x['complete_file_slots']<6 for x in records)}
    groups=lambda key:{k:group([x for x in rows if x[key]==k]) for k in sorted({x[key] for x in rows})}
    summary={'source_commit':source,'scope':'all canonical JSONL topics; routing is candidate only; assets are file-presence only; no claim of visual or math certification',
             **group(rows),'by_stage':groups('stage'),'by_domain':groups('domain'),
             'fixed_presets':len(FIGURES),'parameterized_models':len(SPECS),'scene_object_types':len(OBJECTS),
             'symbolic_claims_verified_from_legacy_formulas':0,
             'candidate_model_counts':dict(Counter(x['model'] for x in rows if x['model']).most_common()),
             'ambiguous_candidate_topics':sum(bool(x['alternatives']) for x in rows)}
    return rows,summary
def formula_inventory(topics):
    rows=[]
    for t in topics:
        for i,formula in enumerate(t.get('formulas') or [],1):
            rows.append({'topic_id':t['id'],'index':i,'stage':stage(t),'domain':t['domain'],'source_formula':formula,'semantic_triage':classify_semantics(formula),**classify(formula)})
    summary={'statuses':dict(sorted(Counter(r['status'] for r in rows).items())),
             'semantic_candidates':dict(sorted(Counter(r['semantic_triage']['candidate'] for r in rows).items())),
             'manual_hints':dict(sorted(Counter(r.get('hint','unknown') for r in rows if r['status']=='MANUAL_REQUIRED').items())),
             'review_flags':[{'topic_id':r['topic_id'],'index':r['index'],'source_formula':r['source_formula'],'status':r['status']} for r in rows if r['status'] in ('EXACT_NUMERIC_FALSE_REVIEW','UNDEFINED_NUMERIC_REVIEW','AMBIGUOUS_NOTATION_REVIEW')]}
    return rows,summary
def markdown(s):
    lines=['# Skill coverage inventory','',f"Source commit: \`{s['source_commit']}\`",'',s['scope'],'',
           f"Canonical topics: **{s['topics']}**; expected version slots: **{s['expected_slots']}**; complete file slots: **{s['complete_file_slots']}**.",
           f"Legacy formula entries: **{s['formula_entries']}** in **{s['formula_topics']}** topics. This scan does not perform or certify legacy symbolic conversion.",'',
           '| Stage | Topics | Specific candidate | Domain hint | Text/MathML | Complete file slots | All six files |',
           '|---|---:|---:|---:|---:|---:|---:|']
    for k,v in s['by_stage'].items():
        r=v['routes'];lines.append(f"| {k} | {v['topics']} | {r.get('REVIEW_CANDIDATE',0)} | {r.get('DOMAIN_HINT',0)} | {r.get('TEXT_OR_MATHML',0)} | {v['complete_file_slots']} | {v['all_six_file_topics']} |")
    lines+=['','## Domains without a specific title match','',
            '| Domain | Domain hint + text/MathML | Total |','|---|---:|---:|']
    for k,v in sorted(s['by_domain'].items(),key=lambda z:-(z[1]['topics']-z[1]['routes'].get('REVIEW_CANDIDATE',0))):
        lines.append(f"| {k} | {v['topics']-v['routes'].get('REVIEW_CANDIDATE',0)} | {v['topics']} |")
    lines+=['','No title match does not imply a new diagram is needed. Review topic objectives, formulas and existing assets before building a model.']
    if 'legacy_formula_screen' in s:
        lines+=['','## Exact numeric screening (not symbolic certification)','',
                '| Status | Entries |','|---|---:|']
        for k,v in s['legacy_formula_screen']['statuses'].items():lines.append(f'| {k} | {v} |')
        lines+=['','## Semantic candidates (editorial review required)','','| Candidate | Entries |','|---|---:|']
        for k,v in s['legacy_formula_screen']['semantic_candidates'].items():lines.append(f'| {k} | {v} |')
        lines+=['','Numeric false/undefined and ambiguous-notation flags require context review; they may be deliberate counterexamples or require explicit grouping. Other text remains manual.']
    return '\n'.join(lines)+'\n'
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('repo',type=Path);p.add_argument('--out',required=True,type=Path);a=p.parse_args()
    if subprocess.check_output(['git','-C',str(a.repo),'status','--porcelain','--untracked-files=all','--','data/topics'],text=True).strip():
        raise ValueError('canonical topic checkout is dirty; commit or use a clean snapshot')
    topics,counts=read_topics(a.repo/'data/topics')
    source=subprocess.check_output(['git','-C',str(a.repo),'rev-parse','HEAD'],text=True).strip()
    paths=subprocess.check_output(['git','-C',str(a.repo),'ls-tree','-r','--name-only','-z','HEAD','notes']).decode('utf-8').split('\0')
    rows,s=coverage(topics,paths,source);s['source_files']=counts
    formulas,s['legacy_formula_screen']=formula_inventory(topics)
    a.out.mkdir(parents=True,exist_ok=True)
    (a.out/'coverage.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in rows),encoding='utf-8')
    (a.out/'formula-audit.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in formulas),encoding='utf-8')
    (a.out/'summary.json').write_text(json.dumps(s,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    (a.out/'report.md').write_text(markdown(s),encoding='utf-8')
    print(json.dumps(s,ensure_ascii=False,separators=(',',':')))
if __name__=='__main__':main()
