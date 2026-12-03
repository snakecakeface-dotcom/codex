# -*- coding: utf-8 -*-
"""Generate Mathematics outline HTML articles under web/articles/."""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "web" / "articles"

SHELL = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{title} — Codex</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans:wght@400;500;600&family=Source+Serif+4:opsz,wght@8..60,400;8..60,600;8..60,700&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css" />
  <link rel="stylesheet" href="../css/site.css" />
  <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>
  <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js"
    onload="renderMathInElement(document.body,{{delimiters:[{{left:'$$',right:'$$',display:true}},{{left:'$',right:'$',display:false}}]}})"></script>
</head>
<body>
  <header class="site-header">
    <a class="brand" href="../index.html">
      <span class="brand-mark">Codex</span>
      <span class="brand-tag">Engineering wiki</span>
    </a>
    <div class="search-wrap">
      <input type="search" data-search placeholder="Search articles…" aria-label="Search articles" autocomplete="off" />
      <ul class="search-results" data-search-results></ul>
    </div>
    <nav class="header-links">
      <a href="../graph.html">Graph</a>
      <a href="../about.html">About</a>
      <a class="hide-sm" href="../harness.html">Harness</a>
    </nav>
  </header>

  <div class="layout">
    <aside class="sidebar">
      <h2>Domains</h2>
      <ul class="nav-domains" data-domain-nav></ul>
      <h2>Path</h2>
      <ul class="nav-articles" data-article-nav></ul>
    </aside>

    <main class="main">
      <article class="article">
        <p class="breadcrumb"><a href="../index.html">Codex</a> · <a href="../domain.html?name=Mathematics">Mathematics</a> · {crumb}</p>
        <h1 class="article-title">{title}</h1>
        <p class="article-lead">{lead}</p>
        <div class="meta-row">
          <span class="chip">Mathematics</span>
          <span class="chip neutral">outline</span>
          {chips}
        </div>
{toc}
{body}
      </article>
    </main>
  </div>

  <footer class="site-footer">
    Codex · Mathematics · <a href="../graph.html?domain=Mathematics">Math graph</a>
  </footer>

  <script src="../js/catalog.js"></script>
  <script src="../js/app.js"></script>
  <script src="../js/notebooks-catalog.js"></script>
  <script src="../js/notebook-viewer.js"></script>
</body>
</html>
"""

from math_article_bodies import TOOLS_COMMON, chips, toc  # noqa: E402

ARTICLES: dict[str, dict] = {}

ARTICLES["limits-continuity"] = {
    "title": "Limits and continuity",
    "crumb": "Calculus",
    "lead": "Limits describe the value a function approaches; continuity says you can draw the graph without lifting the pen. Together they justify differentiation and integration.",
    "chips": chips("calculus", "foundations"),
    "toc": toc([
        ("idea", "Idea of a limit"),
        ("rules", "Limit rules"),
        ("continuity", "Continuity"),
        ("worked", "Worked example"),
        ("tools", "Coding tools"),
        ("see-also", "See also"),
        ("references", "References"),
    ]),
    "body": f"""
        <h2 id="idea">Idea of a limit</h2>
        <p>We write $\\lim_{{x \\to a}} f(x) = L$ when $f(x)$ can be made arbitrarily close to $L$ by taking $x$ sufficiently close to $a$ (from both sides, unless a one-sided limit is specified).</p>
        <div class="equation-block">
          <div class="eq-label">Definition (informal)</div>
          $$
          \\lim_{{x \\to a}} f(x) = L
          $$
        </div>
        <p>Engineering use: instantaneous rates (derivatives), improper integrals, and asymptotic approximations all rest on limits.</p>

        <h2 id="rules">Limit rules</h2>
        <p>If the individual limits exist, sums, products, and quotients (denominator $\\neq 0$) pass inside the limit. Standard “plug-in” works for polynomials and rational functions away from poles. Indeterminate forms $0/0$ need algebra, conjugates, or L’Hôpital after derivatives exist.</p>

        <h2 id="continuity">Continuity</h2>
        <p>$f$ is continuous at $a$ when $\\lim_{{x\\to a}} f(x) = f(a)$. Continuous models are the default for continuum mechanics; jumps need careful formulation (shocks, switches).</p>

        <h2 id="worked">Worked example</h2>
        <div class="worked">
          <div class="worked-header">Rational limit</div>
          <div class="worked-body">
            <div class="step"><div class="step-num">1</div><div class="step-body">
              <p>Evaluate $\\lim_{{x\\to 2}} \\dfrac{{x^2-4}}{{x-2}}$.</p>
            </div></div>
            <div class="step"><div class="step-num">2</div><div class="step-body">
              <p>Direct substitution gives $0/0$. Factor: $x^2-4=(x-2)(x+2)$.</p>
            </div></div>
            <div class="step"><div class="step-num">3</div><div class="step-body">
              <p>Cancel $x-2$ for $x\\neq 2$: limit equals $\\lim_{{x\\to 2}}(x+2)=4$.</p>
            </div></div>
          </div>
        </div>

        {TOOLS_COMMON}
        <pre class="code-sample">import sympy as sp
x = sp.symbols('x')
print(sp.limit((x**2 - 4)/(x - 2), x, 2))  # 4</pre>

        <h2 id="see-also">See also</h2>
        <ul class="see-also">
          <li><a href="derivatives.html">Derivatives</a></li>
          <li><a href="functions-graphs.html">Functions and graphs</a></li>
          <li><a href="integrals.html">Integrals</a></li>
        </ul>
        <h2 id="references">References</h2>
        <ol class="references">
          <li><cite><a href="https://openstax.org/details/books/calculus-volume-1" target="_blank" rel="noopener">OpenStax Calculus Vol. 1</a></cite> — limits &amp; continuity chapters.</li>
          <li><cite><a href="https://ocw.mit.edu/courses/18-01sc-single-variable-calculus-fall-2010/" target="_blank" rel="noopener">MIT OCW 18.01SC</a></cite></li>
          <li><cite><a href="https://docs.sympy.org/latest/modules/series.html" target="_blank" rel="noopener">SymPy limits</a></cite></li>
        </ol>
""",
}

ARTICLES["derivatives"] = {
    "title": "Derivatives (differentiation)",
    "crumb": "Calculus",
    "lead": "The derivative is the instantaneous rate of change — slope of the tangent, velocity from position, sensitivity of an output to an input. Differentiation rules turn models into linearizations and ODEs.",
    "chips": chips("calculus", "differentiation"),
    "toc": toc([
        ("definition", "Definition"),
        ("rules", "Rules checklist"),
        ("worked", "Step-by-step examples"),
        ("engineering", "In engineering derivations"),
        ("tools", "Coding tools"),
        ("see-also", "See also"),
        ("references", "References"),
    ]),
    "body": f"""
        <h2 id="definition">Definition</h2>
        <div class="equation-block">
          <div class="eq-label">Derivative as a limit</div>
          $$
          f'(x) = \\lim_{{\\Delta x \\to 0}} \\frac{{f(x+\\Delta x)-f(x)}}{{\\Delta x}}
          $$
        </div>
        <p>Notation: $f'(x)$, $\\dfrac{{df}}{{dx}}$, $\\dot{{x}}$ (time derivative). Higher derivatives $f''$, $f^{{(n)}}$ appear in curvature, acceleration, and beam equations.</p>

        <h2 id="rules">Rules checklist</h2>
        <ul>
          <li><strong>Linearity:</strong> $(af+bg)' = af'+bg'$</li>
          <li><strong>Product:</strong> $(uv)' = u'v + uv'$</li>
          <li><strong>Quotient:</strong> $(u/v)' = (u'v - uv')/v^2$</li>
          <li><strong>Chain:</strong> $(f(g(x)))' = f'(g(x))\\,g'(x)$</li>
          <li><strong>Power:</strong> $(x^n)' = n x^{{n-1}}$</li>
          <li><strong>Exp/log:</strong> $(e^{{u}})' = e^{{u}} u'$, $(\\ln u)' = u'/u$</li>
          <li><strong>Trig:</strong> $(\\sin u)' = \\cos u\\, u'$, $(\\cos u)' = -\\sin u\\, u'$</li>
        </ul>

        <h2 id="worked">Step-by-step examples</h2>
        <div class="worked">
          <div class="worked-header">Chain + product</div>
          <div class="worked-body">
            <div class="step"><div class="step-num">1</div><div class="step-body">
              <p>Differentiate $y = x^2 \\sin(3x)$.</p>
            </div></div>
            <div class="step"><div class="step-num">2</div><div class="step-body">
              <p>Product rule with $u=x^2$, $v=\\sin(3x)$.</p>
            </div></div>
            <div class="step"><div class="step-num">3</div><div class="step-body">
              <p>$u'=2x$. For $v$, chain rule: $\\cos(3x)\\cdot 3 = 3\\cos(3x)$.</p>
            </div></div>
            <div class="step"><div class="step-num">4</div><div class="step-body">
              <p>$y' = 2x\\sin(3x) + 3x^2\\cos(3x)$.</p>
            </div></div>
          </div>
        </div>
        <div class="worked">
          <div class="worked-header">Implicit differentiation</div>
          <div class="worked-body">
            <div class="step"><div class="step-num">1</div><div class="step-body">
              <p>Given $x^2 + y^2 = R^2$, find $dy/dx$.</p>
            </div></div>
            <div class="step"><div class="step-num">2</div><div class="step-body">
              <p>Differentiate both sides w.r.t. $x$: $2x + 2y\\,y' = 0$.</p>
            </div></div>
            <div class="step"><div class="step-num">3</div><div class="step-body">
              <p>$y' = -x/y$ (for $y\\neq 0$) — slope of a circle.</p>
            </div></div>
          </div>
        </div>

        <h2 id="engineering">In engineering derivations</h2>
        <ul>
          <li><strong>Kinematics:</strong> $v = dx/dt$, $a = dv/dt$.</li>
          <li><strong>Fourier conduction:</strong> flux uses $\\partial T/\\partial x$ — see <a href="fourier-conduction.html">Fourier’s law</a>.</li>
          <li><strong>Linearization:</strong> $f(x)\\approx f(x_0)+f'(x_0)(x-x_0)$ for small-signal models.</li>
          <li><strong>Optimization:</strong> set $f'=0$ for stationary points (with second-derivative or physical checks).</li>
        </ul>

        {TOOLS_COMMON}
        <pre class="code-sample">import sympy as sp
x = sp.symbols('x')
y = x**2 * sp.sin(3*x)
print(sp.diff(y, x))
# NumPy: finite differences for tabulated data
import numpy as np
x = np.linspace(0, 1, 50); y = np.sin(3*x)
dy = np.gradient(y, x)</pre>

        <h2 id="see-also">See also</h2>
        <ul class="see-also">
          <li><a href="limits-continuity.html">Limits and continuity</a></li>
          <li><a href="integrals.html">Integrals</a></li>
          <li><a href="ordinary-differential-equations.html">Ordinary differential equations</a></li>
          <li><a href="trigonometry.html">Trigonometry</a></li>
        </ul>
        <h2 id="references">References</h2>
        <ol class="references">
          <li><cite><a href="https://openstax.org/details/books/calculus-volume-1" target="_blank" rel="noopener">OpenStax Calculus Vol. 1</a></cite></li>
          <li><cite><a href="https://ocw.mit.edu/courses/18-01sc-single-variable-calculus-fall-2010/" target="_blank" rel="noopener">MIT OCW 18.01SC</a></cite></li>
          <li><cite><a href="https://docs.sympy.org/latest/tutorials/intro-tutorial/calculus.html" target="_blank" rel="noopener">SymPy calculus tutorial</a></cite></li>
          <li><cite><a href="https://en.wikipedia.org/wiki/Derivative" target="_blank" rel="noopener">Wikipedia — Derivative</a></cite></li>
        </ol>
""",
}

ARTICLES["integrals"] = {
    "title": "Integrals (integration)",
    "crumb": "Calculus",
    "lead": "Integration accumulates — area, mass, charge, energy, and the “undo” of differentiation. The fundamental theorem links definite integrals to antiderivatives.",
    "chips": chips("calculus", "integration"),
    "toc": toc([
        ("antiderivative", "Antiderivatives"),
        ("ftc", "Fundamental theorem"),
        ("techniques", "Technique playbook"),
        ("worked", "Step-by-step examples"),
        ("engineering", "In engineering derivations"),
        ("tools", "Coding tools"),
        ("see-also", "See also"),
        ("references", "References"),
    ]),
    "body": f"""
        <h2 id="antiderivative">Antiderivatives</h2>
        <p>An antiderivative of $f$ is any $F$ with $F'=f$. Indefinite integral: $\\int f(x)\\,dx = F(x)+C$.</p>

        <h2 id="ftc">Fundamental theorem of calculus</h2>
        <div class="equation-block">
          <div class="eq-label">FTC</div>
          $$
          \\int_a^b f(x)\\,dx = F(b)-F(a),\\quad F'=f
          $$
        </div>
        <p>Also $\\dfrac{{d}}{{dx}}\\int_a^x f(t)\\,dt = f(x)$ under mild conditions.</p>

        <h2 id="techniques">Technique playbook</h2>
        <ol>
          <li><strong>Recognize</strong> a standard form (power, exp, sin/cos).</li>
          <li><strong>Substitution</strong> $u=g(x)$, $du=g'(x)dx$.</li>
          <li><strong>Parts:</strong> $\\int u\\,dv = uv - \\int v\\,du$.</li>
          <li><strong>Partial fractions</strong> for rational functions.</li>
          <li><strong>Trig / hyperbolic substitutions</strong> for $\\sqrt{{a^2\\pm x^2}}$ patterns.</li>
          <li><strong>Numeric quadrature</strong> when no elementary antiderivative exists (SciPy).</li>
        </ol>

        <h2 id="worked">Step-by-step examples</h2>
        <div class="worked">
          <div class="worked-header">Substitution</div>
          <div class="worked-body">
            <div class="step"><div class="step-num">1</div><div class="step-body">
              <p>Compute $\\int 2x\\,e^{{x^2}}\\,dx$.</p>
            </div></div>
            <div class="step"><div class="step-num">2</div><div class="step-body">
              <p>Set $u=x^2$, $du=2x\\,dx$.</p>
            </div></div>
            <div class="step"><div class="step-num">3</div><div class="step-body">
              <p>Integral becomes $\\int e^{{u}}\\,du = e^{{u}}+C = e^{{x^2}}+C$.</p>
            </div></div>
          </div>
        </div>
        <div class="worked">
          <div class="worked-header">Integration by parts</div>
          <div class="worked-body">
            <div class="step"><div class="step-num">1</div><div class="step-body">
              <p>$\\int x\\cos x\\,dx$. Choose $u=x$ (poly), $dv=\\cos x\\,dx$.</p>
            </div></div>
            <div class="step"><div class="step-num">2</div><div class="step-body">
              <p>$du=dx$, $v=\\sin x$.</p>
            </div></div>
            <div class="step"><div class="step-num">3</div><div class="step-body">
              <p>$x\\sin x - \\int \\sin x\\,dx = x\\sin x + \\cos x + C$.</p>
            </div></div>
          </div>
        </div>

        <h2 id="engineering">In engineering derivations</h2>
        <ul>
          <li><strong>Work / energy:</strong> $W=\\int F\\,dx$; first-law balances often integrate rates over time.</li>
          <li><strong>Centroid / moment of inertia:</strong> $\\int x\\,dA$, $\\int x^2\\,dA$.</li>
          <li><strong>Mean values:</strong> $\\frac{{1}}{{b-a}}\\int_a^b f$ — RMS uses $\\sqrt{{\\frac{{1}}{{T}}\\int f^2}}$.</li>
          <li><strong>ODE solving:</strong> separating variables ends in integrals — see <a href="ordinary-differential-equations.html">ODEs</a>.</li>
        </ul>

        {TOOLS_COMMON}
        <pre class="code-sample">import sympy as sp
x = sp.symbols('x')
print(sp.integrate(x * sp.cos(x), x))
import numpy as np
from scipy.integrate import quad
print(quad(lambda t: np.exp(-t**2), 0, 1))</pre>

        <h2 id="see-also">See also</h2>
        <ul class="see-also">
          <li><a href="derivatives.html">Derivatives</a></li>
          <li><a href="ordinary-differential-equations.html">ODEs</a></li>
          <li><a href="multivariable-calculus.html">Multivariable calculus</a></li>
          <li><a href="numerical-methods.html">Numerical methods</a></li>
        </ul>
        <h2 id="references">References</h2>
        <ol class="references">
          <li><cite><a href="https://openstax.org/details/books/calculus-volume-1" target="_blank" rel="noopener">OpenStax Calculus Vol. 1</a></cite></li>
          <li><cite><a href="https://docs.scipy.org/doc/scipy/reference/integrate.html" target="_blank" rel="noopener">SciPy integrate</a></cite></li>
          <li><cite><a href="https://docs.sympy.org/latest/modules/integrals/integrals.html" target="_blank" rel="noopener">SymPy integrals</a></cite></li>
        </ol>
""",
}


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    from math_article_bodies import EXTRA

    all_articles = {**ARTICLES, **EXTRA}
    for slug, meta in all_articles.items():
        html = SHELL.format(
            title=meta["title"],
            crumb=meta["crumb"],
            lead=meta["lead"],
            chips=meta["chips"],
            toc=meta["toc"],
            body=meta["body"],
        )
        path = OUT / f"{slug}.html"
        path.write_text(html, encoding="utf-8")
        print("wrote", path.relative_to(ROOT))


if __name__ == "__main__":
    main()
