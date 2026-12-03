/** Notebook index — paths relative to /web/. */
window.CODEX_NOTEBOOKS = [
  {
    id: "math-derivatives-demo",
    title: "Derivatives demo",
    file: "notebooks/files/math_derivatives_demo.ipynb",
    domain: "Mathematics",
    blurb: "SymPy differentiation and numeric check of y = x² sin(3x).",
    article_ids: ["derivatives"],
    requires_packages: ["sympy", "numpy", "matplotlib"],
  },
  {
    id: "math-ode-demo",
    title: "ODE methods demo",
    file: "notebooks/files/math_ode_demo.ipynb",
    domain: "Mathematics",
    blurb: "dsolve + SciPy solve_ivp for lumped cooling / RC-like decay.",
    article_ids: ["ordinary-differential-equations"],
    requires_packages: ["sympy", "numpy", "scipy", "matplotlib"],
  },
  {
    id: "math-eigen-demo",
    title: "Eigenvalues demo",
    file: "notebooks/files/math_eigen_demo.ipynb",
    domain: "Mathematics",
    blurb: "NumPy/SymPy eigenpairs and a geometric picture of A·circle.",
    article_ids: ["eigenvalues-eigenvectors", "linear-algebra"],
    requires_packages: ["numpy", "sympy", "matplotlib"],
  },
];

/** Harness lessons — paths on disk; not served by Codex (read-only pointers). */
window.CODEX_HARNESS_NOTEBOOKS = [
  {
    title: "Darcy–Weisbach pressure loss",
    path: "C:\\\\code\\\\engineering-harness\\\\learning\\\\01_darcy_weisbach_pressure_loss.ipynb",
    article_ids: ["darcy-weisbach", "reynolds-number"],
  },
  {
    title: "Interactive pressure-drop curves",
    path: "C:\\\\code\\\\engineering-harness\\\\learning\\\\03_interactive_pressure_drop_curves.ipynb",
    article_ids: ["darcy-weisbach", "friction-factor"],
  },
  {
    title: "Heat exchanger effectiveness–NTU",
    path: "C:\\\\code\\\\engineering-harness\\\\learning\\\\04_heat_exchanger_effectiveness_ntu.ipynb",
    article_ids: ["effectiveness-ntu"],
  },
  {
    title: "Nuclear two-phase flow boiling",
    path: "C:\\\\code\\\\engineering-harness\\\\learning\\\\08_nuclear_two_phase_flow_boiling.ipynb",
    article_ids: ["two-phase-boiling-channel", "fuel-rod-conduction"],
  },
];
