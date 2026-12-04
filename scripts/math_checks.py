"""Structured formula applicability checks. Never infer a proof from a finite sample."""
import math
from fractions import Fraction

RULES={
 'division':('denominator',),
 'square-root':('radicand',),
 'logarithm':('argument','base'),
 'quadratic-formula':('a','b','c'),
 'conditional-probability':('event_probability',),
 'infinite-geometric-series':('ratio',),
 'rational-cancellation':('factor',),
 'inverse-sine':('argument',),
}
COUNTEREXAMPLES={
 'division':{'denominator':0},
 'square-root':{'radicand':-1},
 'logarithm':{'argument':1,'base':1},
 'quadratic-formula':{'a':0,'b':1,'c':1},
 'conditional-probability':{'event_probability':0},
 'infinite-geometric-series':{'ratio':1},
 'rational-cancellation':{'factor':0},
 'inverse-sine':{'argument':2}
}
def check(item):
    if not isinstance(item,dict) or set(item)!={'rule','values'} or item['rule'] not in RULES:raise ValueError('unknown math check')
    rule=item['rule'];v=item['values']
    if not isinstance(v,dict) or set(v)!=set(RULES[rule]):raise ValueError('invalid math check values')
    if any(type(x) not in (int,float) or not -1e6<=x<=1e6 for x in v.values()):raise ValueError('invalid numeric witness')
    # Exact rational arithmetic for finite decimal inputs avoids floating sign ambiguities.
    q={k:Fraction(str(x)) for k,x in v.items()}
    conditions={
      'division':lambda:q['denominator']!=0,
      'square-root':lambda:q['radicand']>=0,
      'logarithm':lambda:q['argument']>0 and q['base']>0 and q['base']!=1,
      'quadratic-formula':lambda:q['a']!=0 and q['b']**2-4*q['a']*q['c']>=0,
      'conditional-probability':lambda:0<q['event_probability']<=1,
      'infinite-geometric-series':lambda:abs(q['ratio'])<1,
      'rational-cancellation':lambda:q['factor']!=0,
      'inverse-sine':lambda:-1<=q['argument']<=1,
    }
    passed=conditions[rule]()
    return {'rule':rule,'status':'PASS' if passed else 'FAIL','scope':'real-number numeric applicability only',
            'counterexample_if_condition_omitted':COUNTEREXAMPLES[rule]}

def verify(items):
    if not isinstance(items,list) or not 1<=len(items)<=16:raise ValueError('math_checks expects 1–16 checks')
    rows=[check(x) for x in items]
    if any(row['status']=='FAIL' for row in rows):raise ValueError('math applicability failed: '+', '.join(r['rule'] for r in rows if r['status']=='FAIL'))
    return rows
