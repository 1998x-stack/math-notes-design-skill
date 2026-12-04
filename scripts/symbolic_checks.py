#!/usr/bin/env python3
"""Bounded real symbolic claims; strict JSON AST, domain-first validation, isolated CAS."""
import argparse,json,re,subprocess,sys
from functools import lru_cache
from pathlib import Path
from html import escape

OPS={'add':(2,8),'mul':(2,8),'sub':(2,2),'div':(2,2),'neg':(1,1),'pow':(2,2),
     'sqrt':(1,1),'abs':(1,1),'sin':(1,1),'cos':(1,1),'tan':(1,1),
     'exp':(1,1),'log':(1,1),'asin':(1,1),'acos':(1,1),'atan':(1,1)}
KINDS={'identity','derivative','antiderivative','definite-integral','equation-solutions','inequality','counterexample'}
MAX_BYTES=16000
MAX_NODES=96
MAX_DEPTH=12
TIMEOUT=12

class Unknown(Exception):pass
class Invalid(ValueError):pass

def require(ok,msg):
    if not ok:raise Invalid(msg)

def validate(c):
    require(isinstance(c,dict),'claim must be object')
    k=c.get('kind');require(isinstance(k,str) and k in KINDS,'unknown claim kind')
    expected={'kind','variables','domain','lhs','rhs'} if k!='equation-solutions' else {'kind','variables','domain','lhs','rhs','solutions'}
    if k in ('identity','inequality','counterexample') and 'assumptions' in c:expected.add('assumptions')
    if k in ('inequality','counterexample'):expected.add('relation')
    if k=='counterexample':expected.add('witness')
    require(set(c)==expected,'unknown or missing claim fields')
    vs=c['variables'];require(isinstance(vs,list) and 1<=len(vs)<=3 and all(isinstance(x,str) and re.fullmatch('[a-z]',x) and x!='e' for x in vs),'one to three variable letters, excluding e')
    require(len(set(vs))==len(vs),'duplicate variable')
    if k not in ('identity','inequality','counterexample'):require(len(vs)==1,'calculus/equations require one variable')
    d=c['domain'];require(isinstance(d,dict),'domain object required')
    require(d.get('kind') in ('real','interval'),'unknown domain')
    expected={'kind','exclude'} if d['kind']=='real' else {'kind','lower','upper','left_open','right_open','exclude'}
    require(set(d)==expected,'missing/unknown domain fields')
    def rational(x):
        require(type(x) is int and abs(x)<=1000000 or isinstance(x,str) and re.fullmatch(r'-?[0-9]{1,6}/[1-9][0-9]{0,5}',x) is not None,'bounds/exclusions must be bounded integer or rational string')
    require(isinstance(d['exclude'],list) and len(d['exclude'])<=12,'exclude list')
    for x in d['exclude']:rational(x)
    if d['kind']=='interval':
        rational(d['lower']);rational(d['upper'])
        require(type(d['left_open']) is bool and type(d['right_open']) is bool,'interval endpoints require booleans')
    if len(vs)>1:require(d=={'kind':'real','exclude':[]},'multivariable claims require all-real domain')
    nodes=0
    def walk(t,depth,constant=False):
        nonlocal nodes
        nodes+=1;require(nodes<=MAX_NODES and depth<=MAX_DEPTH,'expression too complex')
        if type(t) is int:require(abs(t)<=1000000,'integer out of range');return
        if isinstance(t,str):
            require(t in ('pi','e') or not constant and t in vs,'unknown variable/constant');return
        require(isinstance(t,list) and len(t)>=2 and isinstance(t[0],str) and t[0] in OPS,'unknown expression operation')
        op=t[0];a=t[1:];lo,hi=OPS[op];require(lo<=len(a)<=hi,'wrong operation arity')
        if op=='pow':require(type(a[1]) is int and -8<=a[1]<=8,'power must be integer -8..8')
        for x in a:walk(x,depth+1,constant)
    walk(c['lhs'],0);walk(c['rhs'],0,constant=k=='definite-integral')
    if k in ('inequality','counterexample'):
        require(c['relation'] in (('lt','le','gt','ge','ne') if k=='inequality' else ('eq','ne','lt','le','gt','ge')),'invalid relation')
    if 'assumptions' in c:
        assumptions=c['assumptions']
        require(isinstance(assumptions,list) and 1<=len(assumptions)<=12,'assumptions list')
        for a in assumptions:
            require(isinstance(a,dict),'assumption object')
            if a.get('kind')=='integer':
                require(set(a)=={'kind','variable'} and a['variable'] in vs,'integer assumption')
            else:
                require(set(a)=={'kind','lhs','rhs'} and a['kind'] in ('eq','ne','lt','le','gt','ge'),'relation assumption')
                walk(a['lhs'],0);walk(a['rhs'],0)
    if k=='counterexample':
        w=c['witness'];require(isinstance(w,dict) and set(w)==set(vs),'complete witness required')
        for value in w.values():rational(value)
    if k=='equation-solutions':
        require(isinstance(c['solutions'],list) and len(c['solutions'])<=12,'finite solutions list')
        for x in c['solutions']:walk(x,0,True)
    if k=='definite-integral':require(d['kind']=='interval' and not d['exclude'] and not d['left_open'] and not d['right_open'],'definite integral requires closed finite interval without holes')
    return c

def mathml(c):
    """Render the original AST, not the simplified CAS expression."""
    def tag(t,v):return f'<{t}>{v}</{t}>'
    def row(*xs):return tag('mrow',''.join(xs))
    def mo(x):return tag('mo',escape(x))
    def mi(x):return tag('mi',escape(x))
    def mn(x):return tag('mn',escape(str(x)))
    def par(x):return row(mo('('),x,mo(')'))
    def atom(t):
        if type(t) is int:return row(mo('−'),mn(-t)) if t<0 else mn(t)
        if isinstance(t,str):return mi({'pi':'π','e':'e'}.get(t,t))
        op,*a=t
        z=[atom(x) for x in a]
        if op in ('add','mul','sub'):
            sep=mo({'add':'+','mul':'·','sub':'−'}[op])
            return par(row(*[v for i,x in enumerate(z) for v in ([sep,x] if i else [x])]))
        if op=='neg':return par(row(mo('−'),z[0]))
        if op=='div':return tag('mfrac',''.join(z))
        if op=='pow':return tag('msup',par(z[0])+z[1])
        if op=='sqrt':return tag('msqrt',z[0])
        if op=='abs':return row(mo('|'),z[0],mo('|'))
        return row(mi(op if op!='log' else 'ln'),par(z[0]))
    def rat(x):
        if isinstance(x,str):
            a,b=map(int,x.split('/'));return atom(['div',a,b])
        return atom(x)
    d=c['domain'];vs=c['variables'];x=mi(vs[0]);k=c['kind'];a,b=atom(c['lhs']),atom(c['rhs'])
    diff=lambda z:row(tag('mfrac',mi('d')+row(mi('d'),x)),par(z))
    glyph={'eq':'=','ne':'≠','lt':'<','le':'≤','gt':'>','ge':'≥'}
    if k=='identity':claim=row(a,mo('='),b)
    elif k=='inequality':claim=row(a,mo(glyph[c['relation']]),b)
    elif k=='counterexample':
        inverse={'eq':'ne','ne':'eq','lt':'ge','le':'gt','gt':'le','ge':'lt'}
        claim=row(a,mo(glyph[inverse[c['relation']]]),b)
    elif k=='derivative':claim=row(diff(a),mo('='),b)
    elif k=='antiderivative':claim=row(diff(b),mo('='),a)
    elif k=='definite-integral':claim=row(tag('msubsup',mo('∫')+rat(d['lower'])+rat(d['upper'])),a,mi('d'),x,mo('='),b)
    else:
        vals=mo(',').join(atom(v) for v in c['solutions'])
        claim=row(a,mo('='),b,mo('⇔'),x,mo('∈'),row(mo('{'),vals,mo('}')) if vals else row(a,mo('='),b,mo('⇔'),x,mo('∈'),mo('∅')))
    names=mo(',').join(mi(v) for v in vs)
    if d['kind']=='real':region=mi('ℝ') if len(vs)==1 else tag('msup',mi('ℝ')+mn(len(vs)))
    else:region=row(mo('(' if d['left_open'] else '['),rat(d['lower']),mo(','),rat(d['upper']),mo(')' if d['right_open'] else ']'))
    if d['exclude']:region=row(region,mo('∖'),mo('{'),mo(',').join(rat(v) for v in d['exclude']),mo('}'))
    condition=row(names,mo('∈'),region) if len(vs)==1 else row(mo('('),names,mo(')'),mo('∈'),region)
    rows=[claim,condition]
    for assumption in c.get('assumptions',[]):
        rows.append(row(mi(assumption['variable']),mo('∈'),mi('ℤ')) if assumption['kind']=='integer' else row(atom(assumption['lhs']),mo(glyph[assumption['kind']]),atom(assumption['rhs'])))
    if k=='counterexample':
        rows.append(row(*[v for i,(name,value) in enumerate(sorted(c['witness'].items())) for v in ([mo(',')] if i else [])+[mi(name),mo('='),rat(value)]]))
    return tag('math',tag('mtable',''.join(tag('mtr',tag('mtd',r)) for r in rows)))

def _prove(c):
    validate(c)
    if c['kind'] in ('inequality','counterexample') or 'assumptions' in c or c['kind']=='identity' and len(c['variables'])>1:
        from assumption_checks import prove
        return prove(c)
    import sympy as s
    from sympy.calculus.util import continuous_domain
    vs={v:s.Symbol(v,real=True) for v in c['variables']};x=next(iter(vs.values()))
    d=c['domain'];k=c['kind'];guards=[]
    def rat(v):
        if type(v) is int:return s.Integer(v)
        a,b=map(int,v.split('/'));return s.Rational(a,b)
    domain=s.S.Reals
    if d['kind']=='interval':
        lo,hi=rat(d['lower']),rat(d['upper']);require(lo<hi,'empty/reversed interval')
        domain=s.Interval(lo,hi,left_open=d['left_open'],right_open=d['right_open'])
    domain=domain-s.FiniteSet(*(rat(v) for v in d['exclude']))
    require(domain.is_empty is not True,'empty domain')
    def ast(t,smooth=False):
        if type(t) is int:return s.Integer(t)
        if isinstance(t,str):return s.pi if t=='pi' else s.E if t=='e' else vs[t]
        op,*args=t
        a=[ast(z,smooth) for z in args]
        # Record restrictions before any constructor can cancel a denominator or simplify.
        if op=='div':guards.append(('ne',a[1]))
        if op=='pow' and args[1]<=0:guards.append(('ne',a[0]))
        if op=='sqrt':guards.append(('gt' if smooth else 'ge',a[0]))
        if op=='log':guards.append(('gt',a[0]))
        if op=='tan':guards.append(('ne',s.cos(a[0])))
        if op in ('asin','acos'):
            guards.extend([('gt' if smooth else 'ge',1-a[0]),('gt' if smooth else 'ge',1+a[0])])
        if op=='abs' and smooth:
            # Exclude all zeros conservatively, even if some |g| are differentiable there.
            guards.append(('ne',a[0]))
        if op=='add':return s.Add(*a)
        if op=='mul':return s.Mul(*a)
        if op=='sub':return a[0]-a[1]
        if op=='neg':return -a[0]
        if op=='div':return a[0]/a[1]
        if op=='pow':return a[0]**a[1]
        return {'sqrt':s.sqrt,'abs':s.Abs,'sin':s.sin,'cos':s.cos,'tan':s.tan,
                'exp':s.exp,'log':s.log,'asin':s.asin,'acos':s.acos,'atan':s.atan}[op](a[0])
    lhs=ast(c['lhs'],smooth=k=='derivative');rhs=ast(c['rhs'],smooth=k=='antiderivative')
    sol=[ast(v) for v in c.get('solutions',[])]
    def result(status,reason,**extra):return dict(status=status,reason=reason,scope='declared real domain; CAS-backed bounded AST',**extra)
    def subset(a,b):
        q=a.is_subset(b)
        if q is True or q is False:return q
        z=a-b
        if z.is_empty is True:return True
        if z.is_empty is False:return False
        return None
    # A domain proof is required for every original AST guard.
    for op,g in guards:
        if g.has(s.zoo,s.nan,s.oo,-s.oo):return result('DISPROVED','nonfinite domain guard')
        if op=='ne' and g.is_zero is False or op=='gt' and g.is_positive is True or op=='ge' and g.is_nonnegative is True:continue
        if not g.free_symbols:
            q={'ne':g.is_zero,'gt':g.is_positive,'ge':g.is_nonnegative}[op]
            if (op=='ne' and q is True) or (op!='ne' and q is False):return result('DISPROVED','constant violates domain condition',condition=str(g))
            raise Unknown('constant guard undecidable')
        if len(vs)!=1:raise Unknown('nontrivial multivariable domain guard')
        if op=='ne':allowed=domain-s.solveset(g,x,domain=domain)
        else:
            rel=s.Gt(g,0) if op=='gt' else s.Ge(g,0)
            allowed=s.solve_univariate_inequality(rel,x,relational=False,domain=s.S.Reals)
        q=subset(domain,allowed)
        if q is False:return result('DISPROVED','declared domain contains invalid points',condition=str(g),relation=op,invalid_set=str(domain-allowed))
        if q is not True:raise Unknown('domain guard undecidable')
    for e in (lhs,rhs,*sol):
        if e.has(s.zoo,s.nan,s.oo,-s.oo):return result('DISPROVED','nonfinite expression')
        if not e.free_symbols and e.is_real is not True:raise Unknown('constant is not certified real')
        if len(vs)==1:
            q=subset(domain,continuous_domain(e,x,s.S.Reals))
            if q is False:return result('DISPROVED','expression not defined throughout declared domain')
            if q is not True:raise Unknown('continuous domain undecidable')
        elif not e.is_polynomial(*vs.values()):raise Unknown('multivariable proof limited to polynomials')
    if k in ('derivative','antiderivative'):
        if domain.is_open is not True:raise Unknown('derivative claim requires an open domain')
        diff=s.diff(lhs,x) if k=='derivative' else s.diff(rhs,x)
        # Smooth AST guards above establish differentiability by composition on
        # the open declared domain. CAS may introduce sign/Piecewise forms that
        # continuous_domain cannot handle; retain the original smooth domain.
        delta=diff-rhs if k=='derivative' else diff-lhs
    elif k=='definite-integral':
        value=s.integrate(lhs,(x,lo,hi))
        if value.has(s.Integral) or value.is_finite is not True:raise Unknown('integral unresolved')
        delta=value-rhs
    elif k=='equation-solutions':
        if any(v.free_symbols for v in sol):raise Invalid('solutions must be constants')
        actual=s.solveset(lhs-rhs,x,domain=domain)
        expected=s.FiniteSet(*sol)
        if actual.has(s.ConditionSet):raise Unknown('solution set unresolved')
        a,b=subset(actual,expected),subset(expected,actual)
        if a is True and b is True:return result('PROVED','complete solution sets agree',actual=str(actual))
        if a is False or b is False:return result('DISPROVED','solution set mismatch',actual=str(actual),claimed=str(expected))
        raise Unknown('solution-set equality undecidable')
    else:delta=lhs-rhs
    z=s.simplify(delta)
    if z==0:return result('PROVED','symbolic difference reduces to exact zero')
    if len(vs)==1 and z.free_symbols:
        # Domain-scoped identity: e.g. sign(x)/Abs(x)=1/x on R\\{0}.
        try:
            zeros=s.solveset(delta,x,domain=domain)
            if not zeros.has(s.ConditionSet) and subset(domain,zeros) is True:
                return result('PROVED','zero set contains the full declared domain')
        except (NotImplementedError,ValueError,TypeError,AttributeError):pass
    if not z.free_symbols and z.is_zero is False:return result('DISPROVED','nonzero exact difference',difference=str(z))
    # Exact rational witnesses only disprove. Never promote sampled agreement to proof.
    from itertools import product
    candidates=[s.Rational(i,j) for i,j in ((0,1),(1,1),(-1,1),(2,1),(-2,1),(1,2),(-1,2),(3,1))]
    if d['kind']=='interval':candidates.extend([lo,hi,(lo+hi)/2,(3*lo+hi)/4,(lo+3*hi)/4])
    for vals in product(candidates,repeat=len(vs)):
        if any(domain.contains(v) is not s.true for v in vals):continue
        p=dict(zip(vs.values(),vals));v=s.simplify(z.subs(p))
        if v.is_finite is True and v.is_real is True and v.is_zero is False:
            return result('DISPROVED','exact counterexample',witness={str(a):str(b) for a,b in p.items()},difference=str(v))
    raise Unknown('symbolic equality unresolved; sampling cannot prove equality')

def _worker(c):
    try:return _prove(c)
    except Invalid as e:return {'status':'INVALID','reason':str(e)}
    except (Unknown,NotImplementedError,ValueError,TypeError,AttributeError,ArithmeticError) as e:return {'status':'UNKNOWN','reason':str(e)[:300]}
    except ImportError:return {'status':'UNKNOWN','reason':'install requirements-symbolic.txt'}
    except Exception as e:return {'status':'UNKNOWN','reason':'CAS exception: '+type(e).__name__}

@lru_cache(maxsize=128)
def _isolated(payload):
    try:
        out=subprocess.run([sys.executable,str(Path(__file__).resolve()),'--worker'],input=payload,text=True,capture_output=True,timeout=TIMEOUT,check=False)
    except subprocess.TimeoutExpired:return {'status':'UNKNOWN','reason':'CAS time budget exceeded'}
    if out.returncode!=0:return {'status':'UNKNOWN','reason':'CAS worker exited without result'}
    try:return json.loads(out.stdout)
    except ValueError:return {'status':'UNKNOWN','reason':'CAS worker returned invalid result'}

def verify(claim):
    try:
        payload=json.dumps(claim,ensure_ascii=True,sort_keys=True,allow_nan=False,separators=(',',':'))
        require(len(payload)<=MAX_BYTES,'claim too large')
        validate(claim)
    except (ValueError,TypeError,RecursionError) as e:return {'status':'INVALID','reason':str(e)}
    return dict(_isolated(payload))

def verified_mathml(claim):
    verdict=verify(claim)
    if verdict['status']!='PROVED':raise ValueError('symbolic claim '+verdict['status']+': '+verdict['reason'])
    return mathml(claim)

def main():
    if sys.argv[1:]==['--worker']:
        try:
            import resource
            resource.setrlimit(resource.RLIMIT_CPU,(10,10))
            resource.setrlimit(resource.RLIMIT_AS,(1500*1024*1024,1500*1024*1024))
        except (ImportError,ValueError,OSError):pass
        print(json.dumps(_worker(json.loads(sys.stdin.read(MAX_BYTES+1))),ensure_ascii=False));return 0
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('claim',type=Path);a=p.parse_args()
    result=verify(json.loads(a.claim.read_text(encoding='utf-8')));print(json.dumps(result,ensure_ascii=False,indent=2));return int(result['status']!='PROVED')
if __name__=='__main__':raise SystemExit(main())
