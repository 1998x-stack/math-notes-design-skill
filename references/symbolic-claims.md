# Symbolic claim verification / 符号数学验证

Install `python -m pip install -r requirements-symbolic.txt` to enable optional CAS claims. Legacy decks do not import SymPy unless a claim is requested. `symbolic_claim` is a card-level alternative to hand-authored `formula`: its exact AST is used both for CAS verification and generated MathML, so the checked equation cannot silently differ from the rendered equation. Build refuses INVALID, DISPROVED or UNKNOWN. It is not allowed on independent practice cards because the verified formula includes the answer.

Example:
```json
{"kind":"identity","variables":["x"],"domain":{"kind":"real","exclude":[0]},"lhs":["div","x","x"],"rhs":1}
```
The exclusion is displayed in the generated formula. Without it, the claim fails even though the simplified quotient is 1. The domain is the declared domain of the assertion, not a claim of maximal domain.

Kinds: identity; derivative (d(lhs)/dx=rhs); antiderivative (d(rhs)/dx=lhs, not a general constant-of-integration claim); definite-integral (integral of lhs on closed declared interval equals constant rhs, continuous integrands only); equation-solutions (complete finite solution set for lhs=rhs, within declared domain). Real numbers only; 1–3 variables for identities, one for calculus/equations. Multivariable proofs are restricted to polynomials on all real tuples. Single-variable domains are all reals with explicit rational exclusions or finite rational intervals with open/closed endpoints and exclusions. Differentiation requires open domains; abs zeros and radical endpoints are conservatively excluded.

AST: bounded integers, declared lowercase variable names except e, constants pi/e, and prefix arrays [op,...args]. add/mul have 2–8 operands; sub/div/pow have 2; neg/sqrt/abs/sin/cos/tan/exp/log/asin/acos/atan have 1; pow uses integer exponent -8..8. log means natural log and angles are radians. No arbitrary expression strings, user-defined functions, eval, sympify or parse_expr. Max 96 nodes, depth 12, input 16 KB, subprocess wall timeout 12s and best-effort resource limits. Unknown is never a pass. Exact counterexamples can disprove; sampled agreement never proves.

CLI: `python scripts/symbolic_checks.py claim.json`. A successful CAS result is evidence for this bounded assertion only, not a formal proof certificate or a guarantee of all prose/diagrams. In particular, manually review translations, assumptions, context, endpoint conventions, complex numbers, piecewise identities, proof steps and any formula not generated from a symbolic claim.

Design references: [SymPy gotchas](https://docs.sympy.org/latest/explanation/gotchas.html) and [solveset/domain_check](https://docs.sympy.org/latest/modules/solvers/solveset.html). Original AST domain guards are evaluated before simplification can remove singularities.

For differentiable expressions, original AST smoothness guards prove the function is smooth on the declared open domain. The symbolic derivative may introduce sign/Piecewise; equivalence may be established by an exact zero-set containment check on that domain. No sampling is accepted as proof.


## P0: assumptions and relations
`identity`, `inequality`, and `counterexample` optionally accept `assumptions` (1–12 records): `{"kind":"ne","lhs":"b","rhs":0}`, `{"kind":"ge","lhs":"a","rhs":0}`, or `{"kind":"integer","variable":"n"}`. Inequality requires relation lt/le/gt/ge/ne; counterexample requires eq/ne/lt/le/gt/ge and a complete exact rational `witness` map. Counterexample PROVED means the witness refutes the stated relation; rendered MathML displays its negation with witness. All assumptions appear in rendered MathML. New path requires a certified feasible rational point, tracks original denominator/radical/log/trig guards, proves only via exact symbolic relations or restricted set containment, and uses witnesses only to refute. Unsupported or potentially inconsistent assumptions yield UNKNOWN, never vacuous proof. Integer assumption does not enable arbitrary symbolic exponents; multi-variable domains remain all-real tuples restricted by hypotheses. General quantified theorem proving, arbitrary coupled inequality solving, complex and parameterized calculus are not supported. `semantic_triage.py` gives review-only syntax hints, never assigns truth or infers an identity from an equals sign.
