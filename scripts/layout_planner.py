#!/usr/bin/env python3
"""Conservative layout planning report; never edits or splits mathematical content."""
import argparse,json
from pathlib import Path
from communication import weight,visible_text
from profiles import resolve

def plan(deck):
    p=resolve(deck);mode=deck.get('mode','editorial')
    rows=[]
    for i,c in enumerate(deck['cards'],1):
        cover=c.get('layout')=='cover'
        budget=(80 if cover else min(150 if mode=='classroom' else 170,p['level']['page_budget']))+(25 if p['english'] else 0)
        if mode=='editorial':budget=210
        text=round(weight(visible_text(c)),1);blocks=len(c.get('blocks',[]));limit=1 if cover else p['level']['max_blocks']
        fig=any(k in c for k in ('figure','figure_spec','figure_scene'))
        formula=c.get('formula','')
        formula_weight=len(formula)
        issues=[]
        if text>budget:issues.append('text budget exceeded')
        if blocks>limit:issues.append('too many blocks')
        if fig and formula and (cover or blocks>=limit):issues.append('competing focal points')
        if formula_weight>900:issues.append('inspect complex MathML dimensions')
        rows.append({'page':i,'weighted_text':text,'budget':budget,'blocks':blocks,'max_blocks':limit,
                     'status':'REVIEW_SPLIT' if issues else 'WITHIN_HEURISTICS','issues':issues,
                     'recommendation':'Author split pages preserving assumptions, practice-answer adjacency and storyboard; run build/export' if issues else 'Run browser audit; no layout guarantee'})
    return {'scope':'heuristic suggestions only; no rewritten content or automatic page split','pages':rows}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('source',type=Path);a=p.parse_args()
    print(json.dumps(plan(json.loads(a.source.read_text(encoding='utf-8'))),ensure_ascii=False,indent=2))
if __name__=='__main__':main()
