#!/usr/bin/env python3
"""Verify page-level figure and teaching structure across two languages × three platforms.
Not a semantic equivalence checker for translated prose or MathML."""
import argparse,json,xml.etree.ElementTree as ET
from pathlib import Path
from profiles import resolve
from parameterized_figures import validate
from figure_scene import prepare
from math_checks import verify as verify_math
from symbolic_checks import verified_mathml
from teaching import verify_storyboards,verify_template
from figures import FIGURES

PLATFORMS={'xiaohongshu','douyin','wechat'}

def math_structure(source):
    """Keep symbolic tokens/structure, ignore translated mtext prose only."""
    if source is None:return None
    root=ET.fromstring(source)
    def walk(e):
        return (e.tag,tuple(sorted(e.attrib.items())),'' if e.tag=='mtext' else (e.text or '').strip(),
                tuple(walk(c) for c in e))
    return walk(root)

def signature(deck):
    p=resolve(deck)
    verify_storyboards(deck['cards']);verify_template(deck)
    cards=[]
    for c in deck['cards']:
        if 'math_checks' in c:verify_math(c['math_checks'])
        if 'symbolic_claim' in c:verified_mathml(c['symbolic_claim'])
        if 'figure_spec' in c:
            validate(c['figure_spec'])
        if 'figure_scene' in c:prepare(c['figure_scene'],practice=c.get('purpose')=='practice')
        if 'figure' in c and c['figure'] not in FIGURES:raise ValueError('unknown figure')
        page={k:c.get(k) for k in ('layout','purpose','figure','figure_spec','figure_scene','math_checks','symbolic_claim','storyboard','question_id','answer_to')}
        page['theme']=c.get('theme',deck.get('theme',p['level']['theme']))
        page['formula']=math_structure(c.get('formula'))
        page['block_math']=[math_structure(b['math']) for b in c.get('blocks',[]) if 'math' in b]
        cards.append(page)
    return {'stage':p['stage'],'content_type':p['content_type'],'mode':deck.get('mode','editorial'),
            'theme':deck.get('theme',p['level']['theme']),'teaching_template':deck.get('teaching_template'),'cards':cards}

def check(decks):
    if len(decks)!=6:raise ValueError('expected exactly six variants')
    identities=set();base=signature(decks[0]);by_language={}
    for d in decks:
        p=resolve(d)
        identity=('en' if p['english'] else 'zh-CN',p['platform'])
        if identity in identities:raise ValueError(f'duplicate variant {identity}')
        identities.add(identity)
        if signature(d)!=base:raise ValueError(f'figure, formula or teaching structure drift: {identity}')
        # Platform changes affect branding only; same-language source content must match.
        content={k:v for k,v in d.items() if k not in ('platform','footer','language')}
        if identity[0] in by_language and by_language[identity[0]]!=content:
            raise ValueError(f'same-language content drift: {identity}')
        by_language[identity[0]]=content
    if identities!={(lang,platform) for lang in ('zh-CN','en') for platform in PLATFORMS}:
        raise ValueError('incomplete variant set')
    return {'status':'PASS','variants':6,'scope':'figure parameters, symbolic MathML structure, page structure and same-language source parity; cross-language prose semantics unverified'}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('files',nargs=6,type=Path);a=p.parse_args()
    try:print(json.dumps(check([json.loads(f.read_text(encoding='utf-8')) for f in a.files]),ensure_ascii=False))
    except (ValueError,KeyError,TypeError,ET.ParseError) as e:p.exit(2,f'Invalid variants: {e}\n')

if __name__=='__main__':main()
