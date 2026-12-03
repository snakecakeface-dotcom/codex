# -*- coding: utf-8 -*-
"""Extra Mathematics article bodies for build_math_articles.py."""

TOOLS_COMMON = """
        <div class="tools-box" id="tools">
          <h3>Open-source tools to code this</h3>
          <ul>
            <li><a href="https://docs.sympy.org/" target="_blank" rel="noopener">SymPy</a> — symbolic derivatives, integrals, ODE solve, matrices</li>
            <li><a href="https://numpy.org/doc/stable/" target="_blank" rel="noopener">NumPy</a> — arrays, <code>linalg</code> for numeric linear algebra</li>
            <li><a href="https://docs.scipy.org/doc/scipy/reference/" target="_blank" rel="noopener">SciPy</a> — <code>integrate</code>, <code>linalg</code>, <code>optimize</code></li>
            <li><a href="https://jupyter.org/" target="_blank" rel="noopener">Jupyter</a> — literate notebooks for worked examples</li>
            <li><a href="https://www.gnu.org/software/octave/" target="_blank" rel="noopener">GNU Octave</a> — MATLAB-compatible numeric environment</li>
            <li><a href="https://maxima.sourceforge.io/" target="_blank" rel="noopener">Maxima</a> — open computer algebra system</li>
            <li><a href="https://www.geogebra.org/" target="_blank" rel="noopener">GeoGebra</a> / <a href="https://www.desmos.com/calculator" target="_blank" rel="noopener">Desmos</a> — interactive graphs</li>
          </ul>
        </div>
"""


def toc(items):
    lis = "\n".join(f'            <li><a href="#{i}">{t}</a></li>' for i, t in items)
    return f"""
        <nav class="toc" aria-label="Contents">
          <strong>Contents</strong>
          <ol>
{lis}
          </ol>
        </nav>
"""


def chips(*tags: str) -> str:
    return "\n          ".join(f'<span class="chip neutral">{t}</span>' for t in tags)


EXTRA: dict[str, dict] = {}

EXTRA["algebra-essentials"] = {
    "title": "Algebra essentials",
    "crumb": "Foundations",
    "lead": "Fluent algebra — rearranging formulas, exponents, logarithms, and polynomials — is the mechanical skill underneath every derivation in this wiki.",
    "chips": chips("algebra"),
    "toc": toc([
        ("rearrange", "Rearranging formulas"),
        ("exp-log", "Exponents and logs"),
        ("worked", "Worked example"),
        ("tools", "Coding tools"),
        ("see-also", "See also"),
        ("references", "References"),
    ]),
    "body": f"""
        <h2 id="rearrange">Rearranging formulas</h2>
        <p>Treat equations as balanced scales: add/subtract/multiply/divide the same quantity on both sides; invert invertible functions. Isolate the unknown before substituting numbers.</p>
        <div class="equation-block">
          <div class="eq-label">Example pattern</div>
          $$
          \\Delta p = f\\frac{{L}}{{D}}\\frac{{\\rho V^2}}{{2}}
          \\;\\Rightarrow\\;
          V = \\sqrt{{\\frac{{2\\Delta p\\, D}}{{f L \\rho}}}}
          $$
        </div>

        <h2 id="exp-log">Exponents and logs</h2>
        <ul>
          <li>$a^m a^n = a^{{m+n}}$, $(a^m)^n = a^{{mn}}$, $a^{{-n}} = 1/a^n$</li>
          <li>$\\log(xy)=\\log x+\\log y$, $\\log(x^p)=p\\log x$</li>
          <li>Change of base: $\\log_b x = \\ln x / \\ln b$</li>
        </ul>
        <p>Logs linearize power laws and turn multiplicative uncertainty into additive form.</p>

        <h2 id="worked">Worked example</h2>
        <div class="worked">
          <div class="worked-header">Solve for time in exponential decay</div>
          <div class="worked-body">
            <div class="step"><div class="step-num">1</div><div class="step-body">
              <p>$N = N_0 e^{{-\\lambda t}}$. Find $t$ when $N=N_0/2$.</p>
            </div></div>
            <div class="step"><div class="step-num">2</div><div class="step-body">
              <p>$1/2 = e^{{-\\lambda t}}$ → take $\\ln$: $\\ln(1/2) = -\\lambda t$.</p>
            </div></div>
            <div class="step"><div class="step-num">3</div><div class="step-body">
              <p>$t = \\ln 2 / \\lambda$ (half-life).</p>
            </div></div>
          </div>
        </div>

        {TOOLS_COMMON}
        <pre class="code-sample">import sympy as sp
N0, lam, t = sp.symbols('N0 lambda t', positive=True)
eq = sp.Eq(N0/2, N0 * sp.exp(-lam*t))
print(sp.solve(eq, t))</pre>

        <h2 id="see-also">See also</h2>
        <ul class="see-also">
          <li><a href="functions-graphs.html">Functions and graphs</a></li>
          <li><a href="trigonometry.html">Trigonometry</a></li>
          <li><a href="linear-algebra.html">Matrix algebra</a></li>
        </ul>
        <h2 id="references">References</h2>
        <ol class="references">
          <li><cite><a href="https://openstax.org/details/books/elementary-algebra-2e" target="_blank" rel="noopener">OpenStax Elementary Algebra</a></cite></li>
          <li><cite><a href="https://www.khanacademy.org/math/algebra" target="_blank" rel="noopener">Khan Academy Algebra</a></cite></li>
        </ol>
""",
}

EXTRA["functions-graphs"] = {
    "title": "Functions and graphs",
    "crumb": "Foundations",
    "lead": "Functions map inputs to outputs. Reading slopes, intercepts, and log-log plots is daily engineering practice.",
    "chips": chips("functions"),
    "toc": toc([
        ("notation", "Notation"),
        ("plots", "Reading plots"),
        ("tools", "Coding tools"),
        ("see-also", "See also"),
        ("references", "References"),
    ]),
    "body": f"""
        <h2 id="notation">Notation</h2>
        <p>$y=f(x)$ assigns one output per input in the domain. Composition $(f\\circ g)(x)=f(g(x))$ is the language of the chain rule.</p>

        <h2 id="plots">Reading plots</h2>
        <ul>
          <li>Slope on a linear plot ≈ derivative.</li>
          <li>Log–log slope ≈ power-law exponent.</li>
          <li>Semi-log (ln y vs x) linear → exponential $y\\propto e^{{kx}}$.</li>
        </ul>

        {TOOLS_COMMON}
        <pre class="code-sample">import numpy as np
import matplotlib.pyplot as plt
x = np.linspace(0.1, 10, 200)
plt.plot(x, x**(-0.5)); plt.xscale('log'); plt.yscale('log')</pre>

        <h2 id="see-also">See also</h2>
        <ul class="see-also">
          <li><a href="derivatives.html">Derivatives</a></li>
          <li><a href="limits-continuity.html">Limits and continuity</a></li>
          <li><a href="matplotlib-plotting.html">Matplotlib plotting</a> <span class="muted">(Coding stub)</span></li>
        </ul>
        <h2 id="references">References</h2>
        <ol class="references">
          <li><cite><a href="https://openstax.org/details/books/precalculus-2e" target="_blank" rel="noopener">OpenStax Precalculus</a></cite></li>
          <li><cite><a href="https://matplotlib.org/stable/users/explain/quick_start.html" target="_blank" rel="noopener">Matplotlib quick start</a></cite></li>
        </ol>
""",
}

EXTRA["trigonometry"] = {
    "title": "Trigonometry",
    "crumb": "Foundations",
    "lead": "Sine and cosine describe oscillations, rotations, and projections. Engineering uses them in phasors, harmonics, geometry of mechanisms, and Fourier series.",
    "chips": chips("trig", "waves"),
    "toc": toc([
        ("unit-circle", "Unit circle & radians"),
        ("identities", "Core identities"),
        ("worked", "Step-by-step"),
        ("engineering", "Where it shows up"),
        ("tools", "Coding tools"),
        ("see-also", "See also"),
        ("references", "References"),
    ]),
    "body": f"""
        <h2 id="unit-circle">Unit circle &amp; radians</h2>
        <p>Prefer <strong>radians</strong> in calculus: $\\frac{{d}}{{d\\theta}}\\sin\\theta = \\cos\\theta$ only in radians. Arc length $s=r\\theta$.</p>
        <div class="equation-block">
          <div class="eq-label">Definitions</div>
          $$
          \\sin\\theta = \\frac{{\\text{{opposite}}}}{{\\text{{hypotenuse}}}},\\quad
          \\cos\\theta = \\frac{{\\text{{adjacent}}}}{{\\text{{hypotenuse}}}},\\quad
          \\tan\\theta = \\frac{{\\sin\\theta}}{{\\cos\\theta}}
          $$
        </div>

        <h2 id="identities">Core identities</h2>
        <ul>
          <li>$\\sin^2\\theta + \\cos^2\\theta = 1$</li>
          <li>$\\sin(a\\pm b)=\\sin a\\cos b \\pm \\cos a\\sin b$</li>
          <li>$\\cos(a\\pm b)=\\cos a\\cos b \\mp \\sin a\\sin b$</li>
          <li>Euler: $e^{{i\\theta}} = \\cos\\theta + i\\sin\\theta$ — bridge to <a href="complex-numbers.html">complex numbers</a></li>
        </ul>

        <h2 id="worked">Step-by-step</h2>
        <div class="worked">
          <div class="worked-header">Solve a trig equation</div>
          <div class="worked-body">
            <div class="step"><div class="step-num">1</div><div class="step-body">
              <p>Solve $2\\cos\\theta - 1 = 0$ on $[0,2\\pi)$.</p>
            </div></div>
            <div class="step"><div class="step-num">2</div><div class="step-body">
              <p>$\\cos\\theta = 1/2$ → $\\theta = \\pi/3,\\; 5\\pi/3$.</p>
            </div></div>
          </div>
        </div>
        <div class="worked">
          <div class="worked-header">Projection / component</div>
          <div class="worked-body">
            <div class="step"><div class="step-num">1</div><div class="step-body">
              <p>Force magnitude $F$ at angle $\\theta$ from $x$-axis.</p>
            </div></div>
            <div class="step"><div class="step-num">2</div><div class="step-body">
              <p>$F_x = F\\cos\\theta$, $F_y = F\\sin\\theta$.</p>
            </div></div>
          </div>
        </div>

        <h2 id="engineering">Where it shows up</h2>
        <ul>
          <li>AC signals and <a href="ac-phasors.html">phasors</a></li>
          <li>Simple harmonic motion from <a href="ordinary-differential-equations.html">ODEs</a></li>
          <li><a href="fourier-series.html">Fourier series</a> basis functions</li>
        </ul>

        {TOOLS_COMMON}
        <pre class="code-sample">import numpy as np
theta = np.deg2rad(30)
print(np.sin(theta), np.cos(theta))
import sympy as sp
t = sp.symbols('t')
print(sp.simplify(sp.sin(t)**2 + sp.cos(t)**2))</pre>

        <h2 id="see-also">See also</h2>
        <ul class="see-also">
          <li><a href="complex-numbers.html">Complex numbers</a></li>
          <li><a href="derivatives.html">Derivatives</a></li>
          <li><a href="fourier-series.html">Fourier series</a></li>
        </ul>
        <h2 id="references">References</h2>
        <ol class="references">
          <li><cite><a href="https://openstax.org/details/books/algebra-and-trigonometry-2e" target="_blank" rel="noopener">OpenStax Algebra and Trigonometry</a></cite></li>
          <li><cite><a href="https://www.khanacademy.org/math/trigonometry" target="_blank" rel="noopener">Khan Academy Trigonometry</a></cite></li>
          <li><cite><a href="https://numpy.org/doc/stable/reference/routines.math.html" target="_blank" rel="noopener">NumPy math routines</a></cite></li>
        </ol>
""",
}

EXTRA["multivariable-calculus"] = {
    "title": "Multivariable calculus",
    "crumb": "Calculus",
    "lead": "Partial derivatives and gradients extend calculus to fields $T(x,y,z)$ and surfaces. Multiple integrals accumulate over areas and volumes.",
    "chips": chips("calculus", "fields"),
    "toc": toc([
        ("partial", "Partial derivatives"),
        ("gradient", "Gradient"),
        ("multi", "Multiple integrals"),
        ("worked", "Worked example"),
        ("engineering", "Engineering use"),
        ("tools", "Coding tools"),
        ("see-also", "See also"),
        ("references", "References"),
    ]),
    "body": f"""
        <h2 id="partial">Partial derivatives</h2>
        <div class="equation-block">
          <div class="eq-label">Hold other variables fixed</div>
          $$
          \\frac{{\\partial f}}{{\\partial x}} = \\lim_{{\\Delta x\\to 0}}
          \\frac{{f(x+\\Delta x,y)-f(x,y)}}{{\\Delta x}}
          $$
        </div>

        <h2 id="gradient">Gradient</h2>
        <div class="equation-block">
          $$
          \\nabla f = \\left(\\frac{{\\partial f}}{{\\partial x}},\\frac{{\\partial f}}{{\\partial y}},\\frac{{\\partial f}}{{\\partial z}}\\right)
          $$
        </div>
        <p>$\\nabla f$ points to steepest ascent; $-\\nabla T$ drives heat flux in isotropic Fourier conduction.</p>

        <h2 id="multi">Multiple integrals</h2>
        <p>$\\iint_D f\\,dA$ and $\\iiint_E f\\,dV$ accumulate density over regions — mass, charge, average temperature.</p>

        <h2 id="worked">Worked example</h2>
        <div class="worked">
          <div class="worked-header">Gradient of a potential</div>
          <div class="worked-body">
            <div class="step"><div class="step-num">1</div><div class="step-body">
              <p>$f(x,y)=x^2 y + e^{{y}}$. Find $\\nabla f$.</p>
            </div></div>
            <div class="step"><div class="step-num">2</div><div class="step-body">
              <p>$f_x = 2xy$, $f_y = x^2 + e^{{y}}$.</p>
            </div></div>
            <div class="step"><div class="step-num">3</div><div class="step-body">
              <p>$\\nabla f = (2xy,\\; x^2+e^{{y}})$.</p>
            </div></div>
          </div>
        </div>

        <h2 id="engineering">Engineering use</h2>
        <ul>
          <li>Temperature fields $T(x,y,z,t)$ and heat equation (PDE intro).</li>
          <li>Optimization with constraints (Lagrange later).</li>
          <li>Flux integrals in <a href="vector-calculus.html">vector calculus</a>.</li>
        </ul>

        {TOOLS_COMMON}
        <pre class="code-sample">import sympy as sp
x,y = sp.symbols('x y')
f = x**2 * y + sp.exp(y)
print(sp.diff(f, x), sp.diff(f, y))
print([sp.diff(f, v) for v in (x,y)])</pre>

        <h2 id="see-also">See also</h2>
        <ul class="see-also">
          <li><a href="derivatives.html">Derivatives</a></li>
          <li><a href="vector-calculus.html">Vector calculus</a></li>
          <li><a href="fourier-conduction.html">Fourier’s law</a></li>
        </ul>
        <h2 id="references">References</h2>
        <ol class="references">
          <li><cite><a href="https://openstax.org/details/books/calculus-volume-3" target="_blank" rel="noopener">OpenStax Calculus Vol. 3</a></cite></li>
          <li><cite><a href="https://ocw.mit.edu/courses/18-02sc-multivariable-calculus-fall-2010/" target="_blank" rel="noopener">MIT OCW 18.02</a></cite></li>
        </ol>
""",
}

EXTRA["ordinary-differential-equations"] = {
    "title": "Ordinary differential equations",
    "crumb": "Differential equations",
    "lead": "ODEs relate a function to its derivatives. Almost every lumped engineering model — cooling, circuits, reactors, vibration — is an ODE. This page is a step-by-step playbook plus how ODEs appear when you derive core concepts.",
    "chips": chips("ODE", "playbook"),
    "toc": toc([
        ("classify", "Step 0 — Classify"),
        ("separable", "Separable first-order"),
        ("linear1", "Linear first-order"),
        ("second", "Second-order constant coefficients"),
        ("derive", "Deriving ODEs from physics"),
        ("worked-eng", "Engineering walk-throughs"),
        ("tools", "Coding tools"),
        ("see-also", "See also"),
        ("references", "References"),
    ]),
    "body": f"""
        <h2 id="classify">Step 0 — Classify</h2>
        <ol>
          <li><strong>Order</strong> — highest derivative present.</li>
          <li><strong>Linear vs nonlinear</strong> — linear if unknown and derivatives appear to the first power, no products of them.</li>
          <li><strong>Autonomous?</strong> — explicit time dependence or not.</li>
          <li><strong>ICs / BCs</strong> — initial values $y(0)$, $y'(0)$ vs boundary values.</li>
        </ol>

        <h2 id="separable">Separable first-order</h2>
        <p>Form: $\\dfrac{{dy}}{{dx}} = g(x)h(y)$.</p>
        <div class="method-card">
          <h3>Method</h3>
          <ol>
            <li>Write $\\dfrac{{dy}}{{h(y)}} = g(x)\\,dx$ (assume $h(y)\\neq 0$).</li>
            <li>Integrate both sides.</li>
            <li>Solve for $y$ if possible; apply IC for the constant.</li>
            <li>Check singular solutions $h(y)=0$.</li>
          </ol>
        </div>
        <div class="worked">
          <div class="worked-header">Example — exponential growth</div>
          <div class="worked-body">
            <div class="step"><div class="step-num">1</div><div class="step-body">
              <p>$\\dot{{N}} = k N$, $N(0)=N_0$.</p>
            </div></div>
            <div class="step"><div class="step-num">2</div><div class="step-body">
              <p>$dN/N = k\\,dt$ → $\\ln|N| = kt + C$.</p>
            </div></div>
            <div class="step"><div class="step-num">3</div><div class="step-body">
              <p>$N = N_0 e^{{kt}}$.</p>
            </div></div>
          </div>
        </div>

        <h2 id="linear1">Linear first-order</h2>
        <div class="equation-block">
          <div class="eq-label">Standard form</div>
          $$
          y' + P(x)y = Q(x)
          $$
        </div>
        <div class="method-card">
          <h3>Integrating-factor method</h3>
          <ol>
            <li>Compute $\\mu(x) = \\exp\\int P(x)\\,dx$.</li>
            <li>Multiply through: $(\\mu y)' = \\mu Q$.</li>
            <li>Integrate: $\\mu y = \\int \\mu Q\\,dx + C$.</li>
            <li>$y = \\mu^{{-1}}(\\cdots)$.</li>
          </ol>
        </div>
        <div class="worked">
          <div class="worked-header">Example</div>
          <div class="worked-body">
            <div class="step"><div class="step-num">1</div><div class="step-body">
              <p>$y' + 2y = e^{{-x}}$, write $P=2$, $Q=e^{{-x}}$.</p>
            </div></div>
            <div class="step"><div class="step-num">2</div><div class="step-body">
              <p>$\\mu = e^{{\\int 2dx}} = e^{{2x}}$.</p>
            </div></div>
            <div class="step"><div class="step-num">3</div><div class="step-body">
              <p>$(e^{{2x}} y)' = e^{{x}}$ → $e^{{2x}} y = e^{{x}} + C$.</p>
            </div></div>
            <div class="step"><div class="step-num">4</div><div class="step-body">
              <p>$y = e^{{-x}} + C e^{{-2x}}$.</p>
            </div></div>
          </div>
        </div>

        <h2 id="second">Second-order linear, constant coefficients</h2>
        <div class="equation-block">
          $$
          y'' + a y' + b y = g(x)
          $$
        </div>
        <div class="method-card">
          <h3>Homogeneous solution ($g=0$)</h3>
          <ol>
            <li>Characteristic equation $r^2 + a r + b = 0$.</li>
            <li><strong>Two real roots</strong> $r_1\\neq r_2$: $y_h = c_1 e^{{r_1 x}} + c_2 e^{{r_2 x}}$.</li>
            <li><strong>Repeated root</strong> $r$: $y_h = (c_1 + c_2 x)e^{{rx}}$.</li>
            <li><strong>Complex</strong> $\\alpha\\pm i\\omega$: $y_h = e^{{\\alpha x}}(c_1\\cos\\omega x + c_2\\sin\\omega x)$.</li>
          </ol>
          <h3>Particular solution</h3>
          <p>Undetermined coefficients when $g$ is poly/exp/sin/cos; variation of parameters otherwise. Full solution $y=y_h+y_p$.</p>
        </div>

        <h2 id="derive">Deriving ODEs from physics</h2>
        <p>Pattern used across Codex:</p>
        <ol>
          <li>Write a <strong>balance</strong> (mass, energy, charge, momentum) on a lumped control volume.</li>
          <li>Express rates with constitutive laws (Ohm, Fourier, Newton cooling, Hooke…).</li>
          <li>Introduce a single state variable → one ODE (or a system → <a href="linear-algebra.html">matrices</a> / eigenvalues for modes).</li>
        </ol>

        <h2 id="worked-eng">Engineering walk-throughs</h2>
        <div class="worked">
          <div class="worked-header">Newton cooling / lumped thermal mass</div>
          <div class="worked-body">
            <div class="step"><div class="step-num">1</div><div class="step-body">
              <p>Energy: $mc\\dfrac{{dT}}{{dt}} = -hA(T-T_\\infty)$.</p>
            </div></div>
            <div class="step"><div class="step-num">2</div><div class="step-body">
              <p>Separable in $\\theta=T-T_\\infty$: $\\dot{{\\theta}} = -(hA/mc)\\theta$.</p>
            </div></div>
            <div class="step"><div class="step-num">3</div><div class="step-body">
              <p>$T(t)=T_\\infty + (T_0-T_\\infty)e^{{-t/\\tau}}$, $\\tau=mc/(hA)$.</p>
            </div></div>
          </div>
        </div>
        <div class="worked">
          <div class="worked-header">RC circuit</div>
          <div class="worked-body">
            <div class="step"><div class="step-num">1</div><div class="step-body">
              <p>KVL: $V_R + V_C = V_s$ → $R\\dot{{q}} + q/C = V_s$ or $RC\\,\\dot{{v}}+v=V_s$.</p>
            </div></div>
            <div class="step"><div class="step-num">2</div><div class="step-body">
              <p>Linear first-order; integrating factor $e^{{t/RC}}$.</p>
            </div></div>
            <div class="step"><div class="step-num">3</div><div class="step-body">
              <p>Same math as cooling — see <a href="rc-rl-transients.html">RC/RL transients</a>.</p>
            </div></div>
          </div>
        </div>
        <div class="worked">
          <div class="worked-header">Mass–spring–damper</div>
          <div class="worked-body">
            <div class="step"><div class="step-num">1</div><div class="step-body">
              <p>Newton: $m\\ddot{{x}} + c\\dot{{x}} + kx = F(t)$.</p>
            </div></div>
            <div class="step"><div class="step-num">2</div><div class="step-body">
              <p>Characteristic $mr^2+cr+k=0$ → over / critical / under-damped from discriminant.</p>
            </div></div>
            <div class="step"><div class="step-num">3</div><div class="step-body">
              <p>Under-damped: oscillation at $\\omega_d = \\sqrt{{\\omega_n^2-\\zeta^2\\omega_n^2}}$.</p>
            </div></div>
          </div>
        </div>
        <div class="worked">
          <div class="worked-header">Radioactive decay</div>
          <div class="worked-body">
            <div class="step"><div class="step-num">1</div><div class="step-body">
              <p>$\\dot{{N}}=-\\lambda N$ → $N=N_0 e^{{-\\lambda t}}$ — see <a href="radioactivity-decay.html">radioactivity</a>.</p>
            </div></div>
          </div>
        </div>

        {TOOLS_COMMON}
        <pre class="code-sample">import sympy as sp
x = sp.symbols('x')
y = sp.Function('y')
ode = sp.diff(y(x), x) + 2*y(x) - sp.exp(-x)
print(sp.dsolve(ode, y(x)))

# Numeric IVP
from scipy.integrate import solve_ivp
import numpy as np
f = lambda t, y: -0.5*y
sol = solve_ivp(f, [0, 10], [1.0], dense_output=True)</pre>

        <h2 id="see-also">See also</h2>
        <ul class="see-also">
          <li><a href="derivatives.html">Derivatives</a></li>
          <li><a href="integrals.html">Integrals</a></li>
          <li><a href="linear-algebra.html">Matrix algebra</a></li>
          <li><a href="eigenvalues-eigenvectors.html">Eigenvalues &amp; eigenvectors</a></li>
          <li><a href="numerical-methods.html">Numerical methods</a></li>
        </ul>
        <h2 id="references">References</h2>
        <ol class="references">
          <li><cite><a href="https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/" target="_blank" rel="noopener">MIT OCW 18.03SC</a></cite></li>
          <li><cite><a href="https://math.libretexts.org/Bookshelves/Differential_Equations" target="_blank" rel="noopener">LibreTexts Differential Equations</a></cite></li>
          <li><cite><a href="https://docs.sympy.org/latest/modules/solvers/ode.html" target="_blank" rel="noopener">SymPy ODE solvers</a></cite></li>
          <li><cite><a href="https://docs.scipy.org/doc/scipy/reference/integrate.html" target="_blank" rel="noopener">SciPy integrate / solve_ivp</a></cite></li>
        </ol>
""",
}

EXTRA["linear-algebra"] = {
    "title": "Matrix algebra",
    "crumb": "Linear algebra",
    "lead": "Matrices encode linear maps and systems of equations — circuit networks, discretized PDEs, least squares, and coupled ODEs. This page covers core matrix algebra; eigenvalues get their own deep dive.",
    "chips": chips("matrices", "systems"),
    "toc": toc([
        ("objects", "Vectors & matrices"),
        ("ops", "Operations"),
        ("systems", "Linear systems"),
        ("det-inv", "Determinant & inverse"),
        ("worked", "Step-by-step Gaussian elimination"),
        ("tools", "Coding tools"),
        ("see-also", "See also"),
        ("references", "References"),
    ]),
    "body": f"""
        <h2 id="objects">Vectors &amp; matrices</h2>
        <p>A vector $\\mathbf{{x}}\\in\\mathbb{{R}}^n$ is an ordered list. An $m\\times n$ matrix $A$ maps $\\mathbb{{R}}^n\\to\\mathbb{{R}}^m$ by $\\mathbf{{y}}=A\\mathbf{{x}}$.</p>

        <h2 id="ops">Operations</h2>
        <ul>
          <li><strong>Addition</strong> entrywise (same shape).</li>
          <li><strong>Scalar multiply</strong> entrywise.</li>
          <li><strong>Product</strong> $(AB)_{{ik}} = \\sum_j A_{{ij}} B_{{jk}}$ — columns of $B$ transformed by $A$.</li>
          <li><strong>Transpose</strong> $A^T$: rows ↔ columns. Symmetric: $A=A^T$.</li>
          <li><strong>Identity</strong> $I$ with $AI=IA=A$.</li>
        </ul>

        <h2 id="systems">Linear systems</h2>
        <div class="equation-block">
          $$
          A\\mathbf{{x}} = \\mathbf{{b}}
          $$
        </div>
        <p>Unique solution when $A$ is invertible (square, full rank). Under/over-determined systems use rank and least squares.</p>

        <h2 id="det-inv">Determinant &amp; inverse</h2>
        <ul>
          <li>$\\det A \\neq 0 \\Leftrightarrow A$ invertible.</li>
          <li>$A^{{-1}}A = I$; solve via $A^{{-1}}\\mathbf{{b}}$ or, better, factorization (LU) without forming $A^{{-1}}$ explicitly.</li>
          <li>$2\\times 2$: $\\det\\begin{{bmatrix}}a&amp;b\\\\c&amp;d\\end{{bmatrix}}=ad-bc$, inverse $\\frac{{1}}{{ad-bc}}\\begin{{bmatrix}}d&amp;-b\\\\-c&amp;a\\end{{bmatrix}}$.</li>
        </ul>

        <h2 id="worked">Step-by-step Gaussian elimination</h2>
        <div class="worked">
          <div class="worked-header">Solve a 2×2 system</div>
          <div class="worked-body">
            <div class="step"><div class="step-num">1</div><div class="step-body">
              <p>System: $2x+y=5$, $x-y=1$. Augmented matrix $\\left[\\begin{{array}}{{cc|c}}2&amp;1&amp;5\\\\1&amp;-1&amp;1\\end{{array}}\\right]$.</p>
            </div></div>
            <div class="step"><div class="step-num">2</div><div class="step-body">
              <p>R2 ← R2 − ½ R1 → $\\left[\\begin{{array}}{{cc|c}}2&amp;1&amp;5\\\\0&amp;-3/2&amp;-3/2\\end{{array}}\\right]$.</p>
            </div></div>
            <div class="step"><div class="step-num">3</div><div class="step-body">
              <p>Back-substitute: $-\\tfrac{{3}}{{2}}y=-\\tfrac{{3}}{{2}}$ → $y=1$; then $2x+1=5$ → $x=2$.</p>
            </div></div>
          </div>
        </div>

        {TOOLS_COMMON}
        <pre class="code-sample">import numpy as np
A = np.array([[2.0, 1.0], [1.0, -1.0]])
b = np.array([5.0, 1.0])
print(np.linalg.solve(A, b))          # preferred
print(np.linalg.det(A), np.linalg.inv(A))

import sympy as sp
A_s = sp.Matrix([[2,1],[1,-1]])
print(A_s.rref())  # exact rational row reduction</pre>

        <h2 id="see-also">See also</h2>
        <ul class="see-also">
          <li><a href="eigenvalues-eigenvectors.html">Eigenvalues &amp; eigenvectors</a></li>
          <li><a href="ordinary-differential-equations.html">ODEs</a></li>
          <li><a href="kirchhoff-laws.html">Kirchhoff’s laws</a></li>
          <li><a href="numerical-methods.html">Numerical methods</a></li>
        </ul>
        <h2 id="references">References</h2>
        <ol class="references">
          <li><cite><a href="https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/" target="_blank" rel="noopener">MIT OCW 18.06</a></cite> — Strang lectures.</li>
          <li><cite><a href="https://www.3blue1brown.com/topics/linear-algebra" target="_blank" rel="noopener">3Blue1Brown — Essence of LA</a></cite></li>
          <li><cite><a href="https://numpy.org/doc/stable/reference/routines.linalg.html" target="_blank" rel="noopener">NumPy linalg</a></cite></li>
          <li><cite><a href="https://docs.sympy.org/latest/modules/matrices/matrices.html" target="_blank" rel="noopener">SymPy matrices</a></cite></li>
        </ol>
""",
}

EXTRA["eigenvalues-eigenvectors"] = {
    "title": "Eigenvalues and eigenvectors",
    "crumb": "Linear algebra",
    "lead": "An eigenvector is a direction a linear map stretches without rotating; the eigenvalue is the stretch factor. Modes of vibration, principal stresses, and stability of linear ODE systems are eigenvalue problems.",
    "chips": chips("eigen", "modes"),
    "toc": toc([
        ("definition", "Definition"),
        ("compute", "How to compute (step-by-step)"),
        ("worked", "Worked 2×2"),
        ("why", "Why engineers care"),
        ("ode", "Link to ODE systems"),
        ("tools", "Coding tools"),
        ("see-also", "See also"),
        ("references", "References"),
    ]),
    "body": f"""
        <h2 id="definition">Definition</h2>
        <div class="equation-block">
          <div class="eq-label">Eigen-equation</div>
          $$
          A\\mathbf{{v}} = \\lambda \\mathbf{{v}},\\quad \\mathbf{{v}}\\neq \\mathbf{{0}}
          $$
        </div>
        <p>Equivalently $(A-\\lambda I)\\mathbf{{v}}=0$ needs a nontrivial nullspace ⇒ $\\det(A-\\lambda I)=0$.</p>

        <h2 id="compute">How to compute (step-by-step)</h2>
        <div class="method-card">
          <ol>
            <li>Form $A-\\lambda I$ (symbolic $\\lambda$).</li>
            <li>Compute characteristic polynomial $p(\\lambda)=\\det(A-\\lambda I)$.</li>
            <li>Solve $p(\\lambda)=0$ for eigenvalues $\\lambda_i$.</li>
            <li>For each $\\lambda_i$, solve $(A-\\lambda_i I)\\mathbf{{v}}=0$ (nullspace) and normalize if desired.</li>
            <li>If $A$ is symmetric/Hermitian, expect real $\\lambda$ and orthogonal eigenvectors.</li>
          </ol>
        </div>

        <h2 id="worked">Worked 2×2</h2>
        <div class="worked">
          <div class="worked-header">Find eigenpairs of $A=\\begin{{bmatrix}}2&amp;1\\\\1&amp;2\\end{{bmatrix}}$</div>
          <div class="worked-body">
            <div class="step"><div class="step-num">1</div><div class="step-body">
              <p>$A-\\lambda I = \\begin{{bmatrix}}2-\\lambda&amp;1\\\\1&amp;2-\\lambda\\end{{bmatrix}}$.</p>
            </div></div>
            <div class="step"><div class="step-num">2</div><div class="step-body">
              <p>$\\det=(2-\\lambda)^2-1 = \\lambda^2-4\\lambda+3=(\\lambda-1)(\\lambda-3)$.</p>
            </div></div>
            <div class="step"><div class="step-num">3</div><div class="step-body">
              <p>$\\lambda_1=1$, $\\lambda_2=3$.</p>
            </div></div>
            <div class="step"><div class="step-num">4</div><div class="step-body">
              <p>For $\\lambda=1$: $(A-I)\\mathbf{{v}}=\\begin{{bmatrix}}1&amp;1\\\\1&amp;1\\end{{bmatrix}}\\mathbf{{v}}=0$ → $v_1=-v_2$, e.g. $\\mathbf{{v}}_1=(1,-1)$.</p>
            </div></div>
            <div class="step"><div class="step-num">5</div><div class="step-body">
              <p>For $\\lambda=3$: $\\mathbf{{v}}_2=(1,1)$. Note $A$ symmetric ⇒ eigenvectors orthogonal.</p>
            </div></div>
          </div>
        </div>

        <h2 id="why">Why engineers care</h2>
        <ul>
          <li><strong>Vibration / buckling:</strong> natural frequencies from $K\\mathbf{{v}}=\\omega^2 M\\mathbf{{v}}$ (generalized eigenproblem).</li>
          <li><strong>Principal axes:</strong> stress/strain tensors diagonalize in an eigenbasis.</li>
          <li><strong>PCA / data:</strong> covariance eigenvectors = principal components.</li>
          <li><strong>Markov / graphs:</strong> spectral gap controls mixing and connectivity.</li>
        </ul>

        <h2 id="ode">Link to ODE systems</h2>
        <p>For $\\dot{{\\mathbf{{x}}}} = A\\mathbf{{x}}$, solutions involve $e^{{\\lambda t}}$ along eigenvectors. Stability: all $\\mathrm{{Re}}(\\lambda)&lt;0$. Diagonalizable $A=V\\Lambda V^{{-1}}$ decouples modes — this is why ODEs and matrix algebra meet.</p>

        {TOOLS_COMMON}
        <pre class="code-sample">import numpy as np
A = np.array([[2.0, 1.0], [1.0, 2.0]])
w, V = np.linalg.eig(A)
print('eigenvalues', w)
print('eigenvectors (columns)\\n', V)

import sympy as sp
A_s = sp.Matrix([[2,1],[1,2]])
print(A_s.eigenvals())
print(A_s.eigenvects())</pre>

        <h2 id="see-also">See also</h2>
        <ul class="see-also">
          <li><a href="linear-algebra.html">Matrix algebra</a></li>
          <li><a href="ordinary-differential-equations.html">ODEs</a></li>
          <li><a href="complex-numbers.html">Complex numbers</a></li>
          <li><a href="numerical-methods.html">Numerical methods</a></li>
        </ul>
        <h2 id="references">References</h2>
        <ol class="references">
          <li><cite><a href="https://en.wikipedia.org/wiki/Eigenvalues_and_eigenvectors" target="_blank" rel="noopener">Wikipedia — Eigenvalues and eigenvectors</a></cite></li>
          <li><cite><a href="https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/" target="_blank" rel="noopener">MIT OCW 18.06</a></cite> — eigenvalue lectures.</li>
          <li><cite><a href="https://numpy.org/doc/stable/reference/generated/numpy.linalg.eig.html" target="_blank" rel="noopener">numpy.linalg.eig</a></cite></li>
          <li><cite><a href="https://docs.scipy.org/doc/scipy/reference/linalg.html" target="_blank" rel="noopener">SciPy linalg</a></cite> — generalized eigenproblems.</li>
        </ol>
""",
}

EXTRA["complex-numbers"] = {
    "title": "Complex numbers",
    "crumb": "Foundations",
    "lead": "Complex arithmetic is the natural language of AC circuits, impedance, and oscillatory ODE solutions.",
    "chips": chips("complex", "phasors"),
    "toc": toc([
        ("forms", "Rectangular & polar"),
        ("euler", "Euler’s formula"),
        ("worked", "Worked example"),
        ("tools", "Coding tools"),
        ("see-also", "See also"),
        ("references", "References"),
    ]),
    "body": f"""
        <h2 id="forms">Rectangular &amp; polar</h2>
        <div class="equation-block">
          $$
          z = x + iy = re^{{i\\theta}},\\quad
          r=|z|=\\sqrt{{x^2+y^2}},\\quad
          \\theta=\\arg z
          $$
        </div>

        <h2 id="euler">Euler’s formula</h2>
        <p>$e^{{i\\theta}}=\\cos\\theta + i\\sin\\theta$. Multiplication adds angles — why phasors rotate.</p>

        <h2 id="worked">Worked example</h2>
        <div class="worked">
          <div class="worked-header">Divide in polar form</div>
          <div class="worked-body">
            <div class="step"><div class="step-num">1</div><div class="step-body">
              <p>$z_1=1+i$, $z_2=1-i$. Find $z_1/z_2$.</p>
            </div></div>
            <div class="step"><div class="step-num">2</div><div class="step-body">
              <p>$|z_1|=\\sqrt{{2}}$, $\\arg=\\pi/4$; $|z_2|=\\sqrt{{2}}$, $\\arg=-\\pi/4$.</p>
            </div></div>
            <div class="step"><div class="step-num">3</div><div class="step-body">
              <p>Quotient magnitude $1$, angle $\\pi/2$ → $i$.</p>
            </div></div>
          </div>
        </div>

        {TOOLS_COMMON}
        <pre class="code-sample">import cmath, numpy as np
z = 1+1j
print(abs(z), cmath.phase(z), np.exp(1j*np.pi/4))</pre>

        <h2 id="see-also">See also</h2>
        <ul class="see-also">
          <li><a href="trigonometry.html">Trigonometry</a></li>
          <li><a href="ac-phasors.html">AC phasors</a></li>
          <li><a href="ordinary-differential-equations.html">ODEs</a></li>
        </ul>
        <h2 id="references">References</h2>
        <ol class="references">
          <li><cite><a href="https://en.wikipedia.org/wiki/Complex_number" target="_blank" rel="noopener">Wikipedia — Complex number</a></cite></li>
          <li><cite><a href="https://www.allaboutcircuits.com/textbook/alternating-current/chpt-2/complex-numbers/" target="_blank" rel="noopener">All About Circuits — Complex numbers</a></cite></li>
        </ol>
""",
}

EXTRA["numerical-methods"] = {
    "title": "Numerical methods",
    "crumb": "Computation",
    "lead": "When closed forms fail, we approximate: roots, integrals, and ODE trajectories. Good engineering practice pairs analytic structure with verified numerics.",
    "chips": chips("numerics", "computation"),
    "toc": toc([
        ("roots", "Root finding"),
        ("quad", "Quadrature"),
        ("ode", "ODE stepping"),
        ("linalg-num", "Numeric linear algebra"),
        ("tools", "Coding tools"),
        ("see-also", "See also"),
        ("references", "References"),
    ]),
    "body": f"""
        <h2 id="roots">Root finding</h2>
        <p>Bisection (robust), Newton $x_{{n+1}}=x_n - f(x_n)/f'(x_n)$ (fast near simple roots).</p>

        <h2 id="quad">Quadrature</h2>
        <p>Trapezoid / Simpson for smooth integrands; adaptive quadrature in SciPy’s <code>quad</code>.</p>

        <h2 id="ode">ODE stepping</h2>
        <p>Euler is pedagogical; use RK45 / BDF (<code>solve_ivp</code>) in practice. Stiff thermal/chemical systems need implicit methods.</p>

        <h2 id="linalg-num">Numeric linear algebra</h2>
        <p>Prefer <code>solve</code> over explicit inverse. Condition number warns about sensitivity — see also eigenvalues of $A^T A$.</p>

        {TOOLS_COMMON}
        <pre class="code-sample">from scipy.optimize import root_scalar
from scipy.integrate import solve_ivp, quad
import numpy as np
print(root_scalar(lambda x: x**3 - 2, bracket=[0, 2]))
print(quad(np.sin, 0, np.pi))
solve_ivp(lambda t,y: -y, [0,5], [1.0])</pre>

        <h2 id="see-also">See also</h2>
        <ul class="see-also">
          <li><a href="ordinary-differential-equations.html">ODEs</a></li>
          <li><a href="integrals.html">Integrals</a></li>
          <li><a href="linear-algebra.html">Matrix algebra</a></li>
          <li><a href="eigenvalues-eigenvectors.html">Eigenvalues</a></li>
        </ul>
        <h2 id="references">References</h2>
        <ol class="references">
          <li><cite><a href="https://en.wikipedia.org/wiki/Numerical_analysis" target="_blank" rel="noopener">Wikipedia — Numerical analysis</a></cite></li>
          <li><cite><a href="https://docs.scipy.org/doc/scipy/reference/" target="_blank" rel="noopener">SciPy reference</a></cite></li>
          <li><cite><a href="https://dlmf.nist.gov/" target="_blank" rel="noopener">NIST DLMF</a></cite></li>
        </ol>
""",
}

# Fix stub links that point to topic.html style — functions-graphs references matplotlib as coding stub via topic
EXTRA["functions-graphs"]["body"] = EXTRA["functions-graphs"]["body"].replace(
    '<li><a href="matplotlib-plotting.html">Matplotlib plotting</a> <span class="muted">(Coding stub)</span></li>',
    '<li><a href="../topic.html?id=matplotlib-plotting">Matplotlib plotting</a> <span class="muted">(Coding)</span></li>',
)
EXTRA["trigonometry"]["body"] = EXTRA["trigonometry"]["body"].replace(
    '<li>AC signals and <a href="ac-phasors.html">phasors</a></li>',
    '<li>AC signals and <a href="../topic.html?id=ac-phasors">phasors</a></li>',
)
EXTRA["ordinary-differential-equations"]["body"] = EXTRA["ordinary-differential-equations"]["body"].replace(
    'see <a href="rc-rl-transients.html">RC/RL transients</a>',
    'see <a href="../topic.html?id=rc-rl-transients">RC/RL transients</a>',
).replace(
    'see <a href="radioactivity-decay.html">radioactivity</a>',
    'see <a href="../topic.html?id=radioactivity-decay">radioactivity</a>',
)
EXTRA["linear-algebra"]["body"] = EXTRA["linear-algebra"]["body"].replace(
    '<li><a href="kirchhoff-laws.html">Kirchhoff’s laws</a></li>',
    '<li><a href="../topic.html?id=kirchhoff-laws">Kirchhoff’s laws</a></li>',
)
EXTRA["multivariable-calculus"]["body"] = EXTRA["multivariable-calculus"]["body"].replace(
    '<li>Flux integrals in <a href="vector-calculus.html">vector calculus</a>.</li>',
    '<li>Flux integrals in <a href="../topic.html?id=vector-calculus">vector calculus</a>.</li>',
)
EXTRA["complex-numbers"]["body"] = EXTRA["complex-numbers"]["body"].replace(
    '<li><a href="ac-phasors.html">AC phasors</a></li>',
    '<li><a href="../topic.html?id=ac-phasors">AC phasors</a></li>',
)
EXTRA["trigonometry"]["body"] = EXTRA["trigonometry"]["body"].replace(
    '<li><a href="fourier-series.html">Fourier series</a> basis functions</li>',
    '<li><a href="../topic.html?id=fourier-series">Fourier series</a> basis functions</li>',
)
EXTRA["trigonometry"]["body"] = EXTRA["trigonometry"]["body"].replace(
    '<li><a href="fourier-series.html">Fourier series</a></li>',
    '<li><a href="../topic.html?id=fourier-series">Fourier series</a></li>',
)
