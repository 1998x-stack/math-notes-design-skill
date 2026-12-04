"""Exact, deliberately narrow legacy numeric relation screening. No eval or symbolic inference."""
import ast,re,operator
from fractions import Fraction

CHARS=re.compile(r'^[0-9 .()+*/^<>=!−×÷·≤≥≠-]+$')
OPS={ast.Add:operator.add,ast.Sub:operator.sub,ast.Mult:operator.mul,ast.Div:operator.truediv}
REL={'=':operator.eq,'==':operator.eq,'!=':operator.ne,'<':operator.lt,'>':operator.gt,'<=':operator.le,'>=':operator.ge}
def mixed_division_scope(text):
    """Flag slash/÷ at the same grouping level, not explicitly grouped fractions."""
    scopes=[set()]
    for ch in text:
        if ch=='(':
            scopes.append(set())
        elif ch==')':
            if len(scopes)>1:scopes.pop()
        elif ch in '<>=!≤≥≠':
            scopes=[set()]
        elif ch in '/÷':
            scopes[-1].add(ch)
            if len(scopes[-1])==2:return True
    return False

def exact(text):
    if not isinstance(text,str) or len(text)>180 or not CHARS.fullmatch(text.strip()):return None
    # A slash may denote a grouped fraction in school notation, not just division.
    # Do not assign a precedence convention when slash and explicit division mix.
    if mixed_division_scope(text):
        return {'status':'AMBIGUOUS_NOTATION_REVIEW','reason':'slash and division sign mixed; author must specify fraction grouping'}
    # Normalize unambiguous arithmetic glyphs only. No implicit multiplication, units, percentages or variable names.
    clean=text.translate(str.maketrans({'−':'-','×':'*','÷':'/','·':'*','≤':'≤','≥':'≥','≠':'≠','^':'^'}))
    clean=clean.replace('≤','<=').replace('≥','>=').replace('≠','!=').replace('^','**')
    pieces=re.split(r'(<=|>=|!=|==|=|<|>)',clean)
    if len(pieces)<3 or len(pieces)>15:return None
    def parse(s):
        s=s.strip()
        if not s or len(s)>100:raise ValueError('invalid expression')
        tree=ast.parse(s,mode='eval')
        if sum(1 for _ in ast.walk(tree))>40:raise ValueError('too complex')
        def visit(n):
            if isinstance(n,ast.Constant) and type(n.value) in (int,float):
                raw=ast.get_source_segment(s,n)
                if not raw or not re.fullmatch(r'(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)',raw) or len(raw)>15:raise ValueError('unsupported number')
                v=Fraction(raw)
            elif isinstance(n,ast.UnaryOp) and type(n.op) in (ast.UAdd,ast.USub):
                v=visit(n.operand);v=-v if type(n.op) is ast.USub else v
            elif isinstance(n,ast.BinOp) and type(n.op) in OPS:
                v=OPS[type(n.op)](visit(n.left),visit(n.right))
            elif isinstance(n,ast.BinOp) and type(n.op) is ast.Pow:
                a,b=visit(n.left),visit(n.right)
                if b.denominator!=1 or abs(b)>8:raise ValueError('unsupported exponent')
                if a==0 and b==0:raise ZeroDivisionError('0^0')
                v=a**int(b)
            else:raise ValueError('unsupported expression')
            if max(v.numerator.bit_length(),v.denominator.bit_length())>256:raise ValueError('numeric budget')
            return v
        return visit(tree.body)
    try:values=[parse(p) for p in pieces[::2]]
    except ZeroDivisionError:return {'status':'UNDEFINED_NUMERIC_REVIEW','reason':'undefined arithmetic; may be a deliberate example'}
    except (SyntaxError,ValueError,OverflowError,RecursionError):return None
    truth=[REL[rel](a,b) for rel,a,b in zip(pieces[1::2],values,values[1:])]
    return {'status':'EXACT_NUMERIC_PASS' if all(truth) else 'EXACT_NUMERIC_FALSE_REVIEW',
            'evaluated_terms':[str(v) for v in values],
            'reason':'exact rational comparison; source teaching context not assessed'}

def classify(text):
    hit=exact(text)
    if hit is not None:return hit
    if not isinstance(text,str):return {'status':'MANUAL_REQUIRED','hint':'non-string'}
    if any(x in text for x in ('⇒','⇔','⟺','⟹','≠','≥','≤','>','<','且','若','定义域')):hint='conditions-or-inequality'
    elif any(x in text for x in ('∫','∑','lim','导数','微分','d/d','f′','极限')):hint='calculus-or-series'
    elif any(x in text for x in ('∈','∩','∪','⊆','∅','¬','∀','∃')):hint='sets-or-logic'
    elif '=' in text:hint='equation-definition-or-identity'
    else:hint='description-or-notation'
    return {'status':'MANUAL_REQUIRED','hint':hint,'reason':'intent/domain not inferred from legacy text'}
