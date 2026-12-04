"""Opt-in storyboard and difficulty checks. Existing decks remain compatible."""
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
TEMPLATES=json.loads((ROOT/'assets/teaching-templates.json').read_text(encoding='utf-8'))

def verify_storyboards(cards):
    groups={}
    for i,c in enumerate(cards):
        key=c.get('storyboard')
        if key is None:continue
        scene=c.get('figure_scene')
        if not isinstance(key,str) or not key or len(key)>40 or not scene or 'step' not in scene:raise ValueError('storyboard requires ID and explicit scene step')
        core={k:v for k,v in scene.items() if k!='step'}
        if key in groups:
            old,step,index=groups[key]
            if core!=old or scene['step']<=step or i!=index+1:raise ValueError('storyboard geometry drift, non-increasing step or non-contiguous pages: '+key)
        groups[key]=(core,scene['step'],i)

def verify_template(deck):
    name=deck.get('teaching_template')
    if name is None:return
    if name not in TEMPLATES:raise ValueError('unknown teaching template')
    cards=deck['cards'];purposes=[c.get('purpose') for c in cards];t=TEMPLATES[name]
    cursor=0
    for role in purposes:
        if cursor<len(t['sequence']) and role==t['sequence'][cursor]:cursor+=1
    if cursor!=len(t['sequence']):raise ValueError('teaching template required sequence: '+', '.join(t['sequence']))
    if not t['min_cards']<=len(cards)<=t['max_cards']:raise ValueError('teaching template page budget')
