"""Deterministic, theme-aware SVG. Presets have fixed, documented mathematics."""
import math
from html import escape

def _svg(body, label, uid, viewbox="0 0 880 440", defs=""):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="{viewbox}" role="img" aria-label="{escape(label,quote=True)}"><title>{escape(label)}</title><defs><marker id="{uid}-a" markerWidth="5" markerHeight="5" refX="8" refY="4" viewBox="0 0 8 8" orient="auto" markerUnits="strokeWidth"><path d="M0 0 L8 4 L0 8 Z" fill="var(--accent)"/></marker><marker id="{uid}-b" markerWidth="5" markerHeight="5" refX="8" refY="4" viewBox="0 0 8 8" orient="auto" markerUnits="strokeWidth"><path d="M0 0 L8 4 L0 8 Z" fill="var(--secondary)"/></marker>{defs}</defs>{body}</svg>'''

def projection(uid):
    # O=(0,0), A=(3,2), B=(4,0), H=(3,0); scale=120 px/unit.
    grid=''.join(f'<path class="grid" d="M{x} 66 V330"/>' for x in range(160,761,120))+''.join(f'<path class="grid" d="M160 {y} H760"/>' for y in range(90,331,120))
    body=f'''{grid}<path class="axis" d="M90 330 H835 M160 385 V22"/><path class="dash" d="M520 90 V330"/><path class="a" d="M160 330 L520 90" marker-end="url(#{uid}-a)"/><path class="b" d="M160 330 H640" marker-end="url(#{uid}-b)"/><path class="axis" d="M503 330 V313 H520"/><path class="axis" d="M240 330 A80 80 0 0 0 226.56 285.62"/><text x="251" y="311" class="math-label">θ</text><text x="237" y="126" class="math-label a-text">a = (3, 2)</text><text x="650" y="317" class="math-label b-text">b</text><text x="130" y="365" class="small">O</text><text x="510" y="365" class="small">H</text><text x="640" y="365" class="small">B</text><text x="530" y="80" class="small">A</text><path class="a" d="M160 387 H520" style="stroke-width:2"/><path class="a" d="M160 376 V398 M520 376 V398" style="stroke-width:2"/><text x="340" y="429" text-anchor="middle" class="small a-text">有向投影 = 3</text>'''
    return _svg(body,'向量 a=(3,2)，b=(4,0)，a 在 b 方向的有向投影为 3。',uid)

def quadratic(uid):
    # y=(x-2)^2+1, x from 0 to 4. Equal x/y scale 68 px.
    X=lambda x:304+68*x; Y=lambda y:392-68*y
    path=' '.join(('M' if i==0 else 'L')+f'{X(i/20):.2f} {Y((i/20-2)**2+1):.2f}' for i in range(81))
    body=f'''<path class="axis" d="M220 392 H690 M304 415 V20"/><path class="dash" d="M440 25 V392"/><path class="a" d="{path}"/><circle class="point" cx="440" cy="324" r="8"/><text x="456" y="316" class="small">(2, 1)</text><text x="705" y="396" class="math-label">x</text><text x="280" y="30" class="math-label">y</text><text x="278" y="425" class="small">0</text><text x="433" y="425" class="small">2</text><text x="568" y="425" class="small">4</text><text x="270" y="330" class="small">1</text><text x="535" y="72" class="small a-text">y = (x − 2)² + 1</text>'''
    return _svg(body,'二次函数 y=(x−2)²+1，顶点 (2,1)，对称轴 x=2。',uid,"190 0 580 440")

def derivative(uid):
    # y=x^2, P=(1,1), Q=(2,4), secant y=3x-2, tangent y=2x-1. Scale 65.
    X=lambda x:310+65*x; Y=lambda y:390-65*y
    path=' '.join(('M' if i==0 else 'L')+f'{X(i/25):.2f} {Y((i/25)**2):.2f}' for i in range(56))
    body=f'''<path class="axis" d="M205 390 H690 M310 419 V26"/><path class="a" d="{path}"/><path class="b" d="M{X(.5)} {Y(0)} L{X(2.3)} {Y(3.6)}"/><path class="dash" d="M{X(.6666667)} {Y(0)} L{X(2.4)} {Y(5.2)}"/><circle class="point" cx="375" cy="325" r="7"/><circle class="point" cx="440" cy="130" r="7"/><text x="342" y="305" class="small">P</text><text x="448" y="120" class="small">Q</text><text x="487" y="170" class="small b-text">切线斜率 2</text><text x="485" y="48" class="small">割线斜率 3</text><text x="668" y="420" class="math-label">x</text><text x="285" y="38" class="math-label">y</text><text x="283" y="418" class="small">0</text><text x="367" y="418" class="small">1</text><text x="432" y="418" class="small">2</text>'''
    return _svg(body,'抛物线 y=x²，P=(1,1)，Q=(2,4)，割线斜率3，P点切线斜率2。',uid,"190 0 540 440")

FIGURES={'projection':projection,'quadratic':quadratic,'derivative':derivative}

def negative_projection(uid):
    # O=(0,0), A=(-3,2), B=(4,0), H=(-3,0), 95 SVG units per coordinate.
    body=f'''<path class="axis" d="M45 310 H845 M395 365 V38"/><path class="dash" d="M110 120 V310"/><path class="a" d="M395 310 L110 120" marker-end="url(#{uid}-a)"/><path class="b" d="M395 310 H775" marker-end="url(#{uid}-b)"/><path class="axis" d="M110 292 H128 V310"/><text x="90" y="91" class="math-label a-text">a = (−3, 2)</text><text x="780" y="291" class="math-label b-text">b</text><text x="407" y="352" class="small">O</text><text x="98" y="352" class="small">H</text><path class="a" d="M395 386 H110" marker-end="url(#{uid}-a)"/><text x="252" y="424" text-anchor="middle" class="small a-text">有向投影 = −3</text>'''
    return _svg(body,'a=(-3,2)，b=(4,0)，有向投影为−3，沿 b 的反方向。',uid)

def restricted_quadratic(uid):
    # y=(x−2)^2+1, x in [3,5] solid, remainder dashed; independent axis scales.
    X=lambda x:100+128*x; Y=lambda y:390-32*y
    curve=lambda lo,hi: ' '.join(('M' if i==0 else 'L')+f'{X(lo+(hi-lo)*i/80):.2f} {Y((lo+(hi-lo)*i/80-2)**2+1):.2f}' for i in range(81))
    return _svg(f'''<rect x="{X(3)}" y="50" width="{X(5)-X(3)}" height="340" fill="var(--surface)"/><path class="axis" d="M70 390 H830 M100 410 V30"/><path class="dash" d="{curve(0,3)}"/><path class="a" d="{curve(3,5)}"/><circle class="point" cx="{X(3)}" cy="{Y(2)}" r="8"/><circle class="point" cx="{X(5)}" cy="{Y(10)}" r="8"/><path class="dash" d="M{X(3)} {Y(2)} H100"/><text x="{X(3)+14}" y="{Y(2)+37}" class="small a-text">(3, 2)</text><path class="dash" d="M{X(2)} {Y(1)-62} V{Y(1)}"/><text x="{X(2)-115}" y="{Y(1)-70}" class="small">顶点 (2, 1)</text><text x="{X(3)+20}" y="85" class="small a-text">允许区间 [3,5]</text><text x="{X(2)-10}" y="429" class="small">2</text><text x="{X(3)-10}" y="429" class="small">3</text><text x="{X(5)-10}" y="429" class="small">5</text><text x="75" y="{Y(2)+10}" class="small">2</text><text x="62" y="{Y(10)+10}" class="small">10</text><text x="830" y="429" class="math-label">x</text><text x="65" y="44" class="math-label">y</text>''','y=(x−2)²+1，限制 x∈[3,5]，最小值 2 在 x=3 取得；虚线为区间外的函数。',uid)

FIGURES.update({'negative-projection':negative_projection,'restricted-quadratic':restricted_quadratic})

def fraction_bar(uid):
    # 3/4: four equal rectangles, three highlighted.
    body=''.join(f'<rect x="{80+i*180}" y="120" width="180" height="130" fill="{"var(--secondary)" if i<3 else "var(--surface)"}" stroke="var(--ink)" stroke-width="2.5"/>' for i in range(4))
    body+='<path class="a" d="M80 278 V300 H620 V278"/><text x="350" y="350" text-anchor="middle" class="math-label a-text">3/4</text><text x="440" y="85" text-anchor="middle" class="small">平均分成 4 份</text>'
    return _svg(body,'一个整体平均分为四份，涂色三份，表示四分之三。',uid)

def triangle_angles(uid):
    # Isosceles triangle, base angles 50°, apex 80°, equal coordinate scale.
    import math
    x1,x2,y=200,680,350; apex_y=y-240*math.tan(math.radians(50))
    body=f'<path class="a" d="M{x1} {y} L{x2} {y} L440 {apex_y:.3f} Z"/><text x="244" y="330" class="math-label">50°</text><text x="570" y="330" class="math-label">50°</text><text x="440" y="140" text-anchor="middle" class="math-label a-text">80°</text>'
    return _svg(body,'等腰三角形，两个底角各为50度，顶角80度。',uid)

FIGURES.update({'fraction-bar':fraction_bar,'triangle-angles':triangle_angles})

def _pairing_object(kind,cx,cy):
    x,y=f'{cx:g}',f'{cy:g}'
    if kind=='apple':
        shape=(f'<circle cx="{x}" cy="{y}" r="30" fill="var(--accent)" fill-opacity=".18" stroke="var(--accent)" stroke-width="4"/>'
               f'<path d="M{x} {cy-30:g} V{cy-44:g}" stroke="var(--accent)" stroke-width="4" fill="none"/>'
               f'<ellipse cx="{cx+11:g}" cy="{cy-43:g}" rx="11" ry="6" fill="var(--secondary)" transform="rotate(-24 {cx+11:g} {cy-43:g})"/>')
    elif kind=='pear':
        shape=(f'<path d="M{x} {cy-34:g} C{cx-11:g} {cy-20:g} {cx-28:g} {cy-6:g} {cx-28:g} {cy+12:g} C{cx-28:g} {cy+30:g} {cx-14:g} {cy+36:g} {x} {cy+36:g} C{cx+14:g} {cy+36:g} {cx+28:g} {cy+30:g} {cx+28:g} {cy+12:g} C{cx+28:g} {cy-6:g} {cx+11:g} {cy-20:g} {x} {cy-34:g} Z" fill="var(--secondary)" fill-opacity=".18" stroke="var(--secondary)" stroke-width="4"/>'
               f'<path d="M{x} {cy-34:g} V{cy-46:g}" stroke="var(--secondary)" stroke-width="4" fill="none"/>')
    elif kind=='square':
        shape=f'<rect x="{cx-28:g}" y="{cy-28:g}" width="56" height="56" fill="var(--accent)" fill-opacity=".18" stroke="var(--accent)" stroke-width="4"/>'
    elif kind=='circle':
        shape=f'<circle cx="{x}" cy="{y}" r="28" fill="var(--secondary)" fill-opacity=".18" stroke="var(--secondary)" stroke-width="4"/>'
    else: raise ValueError(f'unknown pairing object: {kind}')
    return f'<g data-object="{kind}" data-cx="{x}" data-cy="{y}">{shape}</g>'

def _object_pairing(uid,left_kind,left_xs,right_kind,right_xs,matched_xs,left_label,right_label,unmatched_label,unmatched_x,unmatched_y,aria):
    # Two labelled rows at y=100/280; only matched_xs receive vertical one-to-one connectors.
    body=f'<text x="20" y="42" class="small">{escape(left_label)}</text><text x="20" y="220" class="small">{escape(right_label)}</text>'
    body+=''.join(_pairing_object(left_kind,x,100) for x in left_xs)
    body+=''.join(_pairing_object(right_kind,x,280) for x in right_xs)
    left_bottom=100+(30 if left_kind=='apple' else 28)
    right_top=280-(34 if right_kind=='pear' else 28)
    for i,x in enumerate(matched_xs):
        body+=f'<path class="a" data-pair="left-{i+1} right-{i+1}" d="M{x:g} {left_bottom+3:g} V{right_top-3:g}"/>'
    body+=f'<text x="{unmatched_x:g}" y="{unmatched_y:g}" text-anchor="middle" class="small">{escape(unmatched_label)}</text>'
    return _svg(body,aria,uid,"0 0 760 380")

def object_pairing_3_2(uid):
    return _object_pairing(uid,'apple',[250,435,620],'pear',[250,435],[250,435],'苹果 3 个','梨 2 个','未配对',620,180,'计数配对图：3 个苹果与 2 个梨，2 条一对一连线，1 个苹果未配对。')

def object_pairing_2_5(uid):
    return _object_pairing(uid,'square',[250,362.5],'circle',[250,362.5,475,587.5,700],[250,362.5],'正方形 2 个','圆形 5 个','未配对 3 个',587.5,350,'计数配对图：2 个正方形与 5 个圆形，2 条一对一连线，3 个圆形未配对。')

def _stick_row(cx,cy,count,height=44):
    width,gap=16,10
    total=count*width+(count-1)*gap
    x0=cx-total/2
    return ''.join(f'<rect class="stick" x="{x0+i*(width+gap):g}" y="{cy-height/2:g}" width="{width}" height="{height}" rx="4" fill="var(--accent)" fill-opacity=".22" stroke="var(--accent)" stroke-width="3"/>' for i in range(count))

def _number_bond(uid,whole,parts,aria):
    # Whole box y=56–134; separate part boxes y=210–310. Repeated sticks are never one group.
    body=f'<text x="380" y="42" text-anchor="middle" class="small">整体 {whole}</text>'
    body+='<rect x="230" y="56" width="300" height="78" fill="var(--surface)" stroke="var(--accent)" stroke-width="3"/>'
    body+=f'<g data-group="whole" data-label="{whole}">{_stick_row(380,95,whole,44)}</g>'
    body+='<path class="a" d="M380 134 L230 208"/><path class="a" d="M380 134 L530 208"/>'
    for i,(count,label) in enumerate(parts):
        cx=230 if i==0 else 530; unknown=label=='?'; part_name='left' if i==0 else 'right'
        stroke='var(--muted)' if unknown else 'var(--accent)'; dash=' stroke-dasharray="9 7"' if unknown else ''; text_class='small a-text' if unknown else 'small'
        body+=f'<g data-group="part" data-part="{part_name}" data-label="{escape(label)}"><rect x="{cx-110}" y="210" width="220" height="100" fill="var(--surface)" stroke="{stroke}" stroke-width="3"{dash}/>{_stick_row(cx,260,count,44)}</g>'
        body+=f'<text x="{cx}" y="354" text-anchor="middle" class="{text_class}">部分 {escape(label)}</text>'
    return _svg(body,aria,uid,"0 0 760 380")

def number_bond_5(uid):
    return _number_bond(uid,5,[(2,'2'),(3,'3')],'合与分图：整体 5 根计数棒，分成部分 2 和部分 3；整体与各部分分别标注。')

def number_bond_6(uid):
    return _number_bond(uid,6,[(2,'2'),(4,'4')],'合与分图：整体 6 根计数棒，分成部分 2 和部分 4；整体与各部分分别标注。')

def number_bond_7(uid):
    return _number_bond(uid,7,[(3,'3'),(4,'4')],'合与分图：整体 7 根计数棒，分成部分 3 和部分 4；整体与各部分分别标注。')

def number_bond_6_question(uid):
    return _number_bond(uid,6,[(2,'2'),(4,'?')],'合与分问题图：整体 6 根计数棒，已知部分 2，另一部分是问号；数一数问号部分的计数棒。')

def number_bond_7_question(uid):
    return _number_bond(uid,7,[(3,'3'),(4,'?')],'合与分问题图：整体 7 根计数棒，已知部分 3，另一部分是问号；数一数问号部分的计数棒。')

FIGURES.update({'object-pairing-3-2':object_pairing_3_2,'object-pairing-2-5':object_pairing_2_5,'number-bond-5':number_bond_5,'number-bond-6':number_bond_6,'number-bond-7':number_bond_7,'number-bond-6-question':number_bond_6_question,'number-bond-7-question':number_bond_7_question})
_EN={
'向量 a=(3,2)，b=(4,0)，a 在 b 方向的有向投影为 3。':'Vectors a=(3,2), b=(4,0); the signed scalar projection of a onto b is 3.',
'有向投影 = 3':'Projection = 3',
'二次函数 y=(x−2)²+1，顶点 (2,1)，对称轴 x=2。':'Quadratic y=(x−2)²+1; vertex (2,1), axis of symmetry x=2.',
'抛物线 y=x²，P=(1,1)，Q=(2,4)，割线斜率3，P点切线斜率2。':'Parabola y=x²; P=(1,1), Q=(2,4); secant gradient 3, tangent gradient at P 2.',
'切线斜率 2':'Tangent: 2','割线斜率 3':'Secant: 3',
'a=(-3,2)，b=(4,0)，有向投影为−3，沿 b 的反方向。':'a=(-3,2), b=(4,0); signed projection is −3, opposite to b.',
'有向投影 = −3':'Projection = −3',
'y=(x−2)²+1，限制 x∈[3,5]，最小值 2 在 x=3 取得；虚线为区间外的函数。':'y=(x−2)²+1 for x in [3,5]; minimum 2 at x=3; dashed curve is outside the domain.',
'顶点 (2, 1)':'Vertex (2, 1)','允许区间 [3,5]':'Domain [3,5]',
'一个整体平均分为四份，涂色三份，表示四分之三。':'One whole split into four equal parts; three shaded parts represent three quarters.',
'平均分成 4 份':'4 equal parts','等腰三角形，两个底角各为50度，顶角80度。':'Isosceles triangle: base angles 50° each, apex 80°.'
}
def render_figure(name,uid,language='zh-CN'):
    import re
    result=FIGURES[name](uid)
    if language!='zh-CN':
        for old,new in sorted(_EN.items(),key=lambda item:-len(item[0])):result=result.replace(old,new)
        if re.search(r'[\u3400-\u9fff]',result):raise ValueError(f'Untranslated SVG label: {name}')
    return result

def triangle_question(uid):
    # Same exact triangle geometry; withhold the apex value on question page.
    return triangle_angles(uid).replace('等腰三角形，两个底角各为50度，顶角80度。','等腰三角形，两个底角各为50度，求顶角。').replace('>80°</text>','>?</text>')
FIGURES['triangle-question']=triangle_question
_EN['等腰三角形，两个底角各为50度，求顶角。']='Isosceles triangle: base angles 50° each; find the apex angle.'
_EN.update({
'计数配对图：3 个苹果与 2 个梨，2 条一对一连线，1 个苹果未配对。':'Counting match diagram: 3 apples and 2 pears; 2 one-to-one connectors; 1 apple unmatched.',
'计数配对图：2 个正方形与 5 个圆形，2 条一对一连线，3 个圆形未配对。':'Counting match diagram: 2 squares and 5 circles; 2 one-to-one connectors; 3 circles unmatched.',
'合与分图：整体 5 根计数棒，分成部分 2 和部分 3；整体与各部分分别标注。':'Part-part-whole diagram: a whole of 5 counting sticks split into part 2 and part 3; whole and parts are labelled separately.',
'合与分图：整体 6 根计数棒，分成部分 2 和部分 4；整体与各部分分别标注。':'Part-part-whole diagram: a whole of 6 counting sticks split into part 2 and part 4; whole and parts are labelled separately.',
'合与分图：整体 7 根计数棒，分成部分 3 和部分 4；整体与各部分分别标注。':'Part-part-whole diagram: a whole of 7 counting sticks split into part 3 and part 4; whole and parts are labelled separately.',
'合与分问题图：整体 6 根计数棒，已知部分 2，另一部分是问号；数一数问号部分的计数棒。':'Part-part-whole question: a whole of 6 counting sticks; one part is 2 and the other part is a question mark; count the sticks in the question-mark part.',
'合与分问题图：整体 7 根计数棒，已知部分 3，另一部分是问号；数一数问号部分的计数棒。':'Part-part-whole question: a whole of 7 counting sticks; one part is 3 and the other part is a question mark; count the sticks in the question-mark part.'
})
_EN.update({
'苹果 3 个':'Apples: 3','梨 2 个':'Pears: 2',
'正方形 2 个':'Squares: 2','圆形 5 个':'Circles: 5','未配对 3 个':'3 unmatched','未配对':'Unmatched',
'整体 5':'Whole 5','整体 6':'Whole 6','整体 7':'Whole 7',
'部分 2':'Part 2','部分 3':'Part 3','部分 4':'Part 4','部分 ?':'Part ?'
})

# ---------------------------------------------------------------------------
# Local v4.0.0 solid-figure compatibility extension (same version identifier;
# not a new upstream release). All geometry below is deterministic.
#
# Cube/cuboid projection (explicit affine oblique parallel projection):
#   X = ox + s*(x + q*z),  Y = oy - s*(y + q*z),  q = sqrt(2)/4 = 0.353553...
#   with 0 <= x <= W, 0 <= y <= H, 0 <= z <= D and z increasing away from the
#   viewer. The parallel view direction from scene to camera is d=(q,q,-1);
#   a face with outward normal n is visible iff n.d > 0. Hence the visible
#   faces are front (z=0), right (x=W) and top (y=H), and the hidden vertex is
#   (0,0,D). Its three incident edges are dashed. Depth edges are drawn at half
#   their 3D length, so projected pixel lengths are schematic, never measurements.
#
# Nets: each face is a separate flat rectangle in one plane. The cuboid layout is
#   top (W x D) above front (W x H) above bottom (W x D); left (D x H) is to the
#   left of front, right (D x H) to its right, and back (W x H) to the right of
#   right. Shared edges are W between front/top and front/bottom, H between
#   front/left, front/right and right/back. Folding restores the box; opposite
#   pairs are congruent: front/back W x H, left/right D x H, top/bottom W x D.
# ---------------------------------------------------------------------------
_SOLID_Q = math.sqrt(2) / 4

SOLID_PRESETS = {
    'cube': {'kind': 'solid', 'dims': (1, 1, 1), 'scale': 230, 'center': (350, 230)},
    'cuboid': {'kind': 'solid', 'dims': (2, 1.5, 1), 'scale': 150, 'center': (350, 230)},
    'cube-net': {'kind': 'net', 'dims': (1, 1, 1), 'scale': 128, 'origin': (124, 48)},
    'cuboid-net': {'kind': 'net', 'dims': (2, 1.5, 1), 'scale': 104, 'origin': (68, 58)},
}
_VISIBLE_FACES = ('front', 'right', 'top')
_FACE_ZH = {'front': '前面', 'back': '后面', 'left': '左面', 'right': '右面', 'top': '上面', 'bottom': '下面'}
_FACE_OPPOSITE = {'front': 'back', 'back': 'front', 'left': 'right', 'right': 'left', 'top': 'bottom', 'bottom': 'top'}


def _num(v):
    if abs(v) < 0.005:
        v = 0.0
    text = f'{v:.2f}'.rstrip('0').rstrip('.')
    return text or '0'


def _vertex_id(v):
    return ''.join('1' if c else '0' for c in v)


def _centroid(points):
    return (sum(p[0] for p in points) / len(points), sum(p[1] for p in points) / len(points))


def _project_solid(dims, scale, center):
    W, H, D = dims
    raw = {}
    for x in (0, W):
        for y in (0, H):
            for z in (0, D):
                raw[(x, y, z)] = (scale * (x + _SOLID_Q * z), -scale * (y + _SOLID_Q * z))
    xs = [p[0] for p in raw.values()]
    ys = [p[1] for p in raw.values()]
    ox = center[0] - (min(xs) + max(xs)) / 2
    oy = center[1] - (min(ys) + max(ys)) / 2
    return {v: (ox + p[0], oy + p[1]) for v, p in raw.items()}, ox, oy


def _box_edges(dims):
    W, H, D = dims
    verts = [(x, y, z) for x in (0, W) for y in (0, H) for z in (0, D)]
    edges = []
    for i, a in enumerate(verts):
        for b in verts[i + 1:]:
            axis = [k for k in range(3) if a[k] != b[k]]
            if len(axis) != 1:
                continue
            axis = axis[0]
            adjacent = []
            for k in range(3):
                if k == axis:
                    continue
                if k == 0:
                    adjacent.append('left' if a[k] == 0 else 'right')
                elif k == 1:
                    adjacent.append('bottom' if a[k] == 0 else 'top')
                else:
                    adjacent.append('front' if a[k] == 0 else 'back')
            edges.append((a, b, axis, (W, H, D)[axis], tuple(adjacent)))
    return edges


def _box_faces(dims):
    W, H, D = dims
    return {
        'front': [(0, 0, 0), (W, 0, 0), (W, H, 0), (0, H, 0)],
        'back': [(0, 0, D), (W, 0, D), (W, H, D), (0, H, D)],
        'top': [(0, H, 0), (W, H, 0), (W, H, D), (0, H, D)],
        'bottom': [(0, 0, 0), (W, 0, 0), (W, 0, D), (0, 0, D)],
        'left': [(0, 0, 0), (0, H, 0), (0, H, D), (0, 0, D)],
        'right': [(W, 0, 0), (W, H, 0), (W, H, D), (W, 0, D)],
    }


def _box_solid(name, uid, aria):
    cfg = SOLID_PRESETS[name]
    W, H, D = cfg['dims']
    s = cfg['scale']
    pts, ox, oy = _project_solid(cfg['dims'], s, cfg['center'])
    edges = _box_edges(cfg['dims'])
    faces = _box_faces(cfg['dims'])
    hidden = [e for e in edges if not (set(e[4]) & set(_VISIBLE_FACES))]
    visible = [e for e in edges if set(e[4]) & set(_VISIBLE_FACES)]
    body = ''
    for a, b, axis, length, adjacent in hidden:
        (x1, y1), (x2, y2) = pts[a], pts[b]
        body += (f'<path class="hidden-edge" data-edge="{_vertex_id(a)}-{_vertex_id(b)}" '
                 f'data-a="{_vertex_id(a)}" data-b="{_vertex_id(b)}" data-visible="false" '
                 f'data-length3="{_num(length)}" data-adjacent="{",".join(adjacent)}" '
                 f'stroke-dasharray="8 7" d="M{_num(x1)} {_num(y1)} L{_num(x2)} {_num(y2)}"/>')
    fills = {'front': 'var(--accent)', 'right': 'var(--ink)', 'top': 'var(--secondary)'}
    opacities = {'front': '.12', 'right': '.06', 'top': '.12'}
    for fn in _VISIBLE_FACES:
        points = ' '.join(f'{_num(x)},{_num(y)}' for x, y in (pts[v] for v in faces[fn]))
        body += (f'<polygon class="face" data-face="{fn}" points="{points}" '
                 f'fill="{fills[fn]}" fill-opacity="{opacities[fn]}"/>')
    for a, b, axis, length, adjacent in visible:
        (x1, y1), (x2, y2) = pts[a], pts[b]
        body += (f'<path class="solid-edge" data-edge="{_vertex_id(a)}-{_vertex_id(b)}" '
                 f'data-a="{_vertex_id(a)}" data-b="{_vertex_id(b)}" data-visible="true" '
                 f'data-length3="{_num(length)}" data-adjacent="{",".join(adjacent)}" '
                 f'd="M{_num(x1)} {_num(y1)} L{_num(x2)} {_num(y2)}"/>')
    for v in sorted(pts):
        x, y = pts[v]
        body += (f'<g data-vertex="{_vertex_id(v)}" data-vx="{_num(v[0])}" data-vy="{_num(v[1])}" '
                 f'data-vz="{_num(v[2])}" data-px="{_num(x)}" data-py="{_num(y)}"/>')
    front_c = _centroid([pts[v] for v in faces['front']])
    top_c = _centroid([pts[v] for v in faces['top']])
    right_c = _centroid([pts[v] for v in faces['right']])
    body += f'<text x="{_num(front_c[0])}" y="{_num(front_c[1] + 12)}" text-anchor="middle" class="primary">前面</text>'
    body += f'<text x="{_num(top_c[0])}" y="42" text-anchor="middle" class="primary">上面</text>'
    body += f'<path class="guide" d="M{_num(top_c[0])} 58 V{_num(top_c[1] - 10)}"/>'
    body += f'<text x="740" y="{_num(right_c[1])}" text-anchor="end" class="primary">右面</text>'
    body += f'<path class="guide" d="M{_num(right_c[0] + 12)} {_num(right_c[1])} H655"/>'
    body += '<text x="22" y="410" class="note">不可见面（虚线为隐藏棱）</text>'
    body += f'<text x="22" y="458" class="small">{_FACE_ZH["back"]} · {_FACE_ZH["left"]} · {_FACE_ZH["bottom"]}</text>'
    body += '<text x="740" y="38" text-anchor="end" class="tiny">投影长度≠实际棱长</text>'
    root = (f'<g data-figure="{name}" data-kind="solid" data-dims="{_num(W)},{_num(H)},{_num(D)}" '
            f'data-scale="{_num(s)}" data-origin-x="{_num(ox)}" data-origin-y="{_num(oy)}" '
            f'data-q="{_SOLID_Q:.6f}" data-visible-faces="{",".join(_VISIBLE_FACES)}" '
            f'data-hidden-vertex="{_vertex_id((0, 0, D))}">{body}</g>')
    return _svg(root, aria, uid, "0 0 760 480")


def _box_net(name, uid, aria):
    cfg = SOLID_PRESETS[name]
    W, H, D = cfg['dims']
    s = cfg['scale']
    x0, y0 = cfg['origin']
    specs = {
        'top': (x0 + D * s, y0, W * s, D * s, W, D),
        'front': (x0 + D * s, y0 + D * s, W * s, H * s, W, H),
        'bottom': (x0 + D * s, y0 + (D + H) * s, W * s, D * s, W, D),
        'left': (x0, y0 + D * s, D * s, H * s, D, H),
        'right': (x0 + (D + W) * s, y0 + D * s, D * s, H * s, D, H),
        'back': (x0 + (D + W + D) * s, y0 + D * s, W * s, H * s, W, H),
    }
    fills = {'front': 'var(--accent)', 'back': 'var(--accent)', 'left': 'var(--secondary)',
             'right': 'var(--secondary)', 'top': 'var(--ink)', 'bottom': 'var(--ink)'}
    opacities = {'front': '.10', 'back': '.10', 'left': '.10', 'right': '.10', 'top': '.05', 'bottom': '.05'}
    body = ''
    for fn in ('top', 'front', 'bottom', 'left', 'right', 'back'):
        x, y, w, h, dw, dh = specs[fn]
        body += (f'<g data-face="{fn}" data-opposite="{_FACE_OPPOSITE[fn]}" data-w="{_num(dw)}" '
                 f'data-h="{_num(dh)}" data-x="{_num(x)}" data-y="{_num(y)}" '
                 f'data-px-w="{_num(w)}" data-px-h="{_num(h)}">'
                 f'<rect class="face" x="{_num(x)}" y="{_num(y)}" width="{_num(w)}" height="{_num(h)}" '
                 f'fill="{fills[fn]}" fill-opacity="{opacities[fn]}"/>'
                 f'<text x="{_num(x + w / 2)}" y="{_num(y + h / 2 + 12)}" text-anchor="middle" '
                 f'class="primary">{_FACE_ZH[fn]}</text></g>')
    body += '<text x="22" y="466" class="note">平面展开图：不是同时可见的面</text>'
    root = (f'<g data-figure="{name}" data-kind="net" data-dims="{_num(W)},{_num(H)},{_num(D)}" '
            f'data-unit="{_num(s)}" data-origin-x="{_num(x0)}" data-origin-y="{_num(y0)}">{body}</g>')
    return _svg(root, aria, uid, "0 0 760 480")


def _cylinder(uid, aria):
    cx, top_y, bottom_y, rx, ry = 350, 130, 350, 150, 46
    body = (f'<path class="hidden-edge" data-arc="rear" data-base="bottom" data-cx="{_num(cx)}" '
            f'data-cy="{_num(bottom_y)}" data-rx="{_num(rx)}" data-ry="{_num(ry)}" stroke-dasharray="8 7" '
            f'd="M{_num(cx - rx)} {_num(bottom_y)} A{_num(rx)} {_num(ry)} 0 0 1 {_num(cx + rx)} {_num(bottom_y)}"/>')
    body += f'<path class="solid-edge" data-generator="left" d="M{_num(cx - rx)} {_num(top_y)} V{_num(bottom_y)}"/>'
    body += f'<path class="solid-edge" data-generator="right" d="M{_num(cx + rx)} {_num(top_y)} V{_num(bottom_y)}"/>'
    body += (f'<ellipse class="face" data-base="top" data-cx="{_num(cx)}" data-cy="{_num(top_y)}" '
             f'data-rx="{_num(rx)}" data-ry="{_num(ry)}" cx="{_num(cx)}" cy="{_num(top_y)}" '
             f'rx="{_num(rx)}" ry="{_num(ry)}" fill="var(--surface)" fill-opacity=".55"/>')
    body += (f'<path class="solid-edge" data-arc="front" data-base="bottom" data-cx="{_num(cx)}" '
             f'data-cy="{_num(bottom_y)}" data-rx="{_num(rx)}" data-ry="{_num(ry)}" '
             f'd="M{_num(cx + rx)} {_num(bottom_y)} A{_num(rx)} {_num(ry)} 0 0 1 {_num(cx - rx)} {_num(bottom_y)}"/>')
    body += f'<text x="{_num(cx)}" y="{_num(top_y + 11)}" text-anchor="middle" class="primary">上底面</text>'
    body += f'<text x="{_num(cx)}" y="430" text-anchor="middle" class="primary">下底面</text>'
    body += f'<path class="guide" d="M{_num(cx)} 414 V{_num(bottom_y + ry + 2)}"/>'
    body += f'<text x="740" y="240" text-anchor="end" class="primary">侧面</text>'
    body += f'<path class="guide" d="M{_num(cx + rx + 160)} 240 H{_num(cx + rx + 18)}"/>'
    body += '<text x="22" y="38" class="tiny">椭圆是圆形底面的投影</text>'
    body += '<text x="22" y="78" class="tiny">侧面是曲面，不是平面</text>'
    body += '<text x="740" y="466" text-anchor="end" class="tiny">虚线：被遮挡的弧</text>'
    root = (f'<g data-figure="cylinder" data-kind="solid" data-cx="{_num(cx)}" data-top-y="{_num(top_y)}" '
            f'data-bottom-y="{_num(bottom_y)}" data-rx="{_num(rx)}" data-ry="{_num(ry)}">{body}</g>')
    return _svg(root, aria, uid, "0 0 760 480")


def _sphere(uid, aria):
    cx, cy, r = 380, 230, 140
    defs = (f'<radialGradient id="{uid}-sphere" cx="35%" cy="30%" r="78%">'
            '<stop offset="0%" stop-color="var(--paper)"/>'
            '<stop offset="55%" stop-color="var(--surface)"/>'
            '<stop offset="100%" stop-color="var(--accent)" stop-opacity=".55"/>'
            '</radialGradient>')
    body = (f'<circle data-shape="silhouette" cx="{_num(cx)}" cy="{_num(cy)}" r="{_num(r)}" '
            f'fill="url(#{uid}-sphere)"/>')
    body += (f'<ellipse data-helper="true" cx="{_num(cx)}" cy="{_num(cy)}" rx="{_num(r)}" ry="42" '
             f'fill="none" class="leader" opacity=".55"/>')
    body += f'<text x="740" y="{_num(cy)}" text-anchor="end" class="primary">曲面</text>'
    body += f'<path class="guide" d="M660 {_num(cy)} H{_num(cx + r - 20)}"/>'
    body += '<text x="22" y="38" class="tiny">球面是曲面，不是平面圆盘</text>'
    body += '<text x="22" y="78" class="tiny">轮廓与辅助线不是棱</text>'
    root = (f'<g data-figure="sphere" data-kind="solid" data-cx="{_num(cx)}" data-cy="{_num(cy)}" '
            f'data-r="{_num(r)}">{body}</g>')
    return _svg(root, aria, uid, "0 0 760 480", defs)


FIGURES.update({
    'cube': lambda uid: _box_solid('cube', uid, '正方体示意图：固定斜投影；前面、上面、右面可见，后面、左面、下面被遮挡，虚线表示被遮挡的棱。投影长度不是实际棱长。'),
    'cuboid': lambda uid: _box_solid('cuboid', uid, '长方体示意图：固定斜投影；前面、上面、右面可见，后面、左面、下面被遮挡，虚线表示被遮挡的棱。投影长度不是实际棱长。'),
    'cube-net': lambda uid: _box_net('cube-net', uid, '正方体平面展开图示意：各面平铺在同一平面，并按前面、后面、左面、右面、上面、下面标注；这不是立体中同时可见的面。'),
    'cuboid-net': lambda uid: _box_net('cuboid-net', uid, '长方体平面展开图示意：各面平铺在同一平面，并按前面、后面、左面、右面、上面、下面标注；这不是立体中同时可见的面。'),
    'cylinder': lambda uid: _cylinder(uid, '圆柱示意图：平行全等的圆形底面投影为椭圆，侧面是曲面，虚线表示被遮挡的后侧底面弧。'),
    'sphere': lambda uid: _sphere(uid, '球体示意图：圆形轮廓内局部渐变表示球面；轮廓和辅助线不是棱，球面是曲面。'),
})

_EN.update({
    '正方体示意图：固定斜投影；前面、上面、右面可见，后面、左面、下面被遮挡，虚线表示被遮挡的棱。投影长度不是实际棱长。': 'Cube schematic: fixed oblique projection; front, top and right faces are visible; back, left and bottom are hidden; dashed lines are hidden edges. Projected lengths are not true edge lengths.',
    '长方体示意图：固定斜投影；前面、上面、右面可见，后面、左面、下面被遮挡，虚线表示被遮挡的棱。投影长度不是实际棱长。': 'Cuboid schematic: fixed oblique projection; front, top and right faces are visible; back, left and bottom are hidden; dashed lines are hidden edges. Projected lengths are not true edge lengths.',
    '正方体平面展开图示意：各面平铺在同一平面，并按前面、后面、左面、右面、上面、下面标注；这不是立体中同时可见的面。': 'Cube net schematic: faces laid flat in one plane and labelled front, back, left, right, top and bottom; these are not faces seen simultaneously on a solid.',
    '长方体平面展开图示意：各面平铺在同一平面，并按前面、后面、左面、右面、上面、下面标注；这不是立体中同时可见的面。': 'Cuboid net schematic: faces laid flat in one plane and labelled front, back, left, right, top and bottom; these are not faces seen simultaneously on a solid.',
    '圆柱示意图：平行全等的圆形底面投影为椭圆，侧面是曲面，虚线表示被遮挡的后侧底面弧。': 'Cylinder schematic: parallel congruent circular bases project as ellipses; the side is curved; the dashed arc is the hidden rear base.',
    '球体示意图：圆形轮廓内局部渐变表示球面；轮廓和辅助线不是棱，球面是曲面。': 'Sphere schematic: a local gradient inside a circular silhouette represents the curved surface; the silhouette and helper lines are not edges.',
    '不可见面（虚线为隐藏棱）': 'Hidden faces (dashed = hidden edges)',
    '后面 · 左面 · 下面': 'Back · Left · Bottom',
    '投影长度≠实际棱长': 'Schematic: not to scale',
    '平面展开图：不是同时可见的面': 'Flat net: not faces seen all at once',
    '椭圆是圆形底面的投影': 'Ellipses are projections of circular bases',
    '侧面是曲面，不是平面': 'The side is curved, not a flat rectangle',
    '虚线：被遮挡的弧': 'Dashed: hidden arc',
    '球面是曲面，不是平面圆盘': 'Sphere surface is curved, not a flat disc',
    '轮廓与辅助线不是棱': 'Silhouette and helper lines are not edges',
    '前面': 'Front', '后面': 'Back', '左面': 'Left', '右面': 'Right', '上面': 'Top', '下面': 'Bottom',
    '上底面': 'Top base', '下底面': 'Bottom base', '侧面': 'Curved side', '曲面': 'Curved surface',
})

# Production presets: fixed mathematical parameters, never arbitrary SVG input.
def _clock(uid, hour, minute):
    cx,cy,r=380,220,184
    def point(angle,length):
        theta=math.radians(angle)
        return cx+length*math.sin(theta),cy-length*math.cos(theta)
    body=f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="var(--ink)" stroke-width="3"/>'
    for i in range(60):
        x,y=point(i*6,r-3); a,b=point(i*6,r-(16 if i%5==0 else 8))
        body+=f'<line x1="{a:.3f}" y1="{b:.3f}" x2="{x:.3f}" y2="{y:.3f}" stroke="var(--ink)" stroke-width="{3 if i%5==0 else 1}"/>'
    for i in range(1,13):
        x,y=point(i*30,145)
        body+=f'<text x="{x:.3f}" y="{y+10:.3f}" text-anchor="middle" font-size="30">{i}</text>'
    for kind,angle,length,colour,width in (("hour",(hour%12)*30+minute/2,88,"accent",10),("minute",minute*6,128,"secondary",6)):
        x,y=point(angle,length)
        body+=f'<line data-hand="{kind}" data-angle="{angle}" x1="{cx}" y1="{cy}" x2="{x:.3f}" y2="{y:.3f}" stroke="var(--{colour})" stroke-width="{width}" stroke-linecap="round"/>'
    body+=f'<circle cx="{cx}" cy="{cy}" r="8" fill="var(--ink)"/>'
    return _svg(body,'Analog clock with hour and minute hands.',uid,"0 0 760 440")


def _base_ten_sticks(uid, value):
    tens,ones=divmod(value,10)
    body=''
    # Each bundle contains exactly ten drawn sticks. 100 is ten tens, not one ten.
    for j in range(tens):
        x=74+(j%5)*122; y=45+(j//5)*174
        group=''.join(f'<line data-stick="ten" x1="{x+i*5}" y1="{y}" x2="{x+i*5}" y2="{y+112}" stroke="var(--accent)" stroke-width="3" stroke-linecap="round"/>' for i in range(10))
        group+=f'<rect x="{x-4}" y="{y+48}" width="53" height="15" rx="3" fill="var(--secondary)"/>'
        body+=f'<g data-bundle="ten">{group}</g>'
    for i in range(ones):
        x=80+i*18
        body+=f'<line data-stick="one" x1="{x}" y1="250" x2="{x}" y2="362" stroke="var(--accent)" stroke-width="5" stroke-linecap="round"/>'
    return _svg(body,'Counting sticks grouped in bundles of ten, with separate single sticks.',uid,"0 0 760 440")


def _place_value(uid, value):
    digits=[value//100,(value//10)%10,value%10]
    body=''
    for i,(power,digit,label) in enumerate(zip((100,10,1),digits,("百位","十位","个位"))):
        x=130+i*250
        body+=f'<g data-place="{power}" data-digit="{digit}"><text x="{x}" y="45" text-anchor="middle" font-size="33">{label}</text><line x1="{x}" x2="{x}" y1="80" y2="365" stroke="var(--muted)" stroke-width="5"/>'
        for j in range(digit):
            body+=f'<circle data-bead="true" cx="{x}" cy="{348-j*29}" r="13" fill="var(--accent)" stroke="var(--paper)" stroke-width="2"/>'
        body+=f'<text x="{x}" y="410" text-anchor="middle" font-size="38">{digit}</text></g>'
    return _svg(body,'Place value counter: hundreds, tens and ones; each bead represents one unit of its column.',uid,"0 0 760 440")


def unit_circle_30(uid):
    # Exact mathematical coordinates (sqrt(3)/2, 1/2); y screen coordinate is reversed.
    cx,cy,r=360,220,155
    x=cx+r*math.sqrt(3)/2; y=cy-r/2
    body=f'<path class="axis" d="M145 220 H570 M360 410 V28"/><circle cx="{cx}" cy="{cy}" r="{r}" class="axis"/><path class="a" d="M{cx} {cy} L{x:.3f} {y:.3f}"/><path class="dash" d="M{x:.3f} {y:.3f} V{cy}"/><path class="axis" d="M410 220 A50 50 0 0 0 403.301 195"/><circle cx="{x:.3f}" cy="{y:.3f}" r="7" class="point"/><text x="425" y="205" class="small">30°</text><text x="512" y="131" class="small">(√3/2, 1/2)</text><text x="568" y="247" class="small">x</text><text x="375" y="34" class="small">y</text><text x="334" y="248" class="small">O</text>'
    return _svg(body,'Unit circle: angle 30 degrees from positive x-axis, point (sqrt(3)/2, 1/2).',uid,"0 0 760 440")


def interval_closed_open(uid):
    body='<path class="axis" d="M75 220 H690"/><path class="a" d="M230 220 H530"/><circle cx="230" cy="220" r="10" fill="var(--accent)"/><circle cx="530" cy="220" r="10" fill="var(--paper)" stroke="var(--accent)" stroke-width="4"/><text x="230" y="268" text-anchor="middle" class="small">1</text><text x="530" y="268" text-anchor="middle" class="small">4</text><text x="380" y="145" text-anchor="middle" class="small">[1, 4)</text>'
    return _svg(body,'Number line interval from 1 inclusive to 4 exclusive.',uid,"0 0 760 380")


def normal_symmetric(uid):
    # Standard normal shape sampled over [-3,3]; no shaded probability or scale claim.
    cx,cy=380,325
    pts=[(cx+100*t,cy-235*math.exp(-t*t/2)) for t in (i/20 for i in range(-60,61))]
    path=' '.join(('M' if i==0 else 'L')+f'{x:.3f} {y:.3f}' for i,(x,y) in enumerate(pts))
    body=f'<path class="axis" d="M60 325 H700"/><path class="dash" d="M380 90 V325"/><path class="a" d="{path}"/><text x="380" y="367" text-anchor="middle" class="small">μ</text><text x="280" y="367" text-anchor="middle" class="small">μ−σ</text><text x="480" y="367" text-anchor="middle" class="small">μ+σ</text>'
    return _svg(body,'Schematic normal density symmetric about the mean; horizontal units are standard deviations.',uid,"0 0 760 440")


FIGURES.update({
    **{f'clock-{h}-{m:02d}': (lambda uid,h=h,m=m: _clock(uid,h,m)) for h,m in ((3,0),(3,30),(8,15),(6,45),(12,0))},
    **{f'sticks-{v}': (lambda uid,v=v: _base_ten_sticks(uid,v)) for v in (23,45,100)},
    **{f'place-value-{v}': (lambda uid,v=v: _place_value(uid,v)) for v in (23,32,45,100)},
    'unit-circle-30':unit_circle_30,
    'interval-closed-open':interval_closed_open,
    'normal-symmetric':normal_symmetric,
})
_EN.update({'百位':'Hundreds','十位':'Tens','个位':'Ones'})
