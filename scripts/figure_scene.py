"""Bounded, declarative composite math figures. No eval, raw SVG, or arbitrary labels."""
import json, math, re
from pathlib import Path
from figures import _svg
from parameterized_figures import txt,line,dot,path,rect,ticks,fmt,approx

ROOT=Path(__file__).resolve().parents[1]
SCHEMA=json.loads((ROOT/'assets/content.schema.json').read_text(encoding='utf-8'))['$defs']['figure_scene']
OBJECTS={v['properties']['kind']['const']:v for v in SCHEMA['properties']['objects']['items']['oneOf']}
CONSTRAINTS={v['properties']['kind']['const']:v for v in SCHEMA['properties']['constraints']['items']['oneOf']}
POINTS={'point','midpoint','foot','intersection','bisector','vertex','curve-point'}
EPS=1e-8

def require(ok,msg):
    if not ok:raise ValueError('figure_scene: '+msg)

def check(value,rule,where):
    """Small strict validator for the closed DSL schema subset."""
    if 'oneOf' in rule:
        for option in rule['oneOf']:
            try:check(value,option,where);return
            except ValueError:pass
        raise ValueError('figure_scene: invalid '+where)
    if 'const' in rule:require(value==rule['const'],where)
    if 'enum' in rule:require(type(value) is str and value in rule['enum'],where)
    t=rule.get('type')
    if t=='object':
        require(isinstance(value,dict),where)
        props=rule['properties']
        require(set(rule.get('required',[]))<=set(value)<=set(props),where+' fields')
        for k,v in value.items():check(v,props[k],where+'.'+k)
    elif t=='array':
        require(isinstance(value,list) and rule.get('minItems',0)<=len(value)<=rule.get('maxItems',100),where)
        for v in value:check(v,rule['items'],where+' item')
    elif t in ('number','integer'):
        require(type(value) in (int,float) and (t!='integer' or type(value) is int),where)
        require(rule['minimum']<=value<=rule['maximum'],where+' range')
    elif t=='boolean':require(type(value) is bool,where)
    elif t=='string':require(isinstance(value,str) and re.fullmatch(rule['pattern'],value) is not None,where)

def add(a,b):return (a[0]+b[0],a[1]+b[1])
def sub(a,b):return (a[0]-b[0],a[1]-b[1])
def mul(a,k):return (a[0]*k,a[1]*k)
def dotp(a,b):return a[0]*b[0]+a[1]*b[1]
def cross(a,b):return a[0]*b[1]-a[1]*b[0]
def norm(a):return math.hypot(*a)
def unit(a):
    require(norm(a)>EPS,'degenerate segment')
    return mul(a,1/norm(a))
def near(a,b=0):return abs(a-b)<=1e-7*max(1,abs(a),abs(b))
def angle(a,b,c):
    u,v=unit(sub(a,b)),unit(sub(c,b))
    return math.degrees(math.acos(max(-1,min(1,dotp(u,v)))))
def intersect(a,b,c,d):
    u,v=sub(b,a),sub(d,c)
    require(abs(cross(unit(u),unit(v)))>EPS,'parallel lines have no unique intersection')
    return add(a,mul(u,cross(sub(c,a),v)/cross(u,v)))
def evaluate(o,x):
    a,b,c=(o[k] for k in ('a','b','c'))
    f=o['family']
    if f=='linear':return a*x+b
    if f=='quadratic':return a*x*x+b*x+c
    if f=='reciprocal':return a/(x-b)+c
    if f=='sin':return a*math.sin(b*x)+c
    if f=='cos':return a*math.cos(b*x)+c
    if f=='exp':return a*math.exp(b*x)+c
    if f=='log':return a*math.log(x-b)+c
    raise ValueError('unknown function')
def derivative(o,x):
    a,b,c=(o[k] for k in ('a','b','c'));f=o['family']
    return {'linear':lambda:a,'quadratic':lambda:2*a*x+b,'reciprocal':lambda:-a/(x-b)**2,
            'sin':lambda:a*b*math.cos(b*x),'cos':lambda:-a*b*math.sin(b*x),
            'exp':lambda:a*b*math.exp(b*x),'log':lambda:a/(x-b)}[f]()
def function_check(o):
    lo,hi=o['domain'];f=o['family'];a,b,c=(o[k] for k in ('a','b','c'))
    require(hi-lo>=.001,'function interval too narrow')
    require(f!='quadratic' or abs(a)>=.001,'quadratic coefficient zero/near zero')
    require(f not in ('reciprocal','log') or abs(a)>=.001,'nonzero coefficient required')
    require(f!='reciprocal' or hi<b-.0001 or lo>b+.0001,'split reciprocal at pole')
    require(f!='log' or lo>b+.0001,'log domain x > b')
    require(f!='exp' or max(abs(b*lo),abs(b*hi))<=40,'exp range too large')
    require(f not in ('sin','cos') or abs(b)*(hi-lo)<=40*math.pi,'too many oscillations')
    require(all(math.isfinite(evaluate(o,x)) for x in (lo,hi,(lo+hi)/2)),'nonfinite curve')
def inside(p,b):
    return b[0]-EPS<=p[0]<=b[1]+EPS and b[2]-EPS<=p[1]<=b[3]+EPS

def prepare(scene,practice=False):
    check(scene,SCHEMA,'scene')
    b=scene['bounds'];require(b[1]-b[0]>=.1 and b[3]-b[2]>=.1,'invalid bounds')
    objects={};coords={};visible={};stage=scene.get('step',20)
    def ref(name,kind=None):
        require(name in objects,'unknown or forward reference '+name)
        o=objects[name]
        if kind:require(o['kind']==kind,'incorrect reference kind '+name)
        return o
    def point(name):
        ref(name);require(name in coords,'not a point '+name);return coords[name]
    for o in scene['objects']:
        k,name=o['kind'],o['id'];require(name not in objects,'duplicate id '+name)
        show=o.get('step',0)<=stage and not(practice and o.get('role')=='solution')
        deps=[]
        for field in ('points','line'):
            if field in o and k!='scatter':deps+=o[field]
        for field in ('point','curve','center','solid'):
            if field in o:deps.append(o[field])
        for field in ('pairs','lines'):
            for pair in o.get(field,[]):deps+=pair
        for d in deps:
            ref(d);require(not show or visible[d],'visible object depends on hidden '+d)
        if k=='point':coords[name]=(o['x'],o['y'])
        elif k=='midpoint':
            a,c=map(point,o['points']);require(norm(sub(a,c))>EPS,'midpoint of repeated point');coords[name]=mul(add(a,c),.5)
        elif k=='foot':
            a,c=map(point,o['line']);v=sub(c,a);unit(v)
            coords[name]=add(a,mul(v,dotp(sub(point(o['point']),a),v)/dotp(v,v)))
        elif k=='intersection':
            a,c=map(point,o['lines'][0]);d,e=map(point,o['lines'][1]);coords[name]=intersect(a,c,d,e)
        elif k=='bisector':
            a,c,d=map(point,o['points']);u,v=sub(a,c),sub(d,c)
            require(abs(cross(unit(u),unit(v)))>EPS,'degenerate angle bisector')
            # Internal bisector meets opposite side (angle bisector theorem).
            coords[name]=mul(add(mul(a,norm(v)),mul(d,norm(u))),1/(norm(u)+norm(v)))
        elif k in ('vertex','curve-point'):
            f=ref(o['curve'],'function')
            if k=='vertex':
                require(f['family']=='quadratic','vertex requires quadratic');x=-f['b']/(2*f['a'])
            else:x=o['x']
            require(f['domain'][0]<=x<=f['domain'][1],'point outside function domain');coords[name]=(x,evaluate(f,x))
        elif k=='function':function_check(o)
        elif k=='tangent':
            f=ref(o['curve'],'function');x=o['x'];lo,hi=o['domain']
            require(f['domain'][0]<=x<=f['domain'][1] and lo<hi and lo<=x<=hi,'invalid tangent range')
            require(inside((x,evaluate(f,x)),b),'tangency outside viewport')
        elif k in ('segment','polygon','angle','right-angle'):
            p=list(map(point,o['points']))
            for a,c in zip(p,p[1:]):unit(sub(a,c))
            if k=='polygon':
                require(len(set(p))==len(p),'repeated polygon vertex')
                require(abs(sum(cross(a,c) for a,c in zip(p,p[1:]+p[:1])))>EPS,'zero polygon area')
            if k in ('angle','right-angle'):
                v=angle(*p);require(.01<v<179.99,'degenerate angle')
                if k=='right-angle':require(near(v,90),'false right-angle mark')
        elif k=='circle':
            x,y=point(o['center']);r=o['radius']
            require(inside((x-r,y-r),b) and inside((x+r,y+r),b),'circle exceeds viewport')
        elif k in ('equal-mark','parallel-mark'):
            vs=[sub(point(pair[1]),point(pair[0])) for pair in o['pairs']]
            for v in vs:unit(v)
            require(all(near(norm(v),norm(vs[0])) for v in vs) if k=='equal-mark' else all(near(cross(unit(v),unit(vs[0]))) for v in vs),'false geometry mark')
        elif k=='scatter':
            require(all(inside(p,b) for p in o['points']),'scatter outside bounds')
        elif k in ('histogram','cumulative-frequency'):
            e,c=o['edges'],o['counts'];require(len(e)==len(c)+1 and all(v-u>=.01 for u,v in zip(e,e[1:])),'invalid bins')
            require(sum(c)>0,'empty frequency distribution')
            if k=='histogram':
                require(all(inside((u,0),b) and inside((v,n/(v-u)),b) for u,v,n in zip(e,e[1:],c)),'histogram density outside bounds')
            else:require(inside((e[0],0),b) and inside((e[-1],sum(c)),b),'cumulative frequency outside bounds')
        elif k=='boxplot':
            q=o['five'];require(q==sorted(q) and q[0]<q[-1],'invalid five-number summary')
            require(inside((q[0],o['y']),b) and inside((q[-1],o['y']),b),'boxplot outside bounds')
        elif k in ('cuboid','pyramid','cone','triangular-prism','cylinder'):
            require(not scene.get('axes',False),'oblique solid is not a Cartesian 2D graph')
            pts=solid_points(o)
            require(all(inside(p,b) for p in pts),'solid projection outside viewport')
        elif k=='horizontal-section':
            solid=ref(o['solid']);require(solid['kind'] in ('cuboid','pyramid','cone','triangular-prism','cylinder'),'section requires supported solid')
            require(all(inside(p,b) for p in section_points(solid,o['fraction'])),'section exceeds viewport')
        if name in coords:
            require(inside(coords[name],b),'point outside viewport '+name)
        objects[name]=o;visible[name]=show
    for c in scene.get('constraints',[]):
        k=c['kind']
        if 'pairs' in c:
            u,v=[sub(point(pair[1]),point(pair[0])) for pair in c['pairs']]
            require(norm(u)>EPS and norm(v)>EPS,'degenerate constraint')
            ok={'parallel':lambda:near(cross(unit(u),unit(v))),
                'perpendicular':lambda:near(dotp(unit(u),unit(v))),
                'equal_length':lambda:near(norm(u),norm(v))}[k]()
        elif k=='collinear':
            a,d,e=map(point,c['points']);ok=norm(sub(e,a))>EPS and near(cross(unit(sub(d,a)),unit(sub(e,a))))
        elif k=='on_circle':
            o=ref(c['circle'],'circle');ok=near(norm(sub(point(c['point']),point(o['center']))),o['radius'])
        else:ok=near(angle(*map(point,c['points'])),c['degrees'])
        require(ok,'false constraint '+k)
    return objects,coords,visible

def projection(o,a,b,c):
    x,y,z=o['origin']
    return (x+a+.55*b,y+c+.35*b+z)

def section_points(o,t):
    P=lambda a,b,c:projection(o,a,b,c)
    h=o['height'];k=o['kind']
    if k in ('cone','cylinder'):
        r=o['radius']*(1-t if k=='cone' else 1)
        return [P(r*math.cos(i*math.pi/60),r*math.sin(i*math.pi/60),t*h) for i in range(121)]
    l,w=o['length'],o['width']
    base=[(0,0),(l,0),(0,w)] if k=='triangular-prism' else [(0,0),(l,0),(l,w),(0,w)]
    if k=='pyramid':base=[(a*(1-t)+l*t/2,b*(1-t)+w*t/2) for a,b in base]
    return [P(a,b,t*h) for a,b in base]

def solid_points(o):
    base=section_points(o,0)
    if o['kind']=='cone':return base+[projection(o,0,0,o['height'])]
    if o['kind']=='pyramid':return base+[projection(o,o['length']/2,o['width']/2,o['height'])]
    return base+section_points(o,1)

def cone_generators(o):
    # Projected cone apex mapped into base-plane coordinates. Tangent points
    # of the circular base exist iff the projected apex lies outside the ellipse.
    r,h=o['radius'],o['height'];u=(-.55*h/.35,h/.35);d=norm(u)
    if d<=r:return []
    center=math.atan2(u[1],u[0]);offset=math.acos(r/d)
    return [projection(o,r*math.cos(t),r*math.sin(t),0) for t in (center-offset,center+offset)]

def point_segment_distance(p,a,b):
    u=sub(b,a);n=dotp(u,u)
    t=max(0,min(1,dotp(sub(p,a),u)/n)) if n else 0
    return norm(sub(p,add(a,mul(u,t))))

def render(scene,uid,language='zh-CN',practice=False):
    objects,coords,visible=prepare(scene,practice)
    xmin,xmax,ymin,ymax=scene['bounds']
    s=min(600/(xmax-xmin),300/(ymax-ymin));cx,cy=380,218
    P=lambda p:(cx+s*(p[0]-(xmin+xmax)/2),cy-s*(p[1]-(ymin+ymax)/2))
    L,T=P((xmin,ymax));R,B=P((xmax,ymin));body='';edges=[];label_points=[]
    def seg(a,b,cls='a'):
        u,v=P(a),P(b);edges.append((u,v));return line(*u,*v,cls)
    def poly(ps,cls='a',close=False):
        pts=list(map(P,ps));edges.extend(zip(pts,pts[1:]+(pts[:1] if close else [])));return path(pts,cls,close)
    if scene.get('axes',False):
        for x in ticks(xmin,xmax):
            u=P((x,ymin))[0];body+=line(u,T,u,B,'grid')+txt(u,B+22,approx(x),size=18)
        for y in ticks(ymin,ymax):
            v=P((xmin,y))[1];body+=line(L,v,R,v,'grid')+txt(L-9,v+5,approx(y),'end',18)
        if ymin<=0<=ymax:body+=seg((xmin,0),(xmax,0),'axis')
        if xmin<=0<=xmax:body+=seg((0,ymin),(0,ymax),'axis')
    shapes=''
    for name,o in objects.items():
        if not visible[name]:continue
        k=o['kind'];cls={'accent':'a','secondary':'b','guide':'dash'}[o.get('style','accent')]
        if k in POINTS:
            if o.get('label',True):label_points.append((name,P(coords[name])))
            continue
        if k=='segment':shapes+=seg(*[coords[v] for v in o['points']],cls)
        elif k=='polygon':shapes+=poly([coords[v] for v in o['points']],cls,True)
        elif k=='circle':
            x,y=P(coords[o['center']]);shapes+=f'<circle class="{cls}" cx="{x:.3f}" cy="{y:.3f}" r="{o["radius"]*s:.3f}"/>'
        elif k in ('angle','right-angle'):
            a,b,c=[P(coords[v]) for v in o['points']];u,v=unit(sub(a,b)),unit(sub(c,b));radius=min(28,norm(sub(a,b))*.35,norm(sub(c,b))*.35)
            if k=='right-angle':shapes+=path([add(b,mul(u,radius)),add(b,mul(add(u,v),radius)),add(b,mul(v,radius))],'axis')
            else:
                t=math.atan2(u[1],u[0]);d=math.atan2(cross(u,v),dotp(u,v))
                shapes+=path([add(b,(radius*math.cos(t+d*i/40),radius*math.sin(t+d*i/40))) for i in range(41)],cls)
        elif k in ('equal-mark','parallel-mark'):
            for pair in o['pairs']:
                a,b=[P(coords[v]) for v in pair];u=unit(sub(b,a));v=(-u[1],u[0]);m=mul(add(a,b),.5)
                if k=='equal-mark':shapes+=line(*add(m,mul(v,-8)),*add(m,mul(v,8)),cls)
                else:shapes+=path([add(add(m,mul(u,-8)),mul(v,-6)),m,add(add(m,mul(u,-8)),mul(v,6))],cls)
        elif k in ('function','tangent'):
            f=o if k=='function' else objects[o['curve']]
            lo,hi=o['domain']
            if k=='function':fn=lambda x:evaluate(f,x)
            else:
                x0=o['x'];y0=evaluate(f,x0);m=derivative(f,x0)
                fn=lambda x:y0+m*(x-x0)
            # Clip in SVG; cap outliers to avoid invalid giant pixel coordinates.
            # Domain is a single continuous interval by contract.
            pts=[]
            for i in range(401):
                x=lo+(hi-lo)*i/400;y=fn(x);y=max(ymin-100*(ymax-ymin),min(ymax+100*(ymax-ymin),y))
                pts.append((x,y))
            shapes+=poly(pts,cls)
        elif k=='scatter':
            shapes+=''.join(dot(*P(p)) for p in o['points'])
        elif k=='histogram':
            for a,b,n in zip(o['edges'],o['edges'][1:],o['counts']):
                x,y=P((a,n/(b-a)));u,v=P((b,0));shapes+=rect(x,y,u-x,v-y,'var(--surface)')
        elif k=='cumulative-frequency':
            total=0;pts=[(o['edges'][0],0)]
            for x,n in zip(o['edges'][1:],o['counts']):
                total+=n;pts.append((x,total))
            shapes+=poly(pts,cls)+''.join(dot(*P(p)) for p in pts)
        elif k=='boxplot':
            a,q,m,u,b=o['five'];y=o['y'];h=min(15,s*(ymax-ymin)/12);x,py=P((q,y));right=P((u,y))[0]
            shapes+=seg((a,y),(q,y))+seg((u,y),(b,y))+rect(x,py-h,right-x,2*h,'var(--surface)')
            for t in (a,m,b):
                v=P((t,y))[0];shapes+=line(v,py-h,v,py+h,cls)
        elif k in ('cuboid','pyramid','cone','triangular-prism','cylinder'):
            pts=solid_points(o)
            if k=='cone':
                base=pts[:-1];apex=pts[-1];shapes+=poly(base,'dash')
                for v in cone_generators(o):shapes+=seg(apex,v,cls)
            elif k=='cylinder':
                base,top=pts[:121],pts[121:];shapes+=poly(base,'dash')+poly(top,cls)
                left=min(range(120),key=lambda j:base[j][0]);right=max(range(120),key=lambda j:base[j][0])
                shapes+=seg(base[left],top[left],cls)+seg(base[right],top[right],cls)
            elif k=='pyramid':
                for i,j in ((0,1),(1,2),(2,3),(3,0),(0,4),(1,4),(2,4),(3,4)):shapes+=seg(pts[i],pts[j],'dash' if 3 in (i,j) else cls)
            else:
                n=len(pts)//2
                for j in range(n):
                    shapes+=seg(pts[j],pts[(j+1)%n],'dash')+seg(pts[n+j],pts[n+(j+1)%n],cls)+seg(pts[j],pts[n+j],cls)
        elif k=='horizontal-section':
            pts=section_points(objects[o['solid']],o['fraction'])
            shapes+=path(list(map(P,pts)),'',True,'fill="var(--secondary)" fill-opacity=".28" stroke="var(--secondary)" stroke-width="3"')
    for name,p in coords.items():
        if visible[name]:shapes+=dot(*P(p))
    defs=f'<clipPath id="{uid}-sceneclip"><rect x="{L:.3f}" y="{T:.3f}" width="{R-L:.3f}" height="{B-T:.3f}"/></clipPath>'
    body+=f'<g clip-path="url(#{uid}-sceneclip)">{shapes}</g>'
    # Candidate positions, approximate font boxes, obstacle and line penalties.
    placed=[]
    all_points=[P(p) for name,p in coords.items() if visible[name]]
    for name,p in label_points:
        w=max(17,len(name)*13);h=23;candidates=[]
        for d in (21,34,48,66):
            for dx,dy in ((1,-1),(-1,-1),(1,1),(-1,1),(1,0),(-1,0),(0,-1),(0,1)):
                x=p[0]+dx*(d+w/2);y=p[1]+dy*d
                box=(x-w/2,y-h/2,x+w/2,y+h/2)
                if box[0]<12 or box[2]>748 or box[1]<10 or box[3]>440:continue
                overlap=lambda a,b:min(a[2],b[2])>max(a[0],b[0]) and min(a[3],b[3])>max(a[1],b[1])
                hits=sum(overlap(box,b) for b in placed)+sum(overlap(box,(u-8,v-8,u+8,v+8)) for u,v in all_points)
                linehits=sum(point_segment_distance((x,y),a,b)<h/2+3 for a,b in edges)
                candidates.append((hits*1000+linehits*4+d,box,x,y,d,hits))
        require(bool(candidates),'label outside viewport')
        _,box,x,y,d,hits=min(candidates,key=lambda c:c[0])
        require(hits==0,'label congestion; split diagram or enlarge bounds')
        placed.append(box)
        if d>=48:body+=line(*p,x,y,'dash')
        body+=txt(x,y+7,name,size=24)
    if any(visible[n] and o['kind']=='histogram' for n,o in objects.items()):
        body+=txt(380,425,'Frequency density' if language!='zh-CN' else '频数密度',size=20)
    if any(visible[n] and o['kind']=='cumulative-frequency' for n,o in objects.items()):
        body+=txt(380,425,'Grouped cumulative frequency (linear interpolation)' if language!='zh-CN' else '分组累计频数（线性插值）',size=20)
    if any(visible[n] and o['kind'] in ('cuboid','pyramid','cone','triangular-prism','cylinder') for n,o in objects.items()):
        body+=txt(380,425,'Oblique schematic; not true projected lengths' if language!='zh-CN' else '斜投影示意，投影长度不等于实际长度',size=20)
    title='数学组合图形' if language=='zh-CN' else 'Composite mathematical diagram'
    return _svg(f'<g data-figure-kind="scene">{body}</g>',title,uid,'0 0 760 455',defs)
