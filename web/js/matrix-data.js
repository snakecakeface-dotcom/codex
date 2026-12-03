/** GENERATED — python tools/build_knowledge.py */
window.CODEX_MATRIX = {
  "domains": [
    {
      "id": "Mathematics",
      "blurb": "Foundations every engineering path builds on.",
      "order": 0
    },
    {
      "id": "Coding",
      "blurb": "Computation, units, plots, and harness tooling.",
      "order": 1
    },
    {
      "id": "Mechanical",
      "blurb": "Fluids, thermo, machines.",
      "order": 2
    },
    {
      "id": "Electrical",
      "blurb": "Circuits and the thermal–electrical analogy.",
      "order": 3
    },
    {
      "id": "Chemical",
      "blurb": "Balances, transport, process heat.",
      "order": 4
    },
    {
      "id": "Nuclear",
      "blurb": "Fission heat, fuel, and channel thermal hydraulics.",
      "order": 5
    }
  ],
  "methodologies": [
    {
      "id": "calculus-foundations",
      "name": "Calculus foundations",
      "blurb": "Limits, derivatives, integrals, multivariable calculus."
    },
    {
      "id": "linear-algebra-methods",
      "name": "Linear algebra methods",
      "blurb": "Matrices, linear systems, eigenvalues, modal decoupling."
    },
    {
      "id": "lumped-dynamics",
      "name": "Lumped dynamics (ODEs)",
      "blurb": "First/second-order ODEs from balances on finite control volumes."
    },
    {
      "id": "continuum-fields",
      "name": "Continuum / field methods",
      "blurb": "Gradients, fluxes, PDEs, distributed parameter models."
    },
    {
      "id": "conservation-laws",
      "name": "Conservation laws",
      "blurb": "Mass, momentum, energy, charge balances."
    },
    {
      "id": "constitutive-relations",
      "name": "Constitutive relations",
      "blurb": "Material/device laws (Fourier, Ohm, Newton viscosity, equations of state)."
    },
    {
      "id": "dimensional-analysis",
      "name": "Dimensional analysis",
      "blurb": "Buckingham Π, similarity, scaling."
    },
    {
      "id": "dimensionless-correlations",
      "name": "Dimensionless correlations",
      "blurb": "Empirical/semi-empirical Nu(Re,Pr), friction factor charts, etc."
    },
    {
      "id": "network-analogy",
      "name": "Network / resistance analogy",
      "blurb": "Series-parallel networks; thermal–electrical analogy."
    },
    {
      "id": "circuit-analysis",
      "name": "Circuit analysis",
      "blurb": "KCL/KVL, phasors, impedance, linear circuits."
    },
    {
      "id": "thermodynamic-cycles",
      "name": "Thermodynamic cycles",
      "blurb": "Cycle analysis, efficiency limits, process paths."
    },
    {
      "id": "transport-phenomena",
      "name": "Transport phenomena",
      "blurb": "Heat, mass, and momentum transport as a unified methodology."
    },
    {
      "id": "property-models",
      "name": "Property models",
      "blurb": "EOS, steam tables, CoolProp/IAPWS-style lookups."
    },
    {
      "id": "numerical-approximation",
      "name": "Numerical approximation",
      "blurb": "Discretization, root finding, quadrature, ODE/PDE steppers."
    },
    {
      "id": "nuclear-methods",
      "name": "Nuclear methods",
      "blurb": "Fission, decay, neutronics concepts, fuel thermal models."
    },
    {
      "id": "computational-workflow",
      "name": "Computational workflow",
      "blurb": "Coding, units, testing, tool schemas, harness dispatch."
    }
  ],
  "topics": [
    {
      "id": "ac-phasors",
      "title": "AC phasors",
      "domain": "Electrical",
      "methodologies": [
        "circuit-analysis"
      ],
      "equations": [],
      "status": "stub",
      "path": null
    },
    {
      "id": "affinity-laws",
      "title": "Pump affinity laws",
      "domain": "Mechanical",
      "methodologies": [
        "dimensional-analysis"
      ],
      "equations": [],
      "status": "stub",
      "path": null
    },
    {
      "id": "algebra-essentials",
      "title": "Algebra essentials",
      "domain": "Mathematics",
      "methodologies": [
        "calculus-foundations"
      ],
      "equations": [],
      "status": "outline",
      "path": "articles/algebra-essentials.html"
    },
    {
      "id": "atomic-nucleus",
      "title": "The atomic nucleus",
      "domain": "Nuclear",
      "methodologies": [
        "nuclear-methods"
      ],
      "equations": [],
      "status": "stub",
      "path": null
    },
    {
      "id": "bernoulli",
      "title": "Bernoulli equation",
      "domain": "Mechanical",
      "methodologies": [
        "conservation-laws"
      ],
      "equations": [],
      "status": "outline",
      "path": "articles/bernoulli.html"
    },
    {
      "id": "calling-engineering-harness",
      "title": "Calling the engineering harness",
      "domain": "Coding",
      "methodologies": [
        "computational-workflow"
      ],
      "equations": [],
      "status": "stub",
      "path": null
    },
    {
      "id": "capacitors-inductors",
      "title": "Capacitors and inductors",
      "domain": "Electrical",
      "methodologies": [
        "circuit-analysis"
      ],
      "equations": [],
      "status": "stub",
      "path": null
    },
    {
      "id": "charge-current-voltage",
      "title": "Charge, current, and voltage",
      "domain": "Electrical",
      "methodologies": [
        "circuit-analysis"
      ],
      "equations": [],
      "status": "stub",
      "path": null
    },
    {
      "id": "complex-numbers",
      "title": "Complex numbers",
      "domain": "Mathematics",
      "methodologies": [
        "calculus-foundations"
      ],
      "equations": [],
      "status": "outline",
      "path": "articles/complex-numbers.html"
    },
    {
      "id": "compressible-flow-intro",
      "title": "Introduction to compressible flow",
      "domain": "Mechanical",
      "methodologies": [
        "continuum-fields",
        "transport-phenomena"
      ],
      "equations": [],
      "status": "stub",
      "path": null
    },
    {
      "id": "continuity-equation",
      "title": "Continuity equation",
      "domain": "Mechanical",
      "methodologies": [
        "conservation-laws"
      ],
      "equations": [],
      "status": "stub",
      "path": null
    },
    {
      "id": "continuum-and-properties",
      "title": "Continuum hypothesis & fluid properties",
      "domain": "Mechanical",
      "methodologies": [
        "continuum-fields",
        "transport-phenomena"
      ],
      "equations": [],
      "status": "stub",
      "path": null
    },
    {
      "id": "convection-intro",
      "title": "Introduction to convection",
      "domain": "Chemical",
      "methodologies": [
        "continuum-fields",
        "transport-phenomena"
      ],
      "equations": [],
      "status": "stub",
      "path": null
    },
    {
      "id": "criticality-intro",
      "title": "Criticality (intro)",
      "domain": "Nuclear",
      "methodologies": [
        "nuclear-methods"
      ],
      "equations": [],
      "status": "stub",
      "path": null
    },
    {
      "id": "darcy-weisbach",
      "title": "Darcy–Weisbach equation",
      "domain": "Mechanical",
      "methodologies": [
        "dimensionless-correlations",
        "transport-phenomena"
      ],
      "equations": [
        "eq.fluids.darcy_weisbach_pressure"
      ],
      "status": "outline",
      "path": "articles/darcy-weisbach.html"
    },
    {
      "id": "decay-heat-intro",
      "title": "Decay heat (intro)",
      "domain": "Nuclear",
      "methodologies": [
        "lumped-dynamics"
      ],
      "equations": [],
      "status": "stub",
      "path": null
    },
    {
      "id": "derivatives",
      "title": "Derivatives (differentiation)",
      "domain": "Mathematics",
      "methodologies": [
        "calculus-foundations"
      ],
      "equations": [
        "eq.math.derivative_limit"
      ],
      "status": "outline",
      "path": "articles/derivatives.html"
    },
    {
      "id": "dimensional-analysis",
      "title": "Dimensional analysis & Buckingham Π",
      "domain": "Mathematics",
      "methodologies": [
        "dimensional-analysis"
      ],
      "equations": [],
      "status": "stub",
      "path": null
    },
    {
      "id": "effectiveness-ntu",
      "title": "Effectiveness–NTU method",
      "domain": "Chemical",
      "methodologies": [
        "transport-phenomena"
      ],
      "equations": [],
      "status": "stub",
      "path": null
    },
    {
      "id": "eigenvalues-eigenvectors",
      "title": "Eigenvalues and eigenvectors",
      "domain": "Mathematics",
      "methodologies": [
        "linear-algebra-methods"
      ],
      "equations": [
        "eq.math.eigen_equation"
      ],
      "status": "outline",
      "path": "articles/eigenvalues-eigenvectors.html"
    },
    {
      "id": "electrical-power",
      "title": "Electrical power and energy",
      "domain": "Electrical",
      "methodologies": [
        "circuit-analysis"
      ],
      "equations": [],
      "status": "stub",
      "path": null
    },
    {
      "id": "energy-balances-process",
      "title": "Process energy balances",
      "domain": "Chemical",
      "methodologies": [
        "conservation-laws"
      ],
      "equations": [],
      "status": "stub",
      "path": null
    },
    {
      "id": "fick-diffusion",
      "title": "Fick’s laws of diffusion",
      "domain": "Chemical",
      "methodologies": [
        "continuum-fields",
        "transport-phenomena"
      ],
      "equations": [],
      "status": "stub",
      "path": null
    },
    {
      "id": "first-law-thermo",
      "title": "First law of thermodynamics",
      "domain": "Mechanical",
      "methodologies": [
        "conservation-laws"
      ],
      "equations": [],
      "status": "stub",
      "path": null
    },
    {
      "id": "fission-basics",
      "title": "Nuclear fission basics",
      "domain": "Nuclear",
      "methodologies": [
        "nuclear-methods"
      ],
      "equations": [],
      "status": "stub",
      "path": null
    },
    {
      "id": "fourier-conduction",
      "title": "Fourier’s law of conduction",
      "domain": "Chemical",
      "methodologies": [
        "continuum-fields",
        "transport-phenomena",
        "constitutive-relations"
      ],
      "equations": [
        "eq.heat.fourier_law"
      ],
      "status": "outline",
      "path": "articles/fourier-conduction.html"
    },
    {
      "id": "fourier-series",
      "title": "Fourier series",
      "domain": "Mathematics",
      "methodologies": [
        "calculus-foundations"
      ],
      "equations": [],
      "status": "stub",
      "path": null
    },
    {
      "id": "friction-factor",
      "title": "Pipe friction factor",
      "domain": "Mechanical",
      "methodologies": [
        "dimensionless-correlations"
      ],
      "equations": [],
      "status": "stub",
      "path": null
    },
    {
      "id": "fuel-rod-conduction",
      "title": "Nuclear fuel-rod temperatures",
      "domain": "Nuclear",
      "methodologies": [
        "nuclear-methods"
      ],
      "equations": [],
      "status": "outline",
      "path": "articles/fuel-rod-conduction.html"
    },
    {
      "id": "functions-graphs",
      "title": "Functions and graphs",
      "domain": "Mathematics",
      "methodologies": [
        "calculus-foundations"
      ],
      "equations": [],
      "status": "outline",
      "path": "articles/functions-graphs.html"
    },
    {
      "id": "git-basics",
      "title": "Git basics",
      "domain": "Coding",
      "methodologies": [
        "computational-workflow"
      ],
      "equations": [],
      "status": "stub",
      "path": null
    },
    {
      "id": "heat-exchangers-lmtd",
      "title": "Heat exchangers — LMTD",
      "domain": "Chemical",
      "methodologies": [
        "transport-phenomena"
      ],
      "equations": [],
      "status": "stub",
      "path": null
    },
    {
      "id": "hydrostatics",
      "title": "Hydrostatics",
      "domain": "Mechanical",
      "methodologies": [
        "transport-phenomena"
      ],
      "equations": [],
      "status": "stub",
      "path": null
    },
    {
      "id": "ideal-gas",
      "title": "Ideal gas model",
      "domain": "Mechanical",
      "methodologies": [
        "constitutive-relations"
      ],
      "equations": [],
      "status": "stub",
      "path": null
    },
    {
      "id": "impedance",
      "title": "Impedance",
      "domain": "Electrical",
      "methodologies": [
        "circuit-analysis"
      ],
      "equations": [],
      "status": "stub",
      "path": null
    },
    {
      "id": "integrals",
      "title": "Integrals (integration)",
      "domain": "Mathematics",
      "methodologies": [
        "calculus-foundations"
      ],
      "equations": [
        "eq.math.fundamental_theorem_calculus"
      ],
      "status": "outline",
      "path": "articles/integrals.html"
    },
    {
      "id": "json-tool-schemas",
      "title": "JSON tool schemas",
      "domain": "Coding",
      "methodologies": [
        "computational-workflow"
      ],
      "equations": [],
      "status": "stub",
      "path": null
    },
    {
      "id": "jupyter-notebooks",
      "title": "Jupyter notebooks",
      "domain": "Coding",
      "methodologies": [
        "computational-workflow"
      ],
      "equations": [],
      "status": "stub",
      "path": null
    },
    {
      "id": "kirchhoff-laws",
      "title": "Kirchhoff’s laws",
      "domain": "Electrical",
      "methodologies": [
        "circuit-analysis"
      ],
      "equations": [],
      "status": "stub",
      "path": null
    },
    {
      "id": "limits-continuity",
      "title": "Limits and continuity",
      "domain": "Mathematics",
      "methodologies": [
        "calculus-foundations",
        "conservation-laws"
      ],
      "equations": [],
      "status": "outline",
      "path": "articles/limits-continuity.html"
    },
    {
      "id": "linear-algebra",
      "title": "Matrix algebra",
      "domain": "Mathematics",
      "methodologies": [
        "calculus-foundations",
        "linear-algebra-methods"
      ],
      "equations": [],
      "status": "outline",
      "path": "articles/linear-algebra.html"
    },
    {
      "id": "mass-balances",
      "title": "Mass balances",
      "domain": "Chemical",
      "methodologies": [
        "conservation-laws"
      ],
      "equations": [],
      "status": "stub",
      "path": null
    },
    {
      "id": "matplotlib-plotting",
      "title": "Matplotlib plotting",
      "domain": "Coding",
      "methodologies": [
        "computational-workflow"
      ],
      "equations": [],
      "status": "stub",
      "path": null
    },
    {
      "id": "minor-losses",
      "title": "Minor losses",
      "domain": "Mechanical",
      "methodologies": [
        "dimensionless-correlations"
      ],
      "equations": [],
      "status": "stub",
      "path": null
    },
    {
      "id": "multivariable-calculus",
      "title": "Multivariable calculus",
      "domain": "Mathematics",
      "methodologies": [
        "calculus-foundations"
      ],
      "equations": [],
      "status": "outline",
      "path": "articles/multivariable-calculus.html"
    },
    {
      "id": "neutron-moderation",
      "title": "Neutron moderation (intro)",
      "domain": "Nuclear",
      "methodologies": [
        "nuclear-methods"
      ],
      "equations": [],
      "status": "stub",
      "path": null
    },
    {
      "id": "numerical-methods",
      "title": "Numerical methods",
      "domain": "Mathematics",
      "methodologies": [
        "numerical-approximation"
      ],
      "equations": [],
      "status": "outline",
      "path": "articles/numerical-methods.html"
    },
    {
      "id": "numpy-arrays",
      "title": "NumPy arrays",
      "domain": "Coding",
      "methodologies": [
        "linear-algebra-methods"
      ],
      "equations": [],
      "status": "stub",
      "path": null
    },
    {
      "id": "nusselt-correlations",
      "title": "Nusselt-number correlations",
      "domain": "Chemical",
      "methodologies": [
        "dimensional-analysis",
        "dimensionless-correlations"
      ],
      "equations": [],
      "status": "stub",
      "path": null
    },
    {
      "id": "ohms-law",
      "title": "Ohm’s law",
      "domain": "Electrical",
      "methodologies": [
        "constitutive-relations"
      ],
      "equations": [
        "eq.elec.ohms_law"
      ],
      "status": "outline",
      "path": "articles/ohms-law.html"
    },
    {
      "id": "ordinary-differential-equations",
      "title": "Ordinary differential equations",
      "domain": "Mathematics",
      "methodologies": [
        "lumped-dynamics"
      ],
      "equations": [
        "eq.math.separable_ode",
        "eq.math.linear_first_order_ode"
      ],
      "status": "outline",
      "path": "articles/ordinary-differential-equations.html"
    },
    {
      "id": "pde-intro",
      "title": "Introduction to PDEs",
      "domain": "Mathematics",
      "methodologies": [
        "lumped-dynamics"
      ],
      "equations": [],
      "status": "stub",
      "path": null
    },
    {
      "id": "pint-units",
      "title": "Unit-safe quantities with Pint",
      "domain": "Coding",
      "methodologies": [
        "property-models",
        "computational-workflow"
      ],
      "equations": [],
      "status": "stub",
      "path": null
    },
    {
      "id": "probability-statistics",
      "title": "Probability and statistics",
      "domain": "Mathematics",
      "methodologies": [
        "calculus-foundations"
      ],
      "equations": [],
      "status": "stub",
      "path": null
    },
    {
      "id": "pump-curves",
      "title": "Pump curves & operating point",
      "domain": "Mechanical",
      "methodologies": [
        "dimensionless-correlations",
        "transport-phenomena"
      ],
      "equations": [],
      "status": "stub",
      "path": null
    },
    {
      "id": "python-basics",
      "title": "Python basics",
      "domain": "Coding",
      "methodologies": [
        "computational-workflow"
      ],
      "equations": [],
      "status": "stub",
      "path": null
    },
    {
      "id": "python-functions-modules",
      "title": "Functions and modules",
      "domain": "Coding",
      "methodologies": [
        "calculus-foundations",
        "computational-workflow"
      ],
      "equations": [],
      "status": "stub",
      "path": null
    },
    {
      "id": "radiation-intro",
      "title": "Thermal radiation basics",
      "domain": "Chemical",
      "methodologies": [
        "continuum-fields",
        "transport-phenomena"
      ],
      "equations": [],
      "status": "stub",
      "path": null
    },
    {
      "id": "radioactivity-decay",
      "title": "Radioactivity and decay",
      "domain": "Nuclear",
      "methodologies": [
        "lumped-dynamics"
      ],
      "equations": [],
      "status": "stub",
      "path": null
    },
    {
      "id": "rankine-cycle",
      "title": "Rankine cycle",
      "domain": "Mechanical",
      "methodologies": [
        "thermodynamic-cycles"
      ],
      "equations": [],
      "status": "stub",
      "path": null
    },
    {
      "id": "rc-rl-transients",
      "title": "RC and RL transients",
      "domain": "Electrical",
      "methodologies": [
        "lumped-dynamics"
      ],
      "equations": [],
      "status": "stub",
      "path": null
    },
    {
      "id": "reaction-stoichiometry",
      "title": "Reaction stoichiometry",
      "domain": "Chemical",
      "methodologies": [
        "transport-phenomena"
      ],
      "equations": [],
      "status": "stub",
      "path": null
    },
    {
      "id": "reynolds-number",
      "title": "Reynolds number",
      "domain": "Mechanical",
      "methodologies": [
        "dimensional-analysis"
      ],
      "equations": [
        "eq.fluids.reynolds_number_pipe"
      ],
      "status": "outline",
      "path": "articles/reynolds-number.html"
    },
    {
      "id": "second-law-thermo",
      "title": "Second law & entropy",
      "domain": "Mechanical",
      "methodologies": [
        "conservation-laws"
      ],
      "equations": [],
      "status": "stub",
      "path": null
    },
    {
      "id": "series-parallel-resistors",
      "title": "Series and parallel resistors",
      "domain": "Electrical",
      "methodologies": [
        "network-analogy"
      ],
      "equations": [],
      "status": "stub",
      "path": null
    },
    {
      "id": "si-units",
      "title": "SI units and dimensions",
      "domain": "Mathematics",
      "methodologies": [
        "calculus-foundations",
        "dimensional-analysis"
      ],
      "equations": [],
      "status": "stub",
      "path": null
    },
    {
      "id": "steam-tables",
      "title": "Steam tables & real properties",
      "domain": "Mechanical",
      "methodologies": [
        "constitutive-relations",
        "property-models"
      ],
      "equations": [],
      "status": "stub",
      "path": null
    },
    {
      "id": "sympy-symbolic",
      "title": "Symbolic math with SymPy",
      "domain": "Coding",
      "methodologies": [
        "computational-workflow"
      ],
      "equations": [],
      "status": "stub",
      "path": null
    },
    {
      "id": "testing-numerical-code",
      "title": "Testing numerical code",
      "domain": "Coding",
      "methodologies": [
        "numerical-approximation"
      ],
      "equations": [],
      "status": "stub",
      "path": null
    },
    {
      "id": "thermal-resistance",
      "title": "Thermal resistance networks",
      "domain": "Chemical",
      "methodologies": [
        "network-analogy"
      ],
      "equations": [
        "eq.heat.plane_wall_resistance"
      ],
      "status": "outline",
      "path": "articles/thermal-resistance.html"
    },
    {
      "id": "trigonometry",
      "title": "Trigonometry",
      "domain": "Mathematics",
      "methodologies": [
        "calculus-foundations"
      ],
      "equations": [],
      "status": "outline",
      "path": "articles/trigonometry.html"
    },
    {
      "id": "two-phase-boiling-channel",
      "title": "Two-phase flow in heated channels",
      "domain": "Nuclear",
      "methodologies": [
        "nuclear-methods"
      ],
      "equations": [],
      "status": "stub",
      "path": null
    },
    {
      "id": "vector-calculus",
      "title": "Vector calculus",
      "domain": "Mathematics",
      "methodologies": [
        "calculus-foundations"
      ],
      "equations": [],
      "status": "stub",
      "path": null
    }
  ],
  "equations": [
    {
      "id": "eq.elec.ohms_law",
      "name": "Ohm’s law",
      "domain": "Electrical",
      "methodologies": [
        "constitutive-relations",
        "circuit-analysis",
        "network-analogy"
      ],
      "latex": "V = I R",
      "harness_tools": [],
      "related_topics": [
        "ohms-law",
        "thermal-resistance",
        "series-parallel-resistors"
      ]
    },
    {
      "id": "eq.fluids.darcy_weisbach_pressure",
      "name": "Darcy–Weisbach pressure drop",
      "domain": "Mechanical",
      "methodologies": [
        "constitutive-relations",
        "dimensionless-correlations",
        "transport-phenomena"
      ],
      "latex": "\\Delta p = f\\,\\frac{L}{D}\\,\\frac{\\rho V^{2}}{2}",
      "harness_tools": [
        "calculate_pressure_loss"
      ],
      "related_topics": [
        "darcy-weisbach",
        "reynolds-number",
        "friction-factor"
      ]
    },
    {
      "id": "eq.fluids.reynolds_number_pipe",
      "name": "Pipe Reynolds number",
      "domain": "Mechanical",
      "methodologies": [
        "dimensional-analysis",
        "transport-phenomena"
      ],
      "latex": "\\mathrm{Re}_{D} = \\frac{\\rho V D}{\\mu} = \\frac{V D}{\\nu}",
      "harness_tools": [
        "reynolds_number"
      ],
      "related_topics": [
        "reynolds-number",
        "darcy-weisbach",
        "dimensional-analysis"
      ]
    },
    {
      "id": "eq.heat.fourier_law",
      "name": "Fourier’s law of conduction",
      "domain": "Chemical",
      "methodologies": [
        "constitutive-relations",
        "continuum-fields",
        "transport-phenomena"
      ],
      "latex": "\\mathbf{q}'' = -k\\,\\nabla T",
      "harness_tools": [
        "fourier_heat_flux"
      ],
      "related_topics": [
        "fourier-conduction",
        "thermal-resistance",
        "fuel-rod-conduction"
      ]
    },
    {
      "id": "eq.heat.plane_wall_resistance",
      "name": "Plane-wall conduction resistance",
      "domain": "Chemical",
      "methodologies": [
        "constitutive-relations",
        "network-analogy",
        "transport-phenomena"
      ],
      "latex": "R = \\frac{L}{k A},\\quad Q = \\frac{\\Delta T}{R}",
      "harness_tools": [
        "plane_wall_resistance",
        "heat_rate_through_resistance"
      ],
      "related_topics": [
        "thermal-resistance",
        "fourier-conduction",
        "ohms-law"
      ]
    },
    {
      "id": "eq.math.derivative_limit",
      "name": "Derivative as a limit",
      "domain": "Mathematics",
      "methodologies": [
        "calculus-foundations"
      ],
      "latex": "f'(x) = \\lim_{\\Delta x \\to 0} \\frac{f(x+\\Delta x)-f(x)}{\\Delta x}",
      "harness_tools": [],
      "related_topics": [
        "derivatives",
        "limits-continuity"
      ]
    },
    {
      "id": "eq.math.eigen_equation",
      "name": "Eigenvalue equation",
      "domain": "Mathematics",
      "methodologies": [
        "linear-algebra-methods",
        "lumped-dynamics"
      ],
      "latex": "A\\mathbf{v} = \\lambda \\mathbf{v},\\quad \\det(A-\\lambda I)=0",
      "harness_tools": [],
      "related_topics": [
        "eigenvalues-eigenvectors",
        "linear-algebra",
        "ordinary-differential-equations"
      ]
    },
    {
      "id": "eq.math.fundamental_theorem_calculus",
      "name": "Fundamental theorem of calculus",
      "domain": "Mathematics",
      "methodologies": [
        "calculus-foundations"
      ],
      "latex": "\\int_a^b f(x)\\,dx = F(b)-F(a)\\quad (F'=f)",
      "harness_tools": [],
      "related_topics": [
        "integrals",
        "derivatives"
      ]
    },
    {
      "id": "eq.math.linear_first_order_ode",
      "name": "Linear first-order ODE (integrating factor)",
      "domain": "Mathematics",
      "methodologies": [
        "lumped-dynamics"
      ],
      "latex": "y' + P(x)y = Q(x),\\quad \\mu = e^{\\int P\\,dx},\\quad (\\mu y)' = \\mu Q",
      "harness_tools": [],
      "related_topics": [
        "ordinary-differential-equations"
      ]
    },
    {
      "id": "eq.math.separable_ode",
      "name": "Separable first-order ODE",
      "domain": "Mathematics",
      "methodologies": [
        "lumped-dynamics"
      ],
      "latex": "\\frac{dy}{dx} = g(x) h(y) \\quad\\Rightarrow\\quad \\int \\frac{dy}{h(y)} = \\int g(x)\\,dx",
      "harness_tools": [],
      "related_topics": [
        "ordinary-differential-equations"
      ]
    }
  ],
  "topic_matrix": {
    "Electrical": {
      "circuit-analysis": 6,
      "constitutive-relations": 1,
      "lumped-dynamics": 1,
      "network-analogy": 1
    },
    "Mechanical": {
      "dimensional-analysis": 2,
      "conservation-laws": 4,
      "continuum-fields": 2,
      "transport-phenomena": 5,
      "dimensionless-correlations": 4,
      "constitutive-relations": 2,
      "thermodynamic-cycles": 1,
      "property-models": 1
    },
    "Mathematics": {
      "calculus-foundations": 13,
      "dimensional-analysis": 2,
      "linear-algebra-methods": 2,
      "conservation-laws": 1,
      "numerical-approximation": 1,
      "lumped-dynamics": 2
    },
    "Nuclear": {
      "nuclear-methods": 6,
      "lumped-dynamics": 2
    },
    "Coding": {
      "computational-workflow": 9,
      "linear-algebra-methods": 1,
      "property-models": 1,
      "calculus-foundations": 1,
      "numerical-approximation": 1
    },
    "Chemical": {
      "continuum-fields": 4,
      "transport-phenomena": 7,
      "conservation-laws": 2,
      "constitutive-relations": 1,
      "dimensional-analysis": 1,
      "dimensionless-correlations": 1,
      "network-analogy": 1
    }
  },
  "equation_matrix": {
    "Electrical": {
      "constitutive-relations": 1,
      "circuit-analysis": 1,
      "network-analogy": 1
    },
    "Mechanical": {
      "constitutive-relations": 1,
      "dimensionless-correlations": 1,
      "transport-phenomena": 2,
      "dimensional-analysis": 1
    },
    "Chemical": {
      "constitutive-relations": 2,
      "continuum-fields": 1,
      "transport-phenomena": 2,
      "network-analogy": 1
    },
    "Mathematics": {
      "calculus-foundations": 2,
      "linear-algebra-methods": 1,
      "lumped-dynamics": 3
    }
  }
};
