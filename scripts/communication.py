"""Preflight for audience-specific decks. Rules are editorial proxies, not engagement predictions."""
import re, unicodedata, xml.etree.ElementTree as ET
from profiles import resolve

def weight(s):
    return sum(1 if unicodedata.east_asian_width(c) in ('W','F','A') else .55 for c in s if not c.isspace())

def visible_text(c):
    out=[c.get(k,'') for k in ('title','eyebrow','lead','caption','takeaway','cue')]
    for b in c.get('blocks',[]): out.extend([b.get('title',''),b.get('text','')]);out.append(''.join(ET.fromstring(b['math']).itertext()) if b.get('math') else '')
    if c.get('formula'):out.append(''.join(ET.fromstring(c['formula']).itertext()))
    return '\n'.join(out)

RISK=re.compile(r'必提\s*\d*\s*分|保证.{0,8}(提分|满分|上岸)|不看.{0,6}(后悔|吃亏)|再不.{0,8}(来不及|落后)|秒杀所有|点赞自取|评论区领答案|转发才能|\d+%\s*(的)?(学生|家长).{0,8}(不会|做错)|guaranteed?\s+(?:score|marks|grade|A\*)|(?:like|share|comment)\s+(?:to|for)\s+(?:unlock|get)\s+(?:the\s+)?(?:answer|solution)',re.I)

def review(d):
    profile=resolve(d); mode=d.get('mode','editorial');issues=[];warnings=[];pages=[]
    if mode=='editorial':return {'status':'SKIP','mode':mode,'errors':[],'warnings':['editorial mode: communication checks not applied'],'pages':[]}
    cards=d['cards'];pending={};seen=set();answered=set();
    def err(i,msg):issues.append(f'{i}: {msg}')
    if not d.get('goal','').strip():err('deck','missing observable goal')
    if not 2<=len(cards)<=30:err('deck','audience deck must have 2–30 cards (schema maximum)')
    elif len(cards)>9:warnings.append('deck: more than 9 cards; consider a shorter carousel without omitting mathematical conditions')
    if cards[0].get('layout')!='cover' or cards[0].get('purpose')!='hook':err(1,'first page must be an explicit cover/hook')
    if len({c.get('theme',d.get('theme',profile['level']['theme'] if 'stage' in d else 'academic')) for c in cards})>1:err('deck','single theme required in a lesson')
    if RISK.search(d.get('title','')+' '+d.get('goal','')):err('deck','potential misleading or manipulative claim')
    for i,c in enumerate(cards,1):
        purpose=c.get('purpose');text=visible_text(c);w=round(weight(text),1);tw=round(weight(c['title']),1);blocks=len(c.get('blocks',[]));limit=80 if i==1 else min(150 if mode=='classroom' else 170,profile['level']['page_budget']); limit+=25 if profile['english'] else 0
        if purpose not in {'hook','explain','example','practice','answer','recap','diagnosis','action'}:err(i,'explicit page purpose required')
        if i>1 and purpose=='hook':err(i,'hook reserved for first page')
        if tw>((22 if i==1 else 30) if profile['english'] else (16 if i==1 else 24)):err(i,'headline exceeds scan budget')
        if w>limit:err(i,f'weighted text {w} exceeds {limit}; split, not shrink')
        if blocks>(1 if i==1 else profile['level']['max_blocks']):err(i,'too many competing blocks')
        if not c.get('takeaway') or not c.get('cue'):err(i,'explicit labelled takeaway/action required')
        if i==1 and (not c.get('lead') or not c.get('eyebrow')):err(i,'cover requires audience/level context and concrete promise')
        if i==1 and (c.get('formula') or c.get('symbolic_claim')) and (c.get('figure') or c.get('figure_spec') or c.get('figure_scene')):err(i,'cover has two competing mathematical focal points')
        if RISK.search(text):err(i,'potential misleading or manipulative claim')
        if purpose=='practice':
            spec=c.get('figure_spec')
            if isinstance(spec,dict) and spec.get('kind') in {'number-line','rmb','ruler','fraction-circle','area-grid','planting','inscribed-angle'} and not spec.get('question'):
                err(i,'parameterized practice diagram must use question=true to withhold computed answer')
            elif isinstance(spec,dict) and spec.get('kind')!='clock' and not spec.get('question'):
                warnings.append(f'{i}: verify parameterized practice figure does not reveal the requested answer')
            q=c.get('question_id');
            if not q or q in seen:err(i,'practice requires unique question_id')
            else:pending[q]=i;seen.add(q)
            if c.get('answer_to'):err(i,'practice must not identify itself as answer')
        elif c.get('question_id'):err(i,'question_id only for practice')
        if purpose=='answer':
            q=c.get('answer_to')
            if not q or q not in pending:err(i,'answer must refer to a previous unanswered practice')
            else:
                if i!=pending[q]+1:err(i,'answer must immediately follow practice')
                del pending[q];answered.add(q)
        elif c.get('answer_to'):err(i,'answer_to only for answer')
        if i>1 and tw>18:warnings.append(f'{i}: inspect title scan speed')
        pages.append({'page':i,'purpose':purpose,'weighted_chars':w,'headline_weight':tw,'blocks':blocks,'budget':limit})
    if pending:err('deck','practice without answer: '+', '.join(pending))
    purposes={c.get('purpose') for c in cards}
    if mode in {'student-feed','classroom'}:
        if profile['content_type']=='notes' and not {'example','practice','answer'}<=purposes:err('deck','requires worked example, independent practice and feedback')
        if profile['content_type']=='exercise' and 'example' not in purposes:err('deck','exercise requires a worked example')
    if mode=='parent-feed' and not {'diagnosis','action'}<=purposes:err('deck','requires observable check and concrete supportive action')
    if cards[-1].get('purpose') not in {'answer','recap','action'}:err('deck','last card must provide feedback, recap or next step')
    return {'status':'FAIL' if issues else 'PASS','mode':mode,'errors':issues,'warnings':warnings,'pages':pages,'scope':'Proxy only; no audience comprehension, click rate, or teaching efficacy measured.'}

if __name__=='__main__':
    import argparse,json
    from pathlib import Path
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('source',type=Path);p.add_argument('--out',type=Path);a=p.parse_args()
    result=review(json.loads(a.source.read_text(encoding='utf-8')));s=json.dumps(result,ensure_ascii=False,indent=2)
    if a.out:a.out.parent.mkdir(parents=True,exist_ok=True);a.out.write_text(s+'\n',encoding='utf-8')
    print(s);raise SystemExit(result['status']=='FAIL')
