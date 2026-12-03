# -*- coding: utf-8 -*-
from pathlib import Path
import re

p = Path(__file__).resolve().parents[1] / "web" / "js" / "catalog.js"
text = p.read_text(encoding="utf-8")

updates = {
    "algebra-essentials": "articles/algebra-essentials.html",
    "trigonometry": "articles/trigonometry.html",
    "functions-graphs": "articles/functions-graphs.html",
    "limits-continuity": "articles/limits-continuity.html",
    "derivatives": "articles/derivatives.html",
    "integrals": "articles/integrals.html",
    "multivariable-calculus": "articles/multivariable-calculus.html",
    "ordinary-differential-equations": "articles/ordinary-differential-equations.html",
    "linear-algebra": "articles/linear-algebra.html",
    "complex-numbers": "articles/complex-numbers.html",
    "numerical-methods": "articles/numerical-methods.html",
}

for tid, path in updates.items():
    pat = rf'(id: "{tid}",\n    title: .*?\n    domain: "Mathematics",\n    )status: "stub",'
    repl = rf'\1status: "outline",\n    path: "{path}",'
    text2, n = re.subn(pat, repl, text, count=1, flags=re.S)
    if n != 1:
        # already outline?
        pat2 = rf'(id: "{tid}",\n    title: .*?\n    domain: "Mathematics",\n    )status: "outline",\n    path: "[^"]+",'
        text2, n2 = re.subn(pat2, repl, text, count=1, flags=re.S)
        if n2 != 1:
            raise SystemExit(f"fail {tid} n={n} n2={n2}")
        text = text2
        print("refresh", tid)
    else:
        text = text2
        print("ok", tid)

if "eigenvalues-eigenvectors" not in text:
    insert = """
  {
    id: "eigenvalues-eigenvectors",
    title: "Eigenvalues and eigenvectors",
    domain: "Mathematics",
    status: "outline",
    path: "articles/eigenvalues-eigenvectors.html",
    blurb: "Directions a matrix stretches; modes, stability, principal axes.",
    tags: ["eigen", "matrices", "modes"],
    requires: ["linear-algebra"],
    sources: [
      { title: "Wikipedia — Eigenvalues and eigenvectors", url: "https://en.wikipedia.org/wiki/Eigenvalues_and_eigenvectors", note: "Definitions + applications" },
      { title: "MIT OCW — 18.06", url: "https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/", note: "Eigenvalue lectures" },
      { title: "NumPy linalg.eig", url: "https://numpy.org/doc/stable/reference/generated/numpy.linalg.eig.html", note: "Numeric API" },
      { title: "SciPy linalg", url: "https://docs.scipy.org/doc/scipy/reference/linalg.html", note: "Generalized eigenproblems" },
    ],
  },
"""
    end_marker = 'id: "complex-numbers",'
    end = text.find(end_marker)
    obj_start = text.rfind("  {", 0, end)
    text = text[:obj_start] + insert + "\n" + text[obj_start:]
    print("inserted eigenvalues")

text = text.replace(
    'title: "Linear algebra\",\n    domain: "Mathematics",',
    'title: "Matrix algebra\",\n    domain: "Mathematics",',
    1,
)
# fix if quotes were wrong
text = text.replace(
    'title: "Linear algebra",\n    domain: "Mathematics",',
    'title: "Matrix algebra",\n    domain: "Mathematics",',
    1,
)
text = text.replace(
    'blurb: "Vectors, matrices, linear systems — networks and discretizations.",',
    'blurb: "Vectors, matrices, systems, determinants — networks and discretizations.",',
    1,
)
text = text.replace('title: "Derivatives",', 'title: "Derivatives (differentiation)",', 1)
text = text.replace('title: "Integrals",', 'title: "Integrals (integration)",', 1)
text = text.replace(
    'blurb: "First-order and linear ODEs for dynamics and RC/lumped models.",',
    'blurb: "Step-by-step ODE methods and how balances become differential equations.",',
    1,
)

# numpy-arrays and testing already require linear-algebra; add eigenvalues dependency for numerical-methods optionally
text = text.replace(
    'id: "numerical-methods",\n    title: "Numerical methods",\n    domain: "Mathematics",\n    status: "outline",\n    path: "articles/numerical-methods.html",\n    blurb: "Root finding, quadrature, ODE stepping — what code actually computes.",\n    tags: ["numerics"],\n    requires: ["derivatives", "integrals", "linear-algebra"],',
    'id: "numerical-methods",\n    title: "Numerical methods",\n    domain: "Mathematics",\n    status: "outline",\n    path: "articles/numerical-methods.html",\n    blurb: "Root finding, quadrature, ODE stepping — what code actually computes.",\n    tags: ["numerics"],\n    requires: ["derivatives", "integrals", "linear-algebra", "eigenvalues-eigenvectors"],',
    1,
)

p.write_text(text, encoding="utf-8")
print("catalog updated")
