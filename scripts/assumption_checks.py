"""Conservative assumption-aware real claims. Called only inside bounded CAS worker."""
from itertools import product
from symbolic_checks import Invalid,Unknown,require

def prove(c):
    import sympy as s
    names=c['variables'];k=c['kind'];d=c['domain']
    def rat(x):return s.Rational(x)
    domain=s.S.Reals if d['kind']=='real' else s.Interval(rat(d['lower']),rat(d['upper']),left_open=d['left_open'],right_open=d['right_open'])
    if d['kind']=='interval':require(rat(d['lower'])<rat(d['upper']),'empty/reversed interval')
    domain=domain-s.FiniteSet(*(rat(v) for v in d['exclude']))
    def out(status,reason,**extra):return dict(status=status,reason=reason,scope='bounded real AST; declared assumptions',**extra)
    def expr(t,vs,guards):
        if type(t) is int:return s.Integer(t)
        if isinstance(t,str):return s.pi if t=='pi' else s.E if t=='e' else vs[t]
        op,*args=t;a=[expr(v,vs,guards) for v in args]
        if op=='div':guards.append(('ne',a[1]))
        if op=='pow' and args[1]<=0:guards.append(('ne',a[0]))
        if op=='sqrt':guards.append(('ge',a[0]))
        if op=='log':guards.append(('gt',a[0]))
        if op=='tan':guards.append(('ne',s.cos(a[0])))
        if op in ('asin','acos'):guards.extend([('ge',1-a[0]),('ge',1+a[0])])
        if op=='add':return s.Add(*a)
        if op=='mul':return s.Mul(*a)
        if op=='sub':return a[0]-a[1]
        if op=='div':return a[0]/a[1]
        if op=='neg':return -a[0]
        if op=='pow':return a[0]**a[1]
        return {'sqrt':s.sqrt,'abs':s.Abs,'sin':s.sin,'cos':s.cos,'tan':s.tan,'exp':s.exp,'log':s.log,'asin':s.asin,'acos':s.acos,'atan':s.atan}[op](a[0])
    def prop(op,e):
        return {'eq':lambda:e.is_zero,'ne':lambda:e.is_zero is False if e.is_zero is not None else None,
                'gt':lambda:e.is_positive,'ge':lambda:e.is_nonnegative,'lt':lambda:e.is_negative,'le':lambda:e.is_nonpositive}[op]()
    def finite(e):return e.is_real is True and e.is_finite is True
    def point_eval(t,vals):
        g=[];v=expr(t,vals,g)
        if any(not finite(x) or prop(op,x) is not True for op,x in g) or not finite(v):return None
        return v
    assumptions=c.get('assumptions',[])
    def allowed(vals):
        if any(domain.contains(v) is not s.true for v in vals.values()):return False
        for a in assumptions:
            if a['kind']=='integer':
                if vals[a['variable']].is_integer is not True:return False
            else:
                l=point_eval(a['lhs'],vals);r=point_eval(a['rhs'],vals)
                if l is None or r is None or prop(a['kind'],l-r) is not True:return False
        return True
    relation='eq' if k=='identity' else c['relation']
    def sample(vals):
        l=point_eval(c['lhs'],vals);r=point_eval(c['rhs'],vals)
        if l is None or r is None:return None
        return prop(relation,l-r)
    def witness(vals):return {v:str(x) for v,x in vals.items()}
    if k=='counterexample':
        vals={v:rat(c['witness'][v]) for v in names}
        if not allowed(vals):return out('DISPROVED','witness violates domain or assumptions')
        q=sample(vals)
        if q is None:
            g=[];expr(c['lhs'],vals,g);expr(c['rhs'],vals,g)
            if any(prop(op,e) is False for op,e in g):
                return out('DISPROVED','witness does not define both sides')
            raise Unknown('witness relation cannot be certified')
        return out('PROVED' if q is False else 'DISPROVED','exact counterexample' if q is False else 'witness does not refute relation',witness=witness(vals))
    candidates=list(map(s.Rational,[0,1,-1,2,-2,3,-3,'1/2','-1/2',4]))
    if d['kind']=='interval':
        lo,hi=rat(d['lower']),rat(d['upper']);candidates.extend([lo,hi,(lo+hi)/2])
    # A concrete satisfying point is mandatory, preventing vacuous proof under inconsistent hypotheses.
    feasible=None
    for values in product(dict.fromkeys(candidates),repeat=len(names)):
        vals=dict(zip(names,values))
        if not allowed(vals):continue
        if feasible is None:feasible=vals
        q=sample(vals)
        if q is False:return out('DISPROVED','exact counterexample',witness=witness(vals))
        if q is None:
            # A raw AST guard is false at an allowed exact point, or CAS cannot certify it.
            g=[]
            expr(c['lhs'],vals,g);expr(c['rhs'],vals,g)
            if any(prop(op,e) is False for op,e in g):return out('DISPROVED','original expression undefined at allowed point',witness=witness(vals))
        # Avoid spending all the CAS budget sampling a valid identity.
        if feasible is not None:break
    if feasible is None:raise Unknown('no certified feasible witness; inconsistent or unsupported assumptions')
    # Only simple variable-vs-zero assumptions are encoded in symbol properties.
    flags={v:{'real':True} for v in names}
    signs={'eq':'zero','ne':'nonzero','gt':'positive','ge':'nonnegative','lt':'negative','le':'nonpositive'}
    for a in assumptions:
        if a['kind']=='integer':flags[a['variable']]['integer']=True
        elif isinstance(a['lhs'],str) and a['lhs'] in flags and a['rhs']==0:flags[a['lhs']][signs[a['kind']]]=True
        elif a['lhs']==0 and isinstance(a['rhs'],str) and a['rhs'] in flags:
            flags[a['rhs']][signs[{'eq':'eq','ne':'ne','gt':'lt','ge':'le','lt':'gt','le':'ge'}[a['kind']]]]=True
    vs={v:s.Symbol(v,**flags[v]) for v in names};known=[]
    # Restrict assumption expressions to globally defined forms under the prior guards.
    # This prevents assuming a relation whose own denominator may be undefined.
    def certify(op,e):
        if e.has(s.zoo,s.nan,s.oo,-s.oo):return False
        if prop(op,e) is True:return True
        for rel,g in known:
            if e==g and (op==rel or op=='ne' and rel in ('gt','lt') or op=='ge' and rel in ('gt','eq') or op=='le' and rel in ('lt','eq')):return True
            if e==-g and (op==rel and op in ('eq','ne') or (op,rel) in (('gt','lt'),('lt','gt'),('ge','le'),('le','ge'),('ne','gt'),('ne','lt'),('ge','lt'),('le','gt'))):return True
        if op=='ne' and e.is_Mul:return all(certify('ne',v) for v in e.args)
        if op=='ne' and e.is_Pow and e.exp.is_integer and e.exp!=0:return certify('ne',e.base)
        # For one variable, exact set containment for rational/polynomial expressions only.
        if len(names)==1 and not assumptions and e.is_rational_function(vs[names[0]]):
            x=vs[names[0]]
            if op in ('eq','ne'):
                z=s.solveset(e,x,domain=s.S.Reals);allowed_set=z if op=='eq' else s.S.Reals-z
            else:
                rel={'gt':s.Gt,'ge':s.Ge,'lt':s.Lt,'le':s.Le}[op](e,0)
                allowed_set=s.solve_univariate_inequality(rel,x,relational=False,domain=s.S.Reals)
            return domain.is_subset(allowed_set) is True
        return False
    for a in assumptions:
        if a['kind']=='integer':continue
        guards=[];l=expr(a['lhs'],vs,guards);r=expr(a['rhs'],vs,guards)
        if not all(certify(op,g) for op,g in guards):raise Unknown('assumption expression domain not established')
        known.append((a['kind'],l-r))
    guards=[];l=expr(c['lhs'],vs,guards);r=expr(c['rhs'],vs,guards)
    if all(certify(op,g) for op,g in guards):
        delta=l-r
        for transform in (lambda z:z,s.factor,s.trigsimp,s.simplify):
            if certify(relation,transform(delta)):return out('PROVED','exact symbolic relation under declared assumptions',feasible_witness=witness(feasible))
        # For nonnegative sides, square comparison is equivalent for weak inequalities.
        if relation in ('ge','le') and certify('ge',l) and certify('ge',r):
            if certify(relation,s.factor(l**2-r**2)):return out('PROVED','nonnegative sides; exact squared comparison',feasible_witness=witness(feasible))
    # Search more exact points only to refute; never prove by sampling.
    for values in product(dict.fromkeys(candidates),repeat=len(names)):
        vals=dict(zip(names,values))
        if not allowed(vals):continue
        if sample(vals) is False:return out('DISPROVED','exact counterexample',witness=witness(vals))
        g=[];expr(c['lhs'],vals,g);expr(c['rhs'],vals,g)
        if any(prop(op,e) is False for op,e in g):return out('DISPROVED','original expression undefined at allowed point',witness=witness(vals))
    raise Unknown('domain or relation proof unresolved; no sampled agreement accepted')
