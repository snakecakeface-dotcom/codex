# -*- coding: utf-8 -*-
"""Generate Controls outline HTML articles that cite eq.* SSOT ids."""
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
      <a href="../matrix.html">Matrix</a>
      <a href="../graph.html">Graph</a>
      <a href="../about.html">About</a>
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
        <p class="breadcrumb"><a href="../index.html">Codex</a> · <a href="../domain.html?name=Controls">Controls</a> · {crumb}</p>
        <h1 class="article-title">{title}</h1>
        <p class="article-lead">{lead}</p>
        <div class="meta-row">
          <span class="chip">Controls</span>
          <span class="chip neutral">outline</span>
          <span class="chip neutral">framework spine</span>
        </div>
{toc}
{body}
      </article>
    </main>
  </div>

  <footer class="site-footer">
    Codex · Controls spine · <a href="../matrix.html">Matrix</a>
  </footer>

  <script src="../js/catalog.js"></script>
  <script src="../js/app.js"></script>
</body>
</html>
"""


def toc(items: list[tuple[str, str]]) -> str:
    lis = "\n".join(f'            <li><a href="#{i}">{t}</a></li>' for i, t in items)
    return f"""        <nav class="toc" aria-label="Contents">
          <strong>Contents</strong>
          <ol>
{lis}
          </ol>
        </nav>
"""


ARTICLES = {
    "control-systems-overview": {
        "title": "Control systems overview",
        "crumb": "Overview",
        "lead": (
            "Feedback control measures an output, compares it to a reference, and commands a plant "
            "so the error shrinks. This page is the entry node of the Controls framework spine."
        ),
        "toc": [
            ("idea", "Feedback idea"),
            ("loop", "Unity-feedback loop"),
            ("specs", "Performance specs"),
            ("path", "Learning path"),
            ("see-also", "See also"),
            ("references", "References"),
        ],
        "body": r"""
        <h2 id="idea">Feedback idea</h2>
        <p>
          Open-loop commands ignore disturbances and model error. Closing the loop with
          <code>concept.feedback_loop</code> uses measurements to correct them. Codex stores the
          algebra under stable <code>eq.*</code> ids — article KaTeX is a rendering of that SSOT.
        </p>

        <h2 id="loop">Unity-feedback loop</h2>
        <p>
          For plant $G(s)$ and controller $C(s)$ with unity negative feedback, the closed-loop map
          from reference $R$ to output $Y$ is SSOT id <code>eq.controls.unity_feedback_closed_loop</code>:
        </p>
        <div class="equation-block">
          <div class="eq-label">eq.controls.unity_feedback_closed_loop</div>
          $$
          T(s)=\frac{C(s)G(s)}{1+C(s)G(s)}
          $$
        </div>
        <p>
          The product $L(s)=C(s)G(s)$ (<code>eq.controls.open_loop_l</code>) is what Bode/Nyquist
          methods inspect for margins.
        </p>

        <h2 id="specs">Performance specs</h2>
        <ul>
          <li>Transient — rise time, overshoot, settling time (often via second-order prototypes).</li>
          <li>Steady-state — error to steps/ramps (final-value theorem on $E=R-Y$).</li>
          <li>Robustness — gain/phase margins on $L(j\omega)$.</li>
        </ul>

        <h2 id="path">Learning path</h2>
        <ol>
          <li><a href="transfer-functions.html">Transfer functions</a> — plants as $G(s)$.</li>
          <li><a href="pid-control.html">PID control</a> — a concrete $C(s)$.</li>
          <li><a href="stability-margins.html">Stability and margins</a> — when the loop is safe.</li>
        </ol>

        <h2 id="see-also">See also</h2>
        <ul class="see-also">
          <li><a href="ordinary-differential-equations.html">Ordinary differential equations</a></li>
          <li><a href="complex-numbers.html">Complex numbers</a></li>
          <li><a href="rc-rl-transients.html">RC/RL transients</a> (plant intuition)</li>
        </ul>

        <h2 id="references">References</h2>
        <ol class="references">
          <li><cite><a href="https://en.wikipedia.org/wiki/Control_theory">Wikipedia — Control theory</a></cite></li>
          <li><cite><a href="https://ocw.mit.edu/search/?q=feedback+control">MIT OCW — Feedback control</a></cite></li>
        </ol>
""",
    },
    "transfer-functions": {
        "title": "Transfer functions",
        "crumb": "Transfer functions",
        "lead": (
            "Transfer functions encode LTI input–output behavior in the Laplace domain so loops "
            "can be composed with algebra instead of re-deriving ODEs each time."
        ),
        "toc": [
            ("definition", "Definition"),
            ("first-order", "First-order plant"),
            ("blocks", "Block algebra"),
            ("worked", "Worked example"),
            ("see-also", "See also"),
            ("references", "References"),
        ],
        "body": r"""
        <h2 id="definition">Definition</h2>
        <p>
          For zero initial conditions, $G(s)=Y(s)/U(s)$. Poles/zeros summarize free and forced response.
          Codex SSOT for a common plant template is <code>eq.controls.first_order_plant</code>.
        </p>

        <h2 id="first-order">First-order plant</h2>
        <div class="equation-block">
          <div class="eq-label">eq.controls.first_order_plant</div>
          $$
          G(s)=\frac{K}{\tau s+1}
          $$
        </div>
        <p>
          $K$ is the steady-state gain to a unit step; $\tau$ is the time to $\approx 63\%$ of the
          final value for a first-order step response.
        </p>

        <h2 id="blocks">Block algebra</h2>
        <ul>
          <li>Series — multiply transfer functions.</li>
          <li>Parallel — add.</li>
          <li>Unity feedback — use <code>eq.controls.unity_feedback_closed_loop</code>.</li>
        </ul>

        <h2 id="worked">Worked example</h2>
        <div class="worked">
          <div class="worked-header">Step response of $G=2/(5s+1)$</div>
          <div class="worked-body">
            <div class="step">
              <div class="step-num">1</div>
              <div class="step-body"><p>Identify $K=2$, $\tau=5\,\mathrm{s}$ from <code>eq.controls.first_order_plant</code>.</p></div>
            </div>
            <div class="step">
              <div class="step-num">2</div>
              <div class="step-body"><p>Steady output to a unit step is $K=2$; time constant $5\,\mathrm{s}$.</p></div>
            </div>
          </div>
        </div>

        <h2 id="see-also">See also</h2>
        <ul class="see-also">
          <li><a href="control-systems-overview.html">Control systems overview</a></li>
          <li><a href="pid-control.html">PID control</a></li>
          <li><a href="ordinary-differential-equations.html">ODEs</a></li>
        </ul>

        <h2 id="references">References</h2>
        <ol class="references">
          <li><cite><a href="https://en.wikipedia.org/wiki/Transfer_function">Wikipedia — Transfer function</a></cite></li>
        </ol>
""",
    },
    "pid-control": {
        "title": "PID control",
        "crumb": "PID",
        "lead": (
            "PID is the workhorse SISO controller: proportional action for present error, integral "
            "for accumulated error, derivative for trend — with clear practical caveats."
        ),
        "toc": [
            ("form", "Ideal parallel form"),
            ("loop", "In the loop"),
            ("tuning", "Tuning intuition"),
            ("limits", "Limits of the ideal form"),
            ("see-also", "See also"),
            ("references", "References"),
        ],
        "body": r"""
        <h2 id="form">Ideal parallel form</h2>
        <div class="equation-block">
          <div class="eq-label">eq.controls.pid_controller</div>
          $$
          C(s)=K_p+\frac{K_i}{s}+K_d s
          $$
        </div>

        <h2 id="loop">In the loop</h2>
        <p>
          With plant $G$, the open loop is $L=CG$ (<code>eq.controls.open_loop_l</code>) and the
          complementary sensitivity is <code>eq.controls.unity_feedback_closed_loop</code>.
        </p>

        <h2 id="tuning">Tuning intuition</h2>
        <ul>
          <li>$K_p$ — faster response, can increase overshoot.</li>
          <li>$K_i$ — kills steady-state step error; can destabilize if too large.</li>
          <li>$K_d$ — damps; amplifies measurement noise in the ideal form.</li>
        </ul>

        <h2 id="limits">Limits of the ideal form</h2>
        <p>
          Real derivative terms use a low-pass filter; integrators need anti-windup. Those implementation
          details stay in pedagogy — the SSOT id above remains the ideal teaching form.
        </p>

        <h2 id="see-also">See also</h2>
        <ul class="see-also">
          <li><a href="transfer-functions.html">Transfer functions</a></li>
          <li><a href="stability-margins.html">Stability and margins</a></li>
          <li><a href="embedded-control-loops.html">Embedded control loops</a></li>
        </ul>

        <h2 id="references">References</h2>
        <ol class="references">
          <li><cite><a href="https://en.wikipedia.org/wiki/PID_controller">Wikipedia — PID controller</a></cite></li>
        </ol>
""",
    },
    "stability-margins": {
        "title": "Stability and margins",
        "crumb": "Margins",
        "lead": (
            r"Margins quantify how much gain or phase uncertainty the loop can absorb before "
            r"crossing the stability boundary — read from $L(j\omega)$, not from $T(s)$ alone."
        ),
        "toc": [
            ("loop", "Why open-loop $L$"),
            ("gain", "Gain margin"),
            ("phase", "Phase margin (companion)"),
            ("practice", "Practice notes"),
            ("see-also", "See also"),
            ("references", "References"),
        ],
        "body": r"""
        <h2 id="loop">Why open-loop $L$</h2>
        <p>
          For unity feedback, encirclements of $-1$ by $L(j\omega)$ decide closed-loop stability
          (Nyquist). Bode margins are convenient scalars extracted from the same $L$
          (<code>eq.controls.open_loop_l</code>).
        </p>

        <h2 id="gain">Gain margin</h2>
        <div class="equation-block">
          <div class="eq-label">eq.controls.gain_margin</div>
          $$
          \mathrm{GM}=\frac{1}{\lvert L(j\omega_{\mathrm{pc}})\rvert}
          $$
        </div>
        <p>
          $\omega_{\mathrm{pc}}$ is a phase-crossover frequency where $\angle L=-180^\circ$.
          Engineers often report $20\log_{10}\mathrm{GM}$ in decibels.
        </p>

        <h2 id="phase">Phase margin (companion)</h2>
        <p>
          Phase margin is how far $\angle L(j\omega_{\mathrm{gc}})$ sits above $-180^\circ$ at the
          gain-crossover where $|L|=1$. It is taught with GM; a dedicated <code>eq.*</code> can be
          added when the SSOT set expands — do not invent a second latex authority in HTML alone.
        </p>

        <h2 id="practice">Practice notes</h2>
        <ul>
          <li>Margins assume the intended loop shape; unstable open-loop plants need Nyquist care.</li>
          <li>Sensor delays and sampling eat phase margin — link forward to embedded loops.</li>
        </ul>

        <h2 id="see-also">See also</h2>
        <ul class="see-also">
          <li><a href="pid-control.html">PID control</a></li>
          <li><a href="transfer-functions.html">Transfer functions</a></li>
          <li><a href="complex-numbers.html">Complex numbers</a></li>
        </ul>

        <h2 id="references">References</h2>
        <ol class="references">
          <li><cite><a href="https://en.wikipedia.org/wiki/Gain_margin">Wikipedia — Gain margin</a></cite></li>
          <li><cite><a href="https://en.wikipedia.org/wiki/Nyquist_stability_criterion">Wikipedia — Nyquist criterion</a></cite></li>
        </ol>
""",
    },
}


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for slug, art in ARTICLES.items():
        html = SHELL.format(
            title=art["title"],
            crumb=art["crumb"],
            lead=art["lead"],
            toc=toc(art["toc"]),
            body=art["body"],
        )
        path = OUT / f"{slug}.html"
        path.write_text(html, encoding="utf-8")
        print("wrote", path.relative_to(ROOT))


if __name__ == "__main__":
    main()
