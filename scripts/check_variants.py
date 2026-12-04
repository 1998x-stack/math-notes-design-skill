#!/usr/bin/env python3
"""Verify page-level figure and teaching structure across two languages × three platforms.
Not a semantic equivalence checker for translated prose or MathML."""
import argparse,json
from pathlib import Path
from profiles import resolve
from parameterized_figures import validate
from figures import FIGURES

PLATFORMS={'xiaohongshu','douyin','wechat'}

def signature(deck):
    p=resolve(deck)
    cards=[]
    for c in deck['cards']:
        if 'figure_spec' in c:
            validate(c['figure_spec'])
        if 'figure' in c and c['figure'] not in FIGURES:raise ValueError('unknown figure')
        cards.append({k:c.get(k) for k in ('layout','purpose','figure','figure_spec','question_id','answer_to')})
    return {'stage':p['stage'],'content_type':p['content_type'],'mode':deck.get('mode','editorial'),
            'theme':deck.get('theme',p['level']['theme']),'cards':cards}

def check(decks):
    if len(decks)!=6:raise ValueError('expected exactly six variants')
    identities=set();base=signature(decks[0])
    for d in decks:
        p=resolve(d)
        identity=('en' if p['english'] else 'zh-CN',p['platform'])
        if identity in identities:raise ValueError(f'duplicate variant {identity}')
        identities.add(identity)
        if signature(d)!=base:raise ValueError(f'figure or teaching structure drift: {identity}')
    if identities!={(lang,platform) for lang in ('zh-CN','en') for platform in PLATFORMS}:
        raise ValueError('incomplete variant set')
    return {'status':'PASS','variants':6,'scope':'figure parameters and page structure only'}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('files',nargs=6,type=Path);a=p.parse_args()
    try:print(json.dumps(check([json.loads(f.read_text(encoding='utf-8')) for f in a.files]),ensure_ascii=False))
    except (ValueError,KeyError,TypeError) as e:p.exit(2,f'Invalid variants: {e}\n')

if __name__=='__main__':main()
