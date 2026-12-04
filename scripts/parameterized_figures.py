"""Bounded, deterministic parameterized math figures; no user SVG or eval."""
import json
import math
from pathlib import Path
from html import escape

SPECS = {s['properties']['kind']['const']: s for s in
         json.loads((Path(__file__).resolve().parents[1] / 'assets/content.schema.json').read_text(encoding='utf-8'))['$defs']['figure_spec']['oneOf']}


def validate(spec):
    if not isinstance(spec, dict) or not isinstance(spec.get('kind'), str) or spec['kind'] not in SPECS:
        raise ValueError('figure_spec: unknown kind')
    kind = spec['kind']
    rule = SPECS[kind]
    if not set(rule['required']) <= set(spec) <= set(rule['properties']):
        raise ValueError(f'{kind}: missing or unknown parameters')
    for key, constraint in rule['properties'].items():
        if key == 'kind' or key not in spec:
            continue
        v = spec[key]
        if constraint.get('type') == 'boolean':
            if type(v) is not bool:
                raise ValueError(f'{kind}.{key}: expected boolean')
        elif 'enum' in constraint:
            if isinstance(v, bool) or v not in constraint['enum']:
                raise ValueError(f'{kind}.{key}: unsupported value')
        elif (type(v) not in (int, float) or
              (constraint['type'] == 'integer' and type(v) is not int) or
              not constraint['minimum'] <= v <= constraint['maximum']):
            raise ValueError(f'{kind}.{key}: invalid numeric value')
    conditions = {
        'ruler': lambda: spec['start'] + spec['length'] <= 20,
        'fraction-circle': lambda: spec['numerator'] <= spec['denominator'],
        'reciprocal-function': lambda: abs(spec['k']) >= .001,
        'exponential-function': lambda: abs(spec['base'] - 1) >= .001,
        'logarithmic-function': lambda: abs(spec['base'] - 1) >= .001,
        'ellipse': lambda: spec['a'] > spec['b'],
        'parabola': lambda: abs(spec['a']) >= .001,
        'space-vector': lambda: any(spec[k] for k in ('x','y','z')),
        'normal-interval': lambda: spec['z_high'] - spec['z_low'] >= .001,
        'integral-area': lambda: spec['b'] - spec['a'] >= .001,
        'interval': lambda: spec['hi'] - spec['lo'] >= .001,
        'quadratic-function': lambda: abs(spec['a']) >= .001,
        'signed-integral': lambda: spec['hi'] - spec['lo'] >= .001 and (spec['m'] != 0 or spec['b'] != 0),
    }
    if kind in conditions and not conditions[kind]():
        raise ValueError(f'{kind}: mathematical constraint violated')
    return kind


def fmt(v):
    return f'{v:.8g}'


def approx(v):
    return f'{v:.4g}'


def txt(x,y,s,anchor='middle',size=27):
    return f'<text x="{x:.3f}" y="{y:.3f}" text-anchor="{anchor}" font-size="{size}">{escape(str(s))}</text>'


def line(x,y,u,v,cls='axis',extra=''):
    return f'<line class="{cls}" x1="{x:.3f}" y1="{y:.3f}" x2="{u:.3f}" y2="{v:.3f}" {extra}/>'


def dot(x,y):
    return f'<circle class="point" cx="{x:.3f}" cy="{y:.3f}" r="6"/>'


def path(points,cls='a',close=False,extra=''):
    d=' '.join(('M' if i==0 else 'L')+f'{x:.3f} {y:.3f}' for i,(x,y) in enumerate(points))
    return f'<path class="{cls}" d="{d}{" Z" if close else ""}" {extra}/>'


def rect(x,y,w,h,fill='none'):
    return f'<rect x="{x:.3f}" y="{y:.3f}" width="{w:.3f}" height="{h:.3f}" fill="{fill}" stroke="var(--ink)" stroke-width="2"/>'


def sample(lo,hi,fn,n=160):
    return [(lo+(hi-lo)*i/n,fn(lo+(hi-lo)*i/n)) for i in range(n+1)]


def ticks(lo, hi, target=5):
    """1/2/5 ticks; include zero at most once; avoid unbounded loops."""
    span=hi-lo
    if span <= 0:
        return []
    raw=span/target
    power=10**math.floor(math.log10(raw))
    step=next(m*power for m in (1,2,5,10) if m*power >= raw)
    first=math.ceil(lo/step-1e-10)
    last=math.floor(hi/step+1e-10)
    return [i*step for i in range(first,last+1)]


def plot(curves, title, shade=None, extra_points=(), equal=False, guides=(),
         open_points=(), fills=(), xlabel='x', ylabel='y'):
    """Bounded finite curve segments, real axes/ticks and separate asymptotes.
    Equal-scale geometry expands the viewport, rather than stretching figures.
    """
    points=[p for curve in curves for p in curve]+list(extra_points)+list(open_points)+list(shade or [])
    for polygon,_ in fills:
        points.extend(polygon)
    if not points or any(not math.isfinite(v) for p in points for v in p):
        raise ValueError('nonfinite or empty plot')
    xmin=min(0,min(x for x,y in points)); xmax=max(0,max(x for x,y in points))
    ymin=min(0,min(y for x,y in points)); ymax=max(0,max(y for x,y in points))
    def pad(lo,hi):
        d=hi-lo
        margin=max(.001,d*.07) if d else 1
        return lo-margin,hi+margin
    xmin,xmax=pad(xmin,xmax); ymin,ymax=pad(ymin,ymax)
    sx=600/(xmax-xmin); sy=270/(ymax-ymin)
    if equal:
        s=min(sx,sy); mx=(xmin+xmax)/2; my=(ymin+ymax)/2
        xmin,xmax=mx-300/s,mx+300/s; ymin,ymax=my-135/s,my+135/s
        sx=sy=s
    X=lambda x:80+(x-xmin)*sx
    Y=lambda y:350-(y-ymin)*sy
    body=txt(380,34,title,size=25)
    for x in ticks(xmin,xmax):
        u=X(x);body+=line(u,80,u,350,'grid')+line(u,Y(0)-4,u,Y(0)+4)
        body+=txt(u,378,approx(x),size=19)
    for y in ticks(ymin,ymax):
        v=Y(y);body+=line(80,v,680,v,'grid')+line(X(0)-4,v,X(0)+4,v)
        if y!=0:body+=txt(72,v+6,approx(y),'end',18)
    body+=line(80,Y(0),680,Y(0))+line(X(0),80,X(0),350)
    body+=txt(707,Y(0)+6,xlabel,size=20)+txt(X(0)+10,67,ylabel,size=20)
    for polygon,colour in (([(x,y) for x,y in shade],'accent'),) if shade else ():
        body+=path([(X(x),Y(y)) for x,y in polygon],'',True,f'fill="var(--{colour})" fill-opacity=".22"')
    for polygon,colour in fills:
        body+=path([(X(x),Y(y)) for x,y in polygon],'',True,f'fill="var(--{colour})" fill-opacity=".22"')
    for guide in guides:
        body+=path([(X(x),Y(y)) for x,y in guide],'dash')
    for i,curve in enumerate(curves):
        body+=path([(X(x),Y(y)) for x,y in curve],'a' if i==0 else 'b')
    for x,y in extra_points:
        body+=dot(X(x),Y(y))
    for x,y in open_points:
        body+=f'<circle cx="{X(x):.3f}" cy="{Y(y):.3f}" r="7" fill="var(--paper)" stroke="var(--accent)" stroke-width="3"/>'
    body+=txt(380,410,f'{xlabel}: [{approx(xmin)}, {approx(xmax)}]   {ylabel}: [{approx(ymin)}, {approx(ymax)}]',size=19)
    return body


def render(spec, uid, language='zh-CN'):
    from figures import _svg, _clock
    k=validate(spec)
    p={a:b for a,b in spec.items() if a!='kind'}
    question=p.pop('question',False)
    en=language!='zh-CN'
    tr=lambda zh,eng: eng if en else zh
    label=k.replace('-',' ')
    body=''
    if k=='clock':
        # No digital answer in visible text or the accessibility name.
        svg=_clock(uid,p['hour'],p['minute'])
        return svg.replace('Analog clock with hour and minute hands.',tr('带时针和分针的钟面。','Analog clock with hour and minute hands.'))
    if k=='number-line':
        start,delta=p['start'],p['delta']; end=start+delta
        lo,hi=min(0,start,end)-1,max(0,start,end)+1
        X=lambda v:65+630*(v-lo)/(hi-lo)
        body=line(50,235,710,235)
        step=max(1,math.ceil((hi-lo)/12))
        for v in sorted(set(range(lo,hi+1,step))|{0,start,end}):
            body+=line(X(v),225,X(v),245)
            if not (question and v==end and end!=start and end!=0):
                body+=txt(X(v),278,v,size=20)
        body+=dot(X(start),235)+dot(X(end),235)
        if delta:
            body+=line(X(start),175,X(end),175,'a',f'marker-end="url(#{uid}-a)"')
        body+=txt(380,110,f'{start} + ({delta}) = '+('?' if question else str(end)))
    elif k=='rmb':
        v,n=p['yuan'],p['count']
        for i in range(n):
            x=75+(i%4)*155;y=80+(i//4)*130
            body+=rect(x,y,145,90,'var(--surface)')+txt(x+72,y+54,f'¥{v}')
        body+=txt(380,390,f'{n} × ¥{v} = '+('?' if question else f'¥{n*v}'))
    elif k=='ruler':
        a,l=p['start'],p['length']; X=lambda v:65+31.5*v
        body+=rect(65,180,630,105,'var(--surface)')
        for i in range(21):
            body+=line(X(i),180,X(i),205 if i%5==0 else 194)+txt(X(i),249,i,size=19)
        body+=line(X(a),140,X(a+l),140,'a')+line(X(a),125,X(a),155)+line(X(a+l),125,X(a+l),155)
        body+=txt(380,100,f'{a+l} − {a} = '+('?' if question else str(l))+' cm')+txt(715,280,'cm',size=20)
    elif k=='fraction-circle':
        n,d=p['numerator'],p['denominator']; cx,cy,r=380,205,155
        for i in range(d):
            a=2*math.pi*i/d-math.pi/2;b=2*math.pi*(i+1)/d-math.pi/2
            pts=[(cx+r*math.cos(a+(b-a)*j/48),cy+r*math.sin(a+(b-a)*j/48)) for j in range(49)]
            colour='var(--accent)' if i<n else 'var(--surface)'
            if d==1:
                body+=f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{colour}" stroke="var(--ink)" stroke-width="2"/>'
            else:
                body+=path([(cx,cy)]+pts,'',True,f'fill="{colour}" stroke="var(--ink)" stroke-width="2"')
        body+=txt(380,408,'?' if question else f'{n}/{d}')
    elif k=='area-grid':
        r,c=p['rows'],p['columns']; s=min(62,610/c,280/r); x0=380-c*s/2;y0=205-r*s/2
        for i in range(r):
            for j in range(c):
                body+=rect(x0+j*s,y0+i*s,s,s,'var(--surface)')
        body+=txt(380,400,f'{r} × {c} = '+('?' if question else str(r*c)))
    elif k=='planting':
        n,s,e=p['intervals'],p['spacing'],p['ends']; X=lambda i:70+620*i/n
        body+=line(X(0),240,X(n),240)
        indices=range(0 if e!='neither' else 1,n+1 if e=='both' else n)
        for i in range(n+1):
            body+=line(X(i),230,X(i),250)
        for i in indices:
            x=X(i);body+=line(x,240,x,185,'a')+f'<circle cx="{x}" cy="170" r="14" fill="var(--accent)"/>'
        body+=txt(380,85,tr('直线等距植树','Equally spaced planting on a line'))
        body+=txt(380,300,f'{n} × {s} = {n*s} m')+txt(380,370,tr('棵数：','Trees: ')+('?' if question else str(len(indices))))
    elif k in ('similar-triangles','congruent-triangles'):
        a,b=p['base'],p['height']; factor=p.get('scale',1); s=min(280/(a*factor),240/(b*factor),280/max(a,b))
        for i,f in enumerate((1,factor)):
            x=65+i*340;y=320; w=a*s*f; h=b*s*f
            body+=path([(x,y),(x+w,y),(x,y-h)],'a' if not i else 'b',True)
            body+=path([(x+13,y),(x+13,y-13),(x,y-13)],'axis')
            body+=txt(x+w/2,y+32,fmt(a*f),size=22)+txt(x-8,y-h/2,fmt(b*f),'end',20)
        body+=txt(380,410,f'k = {fmt(factor)}' if k=='similar-triangles' else 'SAS')
    elif k=='inscribed-angle':
        t=math.radians(p['central_degrees']/2);cx,cy,r=380,220,165
        A=(cx-r*math.sin(t),cy-r*math.cos(t));B=(cx+r*math.sin(t),cy-r*math.cos(t));C=(cx,cy+r)
        body+=f'<circle cx="{cx}" cy="{cy}" r="{r}" class="axis"/>'
        body+=path([A,C,B],'a')+path([A,(cx,cy),B],'b')+dot(cx,cy)
        for (x,y),name in zip((A,B,C),('A','B','C')):
            body+=dot(x,y)+txt(x+(20 if name=='B' else -20),y+(30 if name=='C' else -12),name,size=22)
        body+=txt(cx,cy-30,f'{p["central_degrees"]}°',size=22)+txt(cx,cy+r-55,'?' if question else f'{fmt(p["central_degrees"]/2)}°',size=22)
    elif k=='geometry-transform':
        op=p['operation']; original=[(1,1),(3,1),(1,2)]
        transform={'reflection':lambda x,y:(-x,y),'translation':lambda x,y:(x-4,y+1),'rotation':lambda x,y:(-y,x)}[op]
        changed=[transform(x,y) for x,y in original]
        X=lambda x:380+65*x;Y=lambda y:260-65*y
        body+=line(45,Y(0),715,Y(0))+line(X(0),45,X(0),400)
        for i,pts in enumerate((original,changed)):
            body+=path([(X(x),Y(y)) for x,y in pts],'a' if i==0 else 'b',True)
            for (x,y),name in zip(pts,('A','B','C')):
                body+=txt(X(x),Y(y)-12,name+('′' if i else ''),size=22)
        body+=txt(380,420,{'reflection':'(x,y) → (−x,y)','translation':'(x,y) → (x−4,y+1)','rotation':'(x,y) → (−y,x)'}[op],size=25)
    elif k=='linear-function':
        m,b=p['m'],p['b'];body=plot([sample(-4,4,lambda x:m*x+b)],f'y = {fmt(m)}x + ({fmt(b)})',extra_points=[(0,b)])
    elif k=='reciprocal-function':
        v=p['k'];body=plot([sample(-4,-.4,lambda x:v/x),sample(.4,4,lambda x:v/x)],f'y = {fmt(v)}/x   (x ≠ 0)')
    elif k=='exponential-function':
        b=p['base'];body=plot([sample(-2,2,lambda x:b**x)],f'y = {fmt(b)}ˣ',extra_points=[(0,1)])
    elif k=='logarithmic-function':
        b=p['base'];body=plot([sample(.1,5,lambda x:math.log(x,b))],f'y = log base {fmt(b)} (x)',extra_points=[(1,0)])
    elif k=='trigonometric-function':
        a,f=p['amplitude'],p['frequency'];fn=getattr(math,p['function'])
        body=plot([sample(-math.pi,math.pi,lambda x:a*fn(f*x),240)],f'y = {fmt(a)} {p["function"]}({f}x)   (rad)')
    elif k=='ellipse':
        a,b=p['a'],p['b'];curve=[(a*math.cos(i*math.pi/90),b*math.sin(i*math.pi/90)) for i in range(181)]
        c=math.sqrt(a*a-b*b);body=plot([curve],f'x²/{fmt(a*a)} + y²/{fmt(b*b)} = 1',extra_points=[(-c,0),(c,0)],equal=True)
    elif k=='hyperbola':
        a,b=p['a'],p['b'];curves=[[(sign*a*math.cosh(t),b*math.sinh(t)) for t in (i/50 for i in range(-75,76))] for sign in (-1,1)]
        xmax=a*math.cosh(1.5)
        body=plot(curves,f'x²/{fmt(a*a)} − y²/{fmt(b*b)} = 1',equal=True,
                  guides=[ [(-xmax,-xmax*b/a),(xmax,xmax*b/a)], [(-xmax,xmax*b/a),(xmax,-xmax*b/a)] ])
    elif k=='parabola':
        a=p['a'];body=plot([sample(-3,3,lambda x:a*x*x)],f'y = {fmt(a)}x²',extra_points=[(0,0)])
    elif k=='space-vector':
        x,y,z=(p[a] for a in ('x','y','z'));O=(380,220)
        P=lambda a,b,c:(O[0]+40*a+23*b,O[1]-17*b-35*c)
        for vec,name in (((4,0,0),'x'),((0,4,0),'y'),((0,0,4),'z')):
            u,v=P(*vec);body+=line(*O,u,v)+txt(u+10,v-10,name,size=20)
        end=P(x,y,z);foot=P(x,y,0);corner=P(x,0,0)
        body+=path([O,corner,foot,end],'dash')+line(*O,*end,'a',f'marker-end="url(#{uid}-a)"')+dot(*end)
        body+=txt(380,398,f'v = ({x}, {y}, {z}) · '+tr('斜投影示意','Oblique projection'),size=24)
    elif k=='probability-tree':
        a,q,r=p['p'],p['q_given_a'],p['q_given_not_a']
        root=(65,220); mid=[(300,125),(300,315)]; ends=[(620,65),(620,185),(620,255),(620,375)]
        for i,(v,m) in enumerate(zip((a,1-a),mid)):
            body+=line(*root,*m,'a')+txt(180,(root[1]+m[1])/2-12,fmt(v),size=22)+txt(m[0],m[1]-16,('A','A′')[i],size=22)
            for j,w in enumerate((q,1-q) if i==0 else (r,1-r)):
                end=ends[i*2+j];body+=line(*m,*end,'b')+txt(460,(m[1]+end[1])/2-12,approx(w),size=22)+txt(630,end[1]+7,('B','B′')[j]+' '+approx(v*w),'start',18)
    elif k=='binomial-distribution':
        n,p0=p['n'],p['p'];probs=[math.comb(n,i)*p0**i*(1-p0)**(n-i) for i in range(n+1)]
        w=610/(n+1); scale=250/max(probs);body+=txt(380,45,f'X ~ B({n}, {fmt(p0)})')
        body+=line(55,340,700,340)
        for i,v in enumerate(probs):
            x=65+i*w;body+=rect(x,340-v*scale,w*.72,v*scale,'var(--accent)')+txt(x+w*.36,369,i,size=20)
            if v>0:body+=txt(x+w*.36,332-v*scale,f'{v:.2g}',size=15)
        body+=txt(380,410,tr('柱高：概率（标签为近似值）','Bar height: probability (rounded labels)'),size=22)
    elif k=='normal-interval':
        mu,s,lo,hi=(p[a] for a in ('mu','sigma','z_low','z_high'))
        density=lambda z:math.exp(-z*z/2)/(s*math.sqrt(2*math.pi))
        curve=[(mu+s*z,d) for z,d in sample(-3.5,3.5,density)]
        shaded=[(mu+s*lo,0)]+[(mu+s*z,d) for z,d in sample(lo,hi,density)]+[(mu+s*hi,0)]
        mass=(math.erf(hi/math.sqrt(2))-math.erf(lo/math.sqrt(2)))/2
        # Plot in centered coordinates to avoid a distant zero distorting the density.
        shift=lambda pts:[(x-mu,y) for x,y in pts]
        body=plot([shift(curve)],f'μ={fmt(mu)}, σ={fmt(s)}; P ≈ {mass:.4f}',shade=shift(shaded),xlabel='x−μ',ylabel='f(x)')
        body+=txt(380,438,f'{fmt(mu+s*lo)} ≤ X ≤ {fmt(mu+s*hi)}',size=21)
    elif k=='integral-area':
        a,b=p['a'],p['b'];curve=sample(a,b,lambda x:x*x)
        body=plot([curve],f'y = x²; A = {(b**3-a**3)/3:.5g} (rounded)',shade=[(a,0)]+curve+[(b,0)])
    elif k=='numerical-iteration':
        a,b,x=p['a'],p['b'],p['x0']; values=[x]
        for _ in range(4):values.append(a*values[-1]+b)
        body=txt(380,65,f'xₙ₊₁ = {fmt(a)}xₙ + ({fmt(b)})')
        for i,v in enumerate(values):
            px=76+i*151;body+=rect(px-60,185,120,78,'var(--surface)')+txt(px,232,f'{v:.4g}',size=22)+txt(px,294,f'x{i}',size=22)
            if i<4:body+=line(px+61,224,px+89,224,'a',f'marker-end="url(#{uid}-a)"')
        body+=txt(380,380,tr('显示前四次迭代（近似值）','First four iterations (rounded)'),size=23)
    elif k=='differential-equation':
        y,k0=p['y0'],p['k'];body=plot([sample(0,3,lambda t:y*math.exp(k0*t))],f'y′ = {fmt(k0)}y; y(0) = {fmt(y)}',extra_points=[(0,y)],xlabel='t')
    elif k=='interval':
        a,b=p['lo'],p['hi']; X=lambda v:110+540*(v-a)/(b-a)
        body=line(55,225,705,225)+line(X(a),225,X(b),225,'a')
        for v,closed in ((a,p['left_closed']),(b,p['right_closed'])):
            body+=f'<circle cx="{X(v)}" cy="225" r="9" fill="var(--{"accent" if closed else "paper"})" stroke="var(--accent)" stroke-width="4"/>'
            body+=txt(X(v),268,fmt(v))
        body+=txt(380,115,('[' if p['left_closed'] else '(')+fmt(a)+', '+fmt(b)+(']' if p['right_closed'] else ')'))
    elif k=='quadratic-function':
        a,h,v=p['a'],p['h'],p['k']
        body=plot([sample(h-3,h+3,lambda x:a*(x-h)**2+v)],
                  f'y = {fmt(a)}(x − ({fmt(h)}))² + ({fmt(v)})',extra_points=[(h,v)])
    elif k=='unit-circle':
        t=math.radians(p['degrees']);x,y=math.cos(t),math.sin(t)
        cx,cy,r=380,220,155;u,v=cx+r*x,cy-r*y
        body=line(155,cy,605,cy)+line(cx,40,cx,400)
        body+=f'<circle cx="{cx}" cy="{cy}" r="{r}" class="axis"/>'
        body+=line(cx,cy,u,v,'a')+line(u,v,u,cy,'dash')+dot(u,v)
        body+=txt(615,cy+8,'x')+txt(cx+18,35,'y')+txt(380,420,f'θ = {p["degrees"]}°; (cos θ, sin θ)')
        if p['degrees']:
            arc=[(cx+42*math.cos(t*i/90),cy-42*math.sin(t*i/90)) for i in range(91)]
            body+=path(arc,'b')
    elif k=='tangent-function':
        f=p['frequency']; bound=math.atan(4); curves=[]; guides=[]
        for j in range(-f,f+1):
            a=max(-math.pi,(j*math.pi-bound)/f); b=min(math.pi,(j*math.pi+bound)/f)
            if a<b:curves.append(sample(a,b,lambda x:math.tan(f*x)))
        for j in range(-f,f):
            x=(j+.5)*math.pi/f
            guides.append([(x,-4),(x,4)])
        body=plot(curves,f'y = tan({f}x) (rad); |y| ≤ 4',guides=guides)
    elif k=='signed-integral':
        m,b,a,c=(p[z] for z in ('m','b','lo','hi'))
        fn=lambda x:m*x+b
        cut=[a]+([-b/m] if m and a < -b/m < c else [])+[c]
        fills=[]
        for u,v in zip(cut,cut[1:]):
            fills.append(([(u,0),(u,fn(u)),(v,fn(v)),(v,0)],'accent' if fn((u+v)/2)>=0 else 'secondary'))
        value=(c-a)*(fn(a)+fn(c))/2
        body=plot([sample(a,c,fn)],f'∫[{fmt(a)}, {fmt(c)}] y dx ≈ {approx(value)}',fills=fills)
        body+=txt(380,438,tr('正区减负区；非几何总面积','Positive area minus negative area; not total area'),size=20)
    elif k=='piecewise-linear':
        a,b,s,u,v=(p[z] for z in ('left_slope','right_slope','split','left_value','right_value'))
        left=sample(s-3,s,lambda x:u+a*(x-s)); right=sample(s,s+3,lambda x:v+b*(x-s))
        closed=(s,u) if p['left_closed'] else (s,v)
        opened=(s,v) if p['left_closed'] else (s,u)
        body=plot([left,right],tr('分段一次函数','Piecewise linear function'),extra_points=[closed],
                  open_points=[] if u==v else [opened])
    else:
        raise AssertionError(k)
    labels={'number-line':'数轴加法','rmb':'人民币面额示意','ruler':'长度测量','fraction-circle':'等分圆','area-grid':'方格面积','planting':'植树问题','similar-triangles':'相似三角形','congruent-triangles':'全等三角形','inscribed-angle':'圆周角','geometry-transform':'几何变换','linear-function':'一次函数图像','reciprocal-function':'反比例函数图像','exponential-function':'指数函数图像','logarithmic-function':'对数函数图像','trigonometric-function':'三角函数图像','ellipse':'椭圆','hyperbola':'双曲线','parabola':'抛物线','space-vector':'空间向量斜投影','probability-tree':'条件概率树','binomial-distribution':'二项分布','normal-interval':'正态分布区间','integral-area':'定积分面积','numerical-iteration':'数值迭代','differential-equation':'微分方程','interval':'区间','quadratic-function':'二次函数','unit-circle':'单位圆','tangent-function':'正切函数','signed-integral':'有向积分','piecewise-linear':'分段一次函数'}
    return _svg(f'<g data-figure-kind="{k}">{body}</g>',tr(labels[k],label),uid,'0 0 760 455')
