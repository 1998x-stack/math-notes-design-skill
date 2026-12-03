"""Distribution identity, stage and locale; never infer exam board or translate by string substitution in prose."""
import json,re
from pathlib import Path
from html import escape
ROOT=Path(__file__).resolve().parents[1]
PROFILES=json.loads((ROOT/'assets/profiles.json').read_text(encoding='utf-8'))
def resolve(d):
    p={k:d.get(k,v) for k,v in PROFILES['defaults'].items()}
    for k,choices in [('platform',PROFILES['platforms']),('stage',PROFILES['stages']),('language',PROFILES['languages']),('content_type',PROFILES['content_types'])]:
        if not isinstance(p[k],str) or p[k] not in choices: raise ValueError(f'invalid {k}: {p[k]}')
    p['english']=p['language']!='zh-CN'
    p['brand']=PROFILES['platforms'][p['platform']];p['level']=PROFILES['stages'][p['stage']]
    return p

def brand_text(p):
    b=p['brand']; return f"{b['label_en' if p['english'] else 'label_zh']} · {b['name']} · {b['id_prefix']}{b['id']}"

def footer_html(p,n,total,legacy=None):
    b=p['brand'];label=b['label_en' if p['english'] else 'label_zh'];
    title=f' title="{escape(legacy,quote=True)}"' if legacy else ''
    return (f'<footer{title}><span class="brand"><span class="brand-platform">{escape(label)}</span>'
            f'<span class="brand-name" lang="zh-CN">{escape(b["name"])}</span>'
            f'<span class="brand-id" dir="ltr">{escape(b["id_prefix"]+b["id"])}</span></span>'
            f'<span class="page-index">{n:02d} / {total:02d}</span></footer>')

def english_leaks(d):
    # A single-language English deck must translate prose, formulas' mtext, and figure labels.
    # Chinese account names are injected separately and intentionally exempt.
    han=re.compile(r'[\u3400-\u9fff]'); found=[]
    def walk(x,path):
        if isinstance(x,str) and han.search(x):found.append(path)
        elif isinstance(x,list):
            for i,v in enumerate(x):walk(v,f'{path}[{i}]')
        elif isinstance(x,dict):
            for k,v in x.items():walk(v,f'{path}.{k}')
    for k in ['title','series','goal','cards','curriculum','source','footer']:
        if k in d:walk(d[k],k)
    return found
