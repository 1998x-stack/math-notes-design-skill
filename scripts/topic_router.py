#!/usr/bin/env python3
"""Conservative topic-to-visual routing for math-notes JSONL taxonomy; never invent parameters."""
import argparse,json,re
from pathlib import Path

# Ordered specific title/alias matches; domain fallback is a recommendation, not a coverage claim.
RULES=[
 ('clock|钟面|时钟|认识时间|time reading','figure_spec','clock'),
 ('人民币|元角分|currency|money','figure_spec','rmb'),
 ('植树|planting','figure_spec','planting'),
 ('长度测量|尺子|ruler|measuring length','figure_spec','ruler'),
 ('分数圆|fraction circle|认识分数','figure_spec','fraction-circle'),
 ('方格面积|rectangle area|长方形的面积','figure_spec','area-grid'),
 ('数轴|number line','figure_spec','number-line'),
 ('圆周角|inscribed angle','figure_spec','inscribed-angle'),
 ('相似三角形|similar triangles','figure_spec','similar-triangles'),
 ('全等三角形|congruent triangles','figure_spec','congruent-triangles'),
 ('角平分线|垂直|平行线|中线|altitude|bisector|perpendicular|parallel lines','figure_scene','geometry-construction'),
 ('反比例|reciprocal','figure_spec','reciprocal-function'),
 ('二次函数|quadratic function','figure_spec','quadratic-function'),
 ('一次函数|linear function','figure_spec','linear-function'),
 ('对数函数|logarithmic function','figure_spec','logarithmic-function'),
 ('指数函数|exponential function','figure_spec','exponential-function'),
 ('正切|tangent function','figure_spec','tangent-function'),
 ('正弦|余弦|sine|cosine','figure_spec','trigonometric-function'),
 ('椭圆|ellipse','figure_spec','ellipse'),
 ('双曲线|hyperbola','figure_spec','hyperbola'),
 ('单位圆|unit circle','figure_spec','unit-circle'),
 ('分段函数|piecewise','figure_spec','piecewise-linear'),
 ('正态分布|normal distribution','figure_spec','normal-interval'),
 ('二项分布|binomial distribution','figure_spec','binomial-distribution'),
 ('概率树|tree diagram','figure_spec','probability-tree'),
 ('累计频数|累积频数|cumulative frequency','figure_scene','cumulative-frequency'),
 ('直方图|histogram','figure_scene','histogram'),
 ('箱线图|box plot|boxplot','figure_scene','boxplot'),
 ('散点图|scatter','figure_scene','scatter'),
 ('切线|tangent line','figure_scene','function-tangent'),
 ('定积分|definite integral','figure_spec','signed-integral'),
 ('微分方程|differential equation','figure_spec','differential-equation'),
 ('迭代|iteration','figure_spec','numerical-iteration'),
 ('截面|cross.section','figure_scene','horizontal-section'),
 ('圆柱|cylinder','figure_scene','cylinder'),
 ('棱柱|prism','figure_scene','triangular-prism'),
 ('圆锥|cone','figure_scene','cone'),
 ('棱锥|pyramid','figure_scene','pyramid'),
 ('长方体|正方体|cuboid|cube','figure_scene','cuboid'),
]
FALLBACK={'plane_geometry':('figure_scene','geometry-construction'),
          'analytic_geometry':('figure_scene','coordinate-geometry'),
          'functions':('figure_scene','function'),
          'calculus':('figure_scene','function'),
          'solid_geometry':('figure_scene','solid-schematic'),
          'statistics':('figure_scene','statistical-diagram')}

def recommend(topic):
    if not isinstance(topic,dict) or not isinstance(topic.get('id'),str):raise ValueError('topic id required')
    fields=[topic.get('title',''),topic.get('title_en','')]+(topic.get('aliases') or [])
    text=' '.join(str(x) for x in fields)
    hits=[(field,kind) for pattern,field,kind in RULES if re.search(pattern,text,re.I)]
    if hits:field,kind=hits[0];status='REVIEW_CANDIDATE'
    elif topic.get('domain') in FALLBACK:field,kind=FALLBACK[topic['domain']];status='DOMAIN_HINT'
    else:field,kind='mathml',None;status='TEXT_OR_MATHML'
    return {'id':topic['id'],'status':status,'input':field,'model':kind,
            'alternatives':list(dict.fromkeys(k for _,k in hits[1:] if k!=kind)),
            'requires_author_parameters':field!='mathml','requires_math_review':True}

def records(root):
    root=Path(root)
    paths=[root] if root.is_file() else sorted(root.rglob('*.jsonl'))
    if not paths:raise ValueError('no JSONL topic files')
    seen=set()
    for path in paths:
        for i,line in enumerate(path.read_text(encoding='utf-8').splitlines(),1):
            if not line.strip():continue
            t=json.loads(line)
            if t.get('id') in seen:raise ValueError(f'duplicate topic {t.get("id")} at {path}:{i}')
            seen.add(t.get('id'));yield recommend(t)

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('topics',type=Path);p.add_argument('--out',type=Path);a=p.parse_args()
    rows=list(records(a.topics))
    result='\n'.join(json.dumps(row,ensure_ascii=False) for row in rows)+'\n'
    if a.out:a.out.parent.mkdir(parents=True,exist_ok=True);a.out.write_text(result,encoding='utf-8')
    else:print(result,end='')

if __name__=='__main__':main()
