"""Deterministic, theme-aware SVG. Presets have fixed, documented mathematics."""
from html import escape

def _svg(body, label, uid, viewbox="0 0 880 440"):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="{viewbox}" role="img" aria-label="{escape(label,quote=True)}"><title>{escape(label)}</title><defs><marker id="{uid}-a" markerWidth="5" markerHeight="5" refX="8" refY="4" viewBox="0 0 8 8" orient="auto" markerUnits="strokeWidth"><path d="M0 0 L8 4 L0 8 Z" fill="var(--accent)"/></marker><marker id="{uid}-b" markerWidth="5" markerHeight="5" refX="8" refY="4" viewBox="0 0 8 8" orient="auto" markerUnits="strokeWidth"><path d="M0 0 L8 4 L0 8 Z" fill="var(--secondary)"/></marker></defs>{body}</svg>'''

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
        for old,new in _EN.items():result=result.replace(old,new)
        if re.search(r'[\u3400-\u9fff]',result):raise ValueError(f'Untranslated SVG label: {name}')
    return result

def triangle_question(uid):
    # Same exact triangle geometry; withhold the apex value on question page.
    return triangle_angles(uid).replace('等腰三角形，两个底角各为50度，顶角80度。','等腰三角形，两个底角各为50度，求顶角。').replace('>80°</text>','>?</text>')
FIGURES['triangle-question']=triangle_question
_EN['等腰三角形，两个底角各为50度，求顶角。']='Isosceles triangle: base angles 50° each; find the apex angle.'
