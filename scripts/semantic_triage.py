"""Conservative syntax-based semantic candidates, not truth or editorial certification."""
import re
def classify_semantics(text):
    if not isinstance(text,str) or not text.strip():return {'candidate':'unclassified','review_required':True,'reason':'empty/non-text'}
    t=text.strip()
    rules=[
        ('counterexample',r'反例|不必推出|错误示例|counterexample'),
        ('definition',r'定义|记作|称为|定义式|defined as|denotes'),
        ('theorem',r'定理|若.+(?:则|⇒|⟹)|当且仅当|⇔|⟺|⇒|⟹|theorem'),
        ('equation',r'方程|解为|解集|求解|equation|solutions?'),
        ('derivative',r'导数|[′″]|d[xyz]/d[xyz]'),
        ('integral',r'积分|∫'),
        ('inequality',r'[≤≥<>]'),
        ('identity',r'恒等式|恒成立|identity'),
    ]
    for kind,pattern in rules:
        if re.search(pattern,t,re.I):return {'candidate':kind,'review_required':True,'reason':'explicit lexical/notation cue'}
    return {'candidate':'equation-definition-or-identity' if '=' in t else 'unclassified','review_required':True,'reason':'ambiguous without teaching context'}
