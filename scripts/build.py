#!/usr/bin/env python3
"""Build offline, fixed-size HTML math cards from structured JSON."""
import argparse, json, re, xml.etree.ElementTree as ET
from pathlib import Path
from html import escape
from figures import FIGURES
from communication import review
from profiles import resolve, footer_html, english_leaks
from figures import render_figure
from parameterized_figures import render as render_parameterized
from figure_scene import render as render_scene
from math_checks import verify as verify_math
from symbolic_checks import verified_mathml
from teaching import verify_storyboards,verify_template
ROOT=Path(__file__).resolve().parents[1]
THEMES=json.loads((ROOT/'assets/themes.json').read_text())
MODES={'editorial','student-feed','parent-feed','classroom'}
PURPOSES={'hook','explain','example','practice','answer','recap','diagnosis','action'}
LAYOUTS={'cover','concept','derivation','comparison','methods','map','summary','visual'}
MATH_TAGS=set('math mrow mi mn mo mtext mfrac msqrt mroot msup msub msubsup mover munder munderover mtable mtr mtd mfenced mspace'.split())
MATH_ATTRS={'display':{'block','inline'},'mathvariant':{'normal','bold','italic','bold-italic','double-struck','script'},'stretchy':{'true','false'},'fence':{'true','false'},'separator':{'true','false'},'accent':{'true','false'},'accentunder':{'true','false'},'form':{'prefix','infix','postfix'}}
def require(ok,msg):
    if not ok: raise ValueError(msg)
def string(v,field,maxlen=300):
    require(isinstance(v,str) and 0<len(v.strip())<=maxlen, f'{field}: expected nonempty string up to {maxlen} characters')
    return escape(v)
def mathml(s):
    require(isinstance(s,str) and len(s)<=6000 and '<!' not in s and '<?' not in s,'invalid MathML')
    root=ET.fromstring(s)
    require(root.tag=='math','MathML root must be math (without namespace)')
    for e in root.iter():
        require(e.tag in MATH_TAGS,f'unsupported MathML element: {e.tag}')
        for k,v in e.attrib.items(): require(k in MATH_ATTRS and v in MATH_ATTRS[k],f'unsupported MathML attribute: {k}={v}')
    return ET.tostring(root,encoding='unicode',short_empty_elements=False)
def block_html(b):
    require(isinstance(b,dict) and set(b)<= {'title','text','math','tone','role'},'invalid block fields')
    tone=b.get('tone','neutral'); require(tone in ('neutral','accent','secondary'),'invalid block tone')
    require(b.get('role','neutral') in ('neutral','wrong','correct'),'invalid block role')
    out=f'<section class="block" data-tone="{tone}" data-role="{b.get("role","neutral")}"><h2>{string(b.get("title"),"block.title",60)}</h2>'
    if 'text' in b: out+=f'<p>{string(b["text"],"block.text",180)}</p>'
    if 'math' in b: out+=mathml(b['math'])
    require('text' in b or 'math' in b,'block requires text or math')
    return out+'</section>'
def card_html(c,n,total,d):
    require(isinstance(c,dict) and set(c)<= {'layout','theme','title','eyebrow','lead','formula','figure','figure_spec','figure_scene','math_checks','symbolic_claim','storyboard','caption','blocks','takeaway','purpose','cue','question_id','answer_to'},f'card {n}: unknown fields')
    if 'math_checks' in c:verify_math(c['math_checks'])
    layout=c.get('layout'); theme=c.get('theme',d.get('theme',resolve(d)['level']['theme'] if 'stage' in d else 'academic'))
    require(layout in LAYOUTS,f'card {n}: invalid layout'); require(theme in THEMES,f'card {n}: invalid theme')
    mode=d.get('mode','editorial'); purpose=c.get('purpose','explain')
    require(purpose in PURPOSES,'invalid purpose')
    tokens=THEMES[theme]; styles=';'.join(f'--{k}:{v}' for k,v in tokens.items() if k!='label')
    series=string(d['series'],'series',70); title=string(c.get('title'),'title',55)
    p=resolve(d); level=p['level']['en' if p['english'] else 'zh']; note=('Worked example' if p['content_type']=='exercise' else 'Math notes') if p['english'] else ('习题讲解' if p['content_type']=='exercise' else '数学笔记')
    out=f'<article class="card layout-{layout}" style="{styles}" data-layout="{layout}" data-theme="{theme}" data-mode="{mode}" data-purpose="{purpose}" data-platform="{p['platform']}" data-stage="{p['stage']}" data-language="{p['language']}" data-content-type="{p['content_type']}"><header><span>{series}</span><span>{level} · {note}</span></header><div class="content">'
    if 'eyebrow' in c: out+=f'<div class="eyebrow">{string(c["eyebrow"],"eyebrow",60)}</div>'
    out+=f'<h1>{title}</h1>'
    if 'lead' in c: out+=f'<p class="lead">{string(c["lead"],"lead",160)}</p>'
    require(not ('formula' in c and 'symbolic_claim' in c),'symbolic_claim generates its own formula')
    if 'symbolic_claim' in c:
        require(purpose!='practice','symbolic_claim displays a verified answer; use on explanation/answer pages')
        formula=f'<div class="formula">{mathml(verified_mathml(c["symbolic_claim"]))}</div>'
    else:formula=f'<div class="formula">{mathml(c["formula"])}</div>' if 'formula' in c else ''
    if layout!='visual': out+=formula
    figure_fields={'figure','figure_spec','figure_scene'} & set(c)
    require(len(figure_fields)<=1,'choose only one figure input')
    if figure_fields:
        if 'figure_scene' in c:
            svg=render_scene(c['figure_scene'],f"fig{n}",p["language"],practice=purpose=='practice')
        elif 'figure_spec' in c:
            spec=c['figure_spec']
            svg=render_parameterized(spec,f"fig{n}",p["language"])
            if purpose=='practice' and spec['kind'] in {'number-line','rmb','ruler','fraction-circle','area-grid','planting','inscribed-angle'}:
                require(spec.get('question') is True,'practice figure_spec requires question=true')
        else:
            require(isinstance(c['figure'],str) and c['figure'] in FIGURES,f'unknown diagram {c["figure"]}')
            svg=render_figure(c['figure'],f"fig{n}",p["language"])
        out+=f'<figure class="figure">{svg}'
        if 'caption' in c: out+=f'<figcaption>{string(c["caption"],"caption",120)}</figcaption>'
        out+='</figure>'
    else: require('caption' not in c,'caption requires figure')
    if layout=='visual': out+=formula
    blocks=c.get('blocks',[]); require(isinstance(blocks,list) and len(blocks)<=6,'blocks must be list (max 6)')
    if blocks: out+=f'<div class="blocks" data-count="{len(blocks)}">'+''.join(block_html(b) for b in blocks)+'</div>'
    if 'takeaway' in c: out+=f'<div class="takeaway"><b>{string(c.get("cue","Key idea" if p["english"] else "核心理解"),"cue",20)}</b>{string(c["takeaway"],"takeaway",150)}</div>'
    else: require('cue' not in c,'cue requires takeaway')
    for key in ('question_id','answer_to'):
        if key in c: string(c[key],key,40)
    return out+'</div>'+footer_html(p,n,total,d.get("footer"))+'</article>'
def build(d):
    require(isinstance(d,dict) and set(d)<= {'title','series','theme','footer','cards','mode','goal','platform','stage','language','content_type','curriculum','source','teaching_template'},'unknown deck fields')
    p=resolve(d)
    for key,maxlen in [('footer',80),('curriculum',100),('source',200)]:
        if key in d:string(d[key],key,maxlen)
    if p['english']:require(not english_leaks(d),'untranslated Chinese prose: '+', '.join(english_leaks(d)))
    require(d.get('mode','editorial') in MODES,'invalid mode')
    if 'goal' in d: string(d['goal'],'goal',120)
    require('series' in d,'missing series'); string(d['series'],'series',70)
    require(d.get('theme','academic') in THEMES,'invalid deck theme')
    cards=d.get('cards'); require(isinstance(cards,list) and 1<=len(cards)<=30,'expected 1–30 cards')
    verify_storyboards(cards);verify_template(d)
    content='\n'.join(card_html(c,i,len(cards),d) for i,c in enumerate(cards,1))
    result=review(d); require(result['status']!='FAIL','communication preflight: '+ '; '.join(result['errors']))
    template=(ROOT/'assets/template.html').read_text(); css=(ROOT/'assets/card.css').read_text()
    values={'TITLE':string(d.get('title'),'title',100),'CSS':css,'CARDS':content,'LANG':p['language'],'ARIA':'Math notes' if p['english'] else '数学笔记'}
    return re.sub(r'@@(TITLE|CSS|CARDS|LANG|ARIA)@@',lambda m:values[m.group(1)],template)
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('input',type=Path);p.add_argument('--out',required=True,type=Path);a=p.parse_args()
    try: result=build(json.loads(a.input.read_text(encoding='utf-8')))
    except (ValueError,KeyError,TypeError,ET.ParseError) as e: p.exit(2,f'Invalid input: {e}\n')
    a.out.parent.mkdir(parents=True,exist_ok=True);a.out.write_text(result,encoding='utf-8');print(a.out)
if __name__=='__main__':main()
