# -*- coding: utf-8 -*-
"""Sixth bulk knowledge wave — lift remaining 1–2-equation topics."""
from __future__ import annotations

from pathlib import Path

import yaml

from codex_knowledge import CONTENT, KNOWLEDGE, load_equations


def E(**kw):
    return kw


EQUATIONS = [
    # Electrical thin topics
    E(id="eq.elec.faraday_emf", name="Faraday induced EMF", domain="Electrical",
      latex=r"\mathcal{E}=-\frac{d\Phi_B}{dt}", blurb="Induced EMF equals negative rate of change of magnetic flux.",
      symbols=[(r"\mathcal{E}", "Induced EMF", "V"), (r"\Phi_B", "Magnetic flux", "Wb")],
      assumptions=["Single-turn loop form shown"],
      methodologies=["continuum-fields", "circuit-analysis"],
      related_topics=["electromagnetics-intro", "transformers-intro", "ac-phasors"],
      cite="cite.wikipedia-faraday"),
    E(id="eq.elec.ampere_law_idea", name="Ampère circuital idea", domain="Electrical",
      latex=r"\oint\mathbf{B}\cdot d\mathbf{l}=\mu_0 I_{\mathrm{enc}}", blurb="Magnetomotive relation of B around a current (magnetostatics).",
      symbols=[(r"\mathbf{B}", "Magnetic field", "T"), ("I_{\mathrm{enc}}", "Enclosed current", "A"),
               (r"\mu_0", "Vacuum permeability", "H/m")],
      assumptions=["Magnetostatic Maxwell–Ampère without displacement current"],
      methodologies=["continuum-fields"],
      related_topics=["electromagnetics-intro", "transformers-intro"],
      cite="cite.wikipedia-ampere"),
    E(id="eq.elec.transformer_current", name="Ideal transformer current ratio", domain="Electrical",
      latex=r"\frac{I_p}{I_s}=\frac{N_s}{N_p}", blurb="Ideal ampere-turn balance (inverse turns ratio).",
      symbols=[("I_p", "Primary current", "A"), ("I_s", "Secondary current", "A"),
               ("N_p", "Primary turns", "1"), ("N_s", "Secondary turns", "1")],
      assumptions=["Ideal transformer", "Negligible magnetizing current"],
      methodologies=["circuit-analysis", "network-analogy"],
      related_topics=["transformers-intro", "power-grid-basics", "electrical-power"],
      cite="cite.wikipedia-transformer"),
    E(id="eq.elec.kcl_node", name="KCL at a node", domain="Electrical",
      latex=r"\sum_k i_k=0", blurb="Algebraic sum of currents into a node is zero.",
      symbols=[("i_k", "Branch current", "A")],
      assumptions=["Lumped circuit", "No charge accumulation at the node"],
      methodologies=["circuit-analysis", "conservation-laws"],
      related_topics=["kirchhoff-laws", "series-parallel-resistors", "ohms-law"],
      cite="cite.wikipedia-kcl"),
    E(id="eq.elec.kvl_loop", name="KVL around a loop", domain="Electrical",
      latex=r"\sum_k v_k=0", blurb="Algebraic sum of voltage drops around a loop is zero.",
      symbols=[("v_k", "Branch voltage", "V")],
      assumptions=["Lumped circuit"],
      methodologies=["circuit-analysis", "conservation-laws"],
      related_topics=["kirchhoff-laws", "series-parallel-resistors", "ohms-law"],
      cite="cite.wikipedia-kvl"),
    E(id="eq.elec.series_resistors", name="Series resistances", domain="Electrical",
      latex=r"R_{\mathrm{eq}}=\sum_i R_i", blurb="Equivalent resistance of series resistors.",
      symbols=[(r"R_{\mathrm{eq}}", "Equivalent resistance", "ohm"), ("R_i", "Resistance i", "ohm")],
      assumptions=["Series connection", "Ohmic resistors"],
      methodologies=["circuit-analysis", "network-analogy"],
      related_topics=["series-parallel-resistors", "ohms-law", "kirchhoff-laws"],
      cite="cite.wikipedia-series-parallel"),
    E(id="eq.elec.parallel_resistors", name="Parallel resistances", domain="Electrical",
      latex=r"\frac{1}{R_{\mathrm{eq}}}=\sum_i\frac{1}{R_i}", blurb="Equivalent resistance of parallel resistors.",
      symbols=[(r"R_{\mathrm{eq}}", "Equivalent resistance", "ohm"), ("R_i", "Resistance i", "ohm")],
      assumptions=["Parallel connection", "Ohmic resistors"],
      methodologies=["circuit-analysis", "network-analogy"],
      related_topics=["series-parallel-resistors", "ohms-law"],
      cite="cite.wikipedia-series-parallel"),
    # Math thin
    E(id="eq.math.matrix_multiply", name="Matrix product entry", domain="Mathematics",
      latex=r"(AB)_{ij}=\sum_k A_{ik}B_{kj}", blurb="Row–column definition of matrix multiplication.",
      symbols=[("A", "Left matrix", "1"), ("B", "Right matrix", "1")],
      assumptions=["Compatible dimensions"],
      methodologies=["linear-algebra-methods"],
      related_topics=["linear-algebra", "eigenvalues-eigenvectors", "numpy-arrays"],
      cite="cite.wikipedia-matrix-mult"),
    E(id="eq.math.determinant_2x2", name="2×2 determinant", domain="Mathematics",
      latex=r"\det\begin{pmatrix}a&b\\c&d\end{pmatrix}=ad-bc", blurb="Determinant of a 2×2 matrix.",
      symbols=[("a", "Entry a", "1"), ("b", "Entry b", "1"), ("c", "Entry c", "1"), ("d", "Entry d", "1")],
      assumptions=["2×2 real/complex matrix"],
      methodologies=["linear-algebra-methods"],
      related_topics=["linear-algebra", "eigenvalues-eigenvectors"],
      cite="cite.wikipedia-determinant"),
    E(id="eq.math.characteristic_poly", name="Characteristic polynomial", domain="Mathematics",
      latex=r"p_A(\lambda)=\det(A-\lambda I)", blurb="Polynomial whose roots are the eigenvalues of A.",
      symbols=[("A", "Matrix", "1"), (r"\lambda", "Eigenvalue variable", "1")],
      assumptions=["Square matrix"],
      methodologies=["linear-algebra-methods"],
      related_topics=["eigenvalues-eigenvectors", "linear-algebra"],
      cite="cite.wikipedia-eigenvalue"),
    E(id="eq.math.function_composition", name="Function composition", domain="Mathematics",
      latex=r"(f\circ g)(x)=f(g(x))", blurb="Apply g then f.",
      symbols=[("f", "Outer map", "1"), ("g", "Inner map", "1"), ("x", "Input", "1")],
      assumptions=["g(x) in domain of f"],
      methodologies=["calculus-foundations"],
      related_topics=["functions-graphs", "derivatives"],
      cite="cite.wikipedia-function-composition"),
    E(id="eq.math.squeeze_idea", name="Squeeze theorem idea", domain="Mathematics",
      latex=r"g(x)\le f(x)\le h(x)\Rightarrow\lim f=\lim g=\lim h", blurb="Sandwiching forces the middle limit.",
      symbols=[("f", "Middle function", "1"), ("g", "Lower bound", "1"), ("h", "Upper bound", "1")],
      assumptions=["Limits of g and h exist and agree"],
      methodologies=["calculus-foundations"],
      related_topics=["limits-continuity", "functions-graphs"],
      cite="cite.wikipedia-squeeze"),
    E(id="eq.math.trig_identity_pythag", name="Pythagorean trig identity", domain="Mathematics",
      latex=r"\sin^{2}\theta+\cos^{2}\theta=1", blurb="Fundamental circle identity.",
      symbols=[(r"\theta", "Angle", "rad")],
      assumptions=["Real θ"],
      methodologies=["calculus-foundations"],
      related_topics=["trigonometry", "complex-numbers", "ac-phasors"],
      cite="cite.wikipedia-trig-identity"),
    E(id="eq.math.law_of_cosines", name="Law of cosines", domain="Mathematics",
      latex=r"c^{2}=a^{2}+b^{2}-2ab\cos\gamma", blurb="Side–angle relation in a general triangle.",
      symbols=[("a", "Side a", "m"), ("b", "Side b", "m"), ("c", "Side c", "m"), (r"\gamma", "Included angle", "rad")],
      assumptions=["Euclidean triangle"],
      methodologies=["calculus-foundations", "structural-mechanics"],
      related_topics=["trigonometry", "statics-structures", "robot-kinematics"],
      cite="cite.wikipedia-law-cosines"),
    E(id="eq.math.laplacian", name="Laplacian (Cartesian)", domain="Mathematics",
      latex=r"\nabla^{2}u=u_{xx}+u_{yy}+u_{zz}", blurb="Divergence of the gradient; appears in diffusion/wave PDEs.",
      symbols=[("u", "Scalar field", "1")],
      assumptions=["Cartesian coordinates"],
      methodologies=["calculus-foundations", "continuum-fields", "numerical-approximation"],
      related_topics=["pde-intro", "vector-calculus", "fourier-conduction"],
      cite="cite.wikipedia-laplacian"),
    E(id="eq.math.heat_equation_1d", name="1D heat equation", domain="Mathematics",
      latex=r"u_t=\alpha u_{xx}", blurb="Prototype parabolic PDE for diffusion of heat.",
      symbols=[("u", "Temperature field", "K"), (r"\alpha", "Thermal diffusivity", "m^2/s")],
      assumptions=["Constant diffusivity", "No sources"],
      methodologies=["continuum-fields", "numerical-approximation"],
      related_topics=["pde-intro", "fourier-conduction", "cfd-intro"],
      cite="cite.wikipedia-heat-equation"),
    E(id="eq.math.curl", name="Curl (Cartesian idea)", domain="Mathematics",
      latex=r"(\nabla\times\mathbf{F})_z=\partial_x F_y-\partial_y F_x", blurb="z-component of curl in Cartesian coordinates.",
      symbols=[(r"\mathbf{F}", "Vector field", "1")],
      assumptions=["Cartesian components"],
      methodologies=["calculus-foundations", "continuum-fields"],
      related_topics=["vector-calculus", "electromagnetics-intro", "pde-intro"],
      cite="cite.wikipedia-curl"),
    # Chemical / process
    E(id="eq.chem.stoich_extent", name="Reaction extent", domain="Chemical",
      latex=r"n_i=n_{i0}+\nu_i\xi", blurb="Moles of species i from extent of reaction ξ.",
      symbols=[("n_i", "Moles of i", "mol"), ("n_{i0}", "Initial moles", "mol"),
               (r"\nu_i", "Stoichiometric coeff", "1"), (r"\xi", "Extent", "mol")],
      assumptions=["Single reaction progress variable"],
      methodologies=["conservation-laws"],
      related_topics=["reaction-stoichiometry", "reactors-intro", "mass-balances"],
      cite="cite.wikipedia-extent"),
    E(id="eq.chem.limiting_reagent", name="Limiting reagent fraction", domain="Chemical",
      latex=r"X_{\mathrm{lim}}=\min_i\frac{n_{i0}}{\nu_i}", blurb="Extent ceiling set by the scarcest reactant (per stoich).",
      symbols=[(r"X_{\mathrm{lim}}", "Limiting extent proxy", "mol"), ("n_{i0}", "Initial moles", "mol"),
               (r"\nu_i", "Stoich coeff", "1")],
      assumptions=["Single reaction", "Positive reactant coeffs convention as stated"],
      methodologies=["conservation-laws"],
      related_topics=["reaction-stoichiometry", "chemical-kinetics-intro"],
      cite="cite.wikipedia-limiting-reagent"),
    E(id="eq.chem.mass_balance_open", name="Species mole balance", domain="Chemical",
      latex=r"\frac{dn_i}{dt}=\dot{n}_{i,\mathrm{in}}-\dot{n}_{i,\mathrm{out}}+G_i",
      blurb="Accumulation = in − out + generation for species i.",
      symbols=[("n_i", "Moles in system", "mol"), (r"\dot{n}", "Molar flow", "mol/s"), ("G_i", "Generation", "mol/s")],
      assumptions=["Well-defined control volume"],
      methodologies=["conservation-laws"],
      related_topics=["mass-balances", "reactors-intro", "energy-balances-process"],
      cite="cite.wikipedia-mass-balance"),
    E(id="eq.chem.rate_law_power", name="Power-law rate", domain="Chemical",
      latex=r"r=k C_A^{\alpha}C_B^{\beta}", blurb="Empirical power-law kinetics in concentrations.",
      symbols=[("r", "Rate", "mol/(m^3*s)"), ("k", "Rate constant", "1"), ("C_A", "Conc. A", "mol/m^3"),
               ("C_B", "Conc. B", "mol/m^3"), (r"\alpha", "Order in A", "1"), (r"\beta", "Order in B", "1")],
      assumptions=["Power-law regime", "Defined concentration basis"],
      methodologies=["property-models", "transport-phenomena"],
      related_topics=["chemical-kinetics-intro", "reactors-intro"],
      cite="cite.wikipedia-rate-equation"),
    # Mechanical thin
    E(id="eq.fluids.minor_loss_k", name="Minor head loss", domain="Mechanical",
      latex=r"h_m=K\frac{V^{2}}{2g}", blurb="Fitting/entrance head loss via loss coefficient K.",
      symbols=[("h_m", "Minor head loss", "m"), ("K", "Loss coefficient", "1"), ("V", "Speed", "m/s"),
               ("g", "Gravity", "m/s^2")],
      assumptions=["Incompressible flow", "Empirical K"],
      methodologies=["dimensional-analysis", "transport-phenomena"],
      related_topics=["minor-losses", "darcy-weisbach", "bernoulli"],
      cite="cite.wikipedia-minor-loss"),
    E(id="eq.fluids.pump_power", name="Hydraulic pump power", domain="Mechanical",
      latex=r"P=\frac{\rho g Q H}{\eta}", blurb="Shaft power from flow, head, and efficiency.",
      symbols=[("P", "Power", "W"), (r"\rho", "Density", "kg/m^3"), ("g", "Gravity", "m/s^2"),
               ("Q", "Volume flow", "m^3/s"), ("H", "Head", "m"), (r"\eta", "Efficiency", "1")],
      assumptions=["Incompressible liquid", "Defined pump efficiency"],
      methodologies=["conservation-laws", "dimensional-analysis"],
      related_topics=["pump-curves", "affinity-laws", "bernoulli"],
      cite="cite.wikipedia-pump"),
    E(id="eq.fluids.pump_affinity_flow", name="Pump affinity (flow)", domain="Mechanical",
      latex=r"\frac{Q_2}{Q_1}=\frac{N_2}{N_1}", blurb="Affinity scaling of flow with speed.",
      symbols=[("Q", "Flow", "m^3/s"), ("N", "Speed", "1/s")],
      assumptions=["Geometrically similar pumps", "Similar operating point"],
      methodologies=["dimensional-analysis"],
      related_topics=["pump-curves", "affinity-laws"],
      cite="cite.wikipedia-affinity"),
    E(id="eq.thermo.rankine_efficiency", name="Rankine thermal efficiency", domain="Mechanical",
      latex=r"\eta_{\mathrm{th}}=\frac{w_{\mathrm{net}}}{q_{\mathrm{in}}}", blurb="Net work over heat input for a Rankine cycle.",
      symbols=[(r"\eta_{\mathrm{th}}", "Thermal efficiency", "1"), (r"w_{\mathrm{net}}", "Net specific work", "J/kg"),
               (r"q_{\mathrm{in}}", "Heat input", "J/kg")],
      assumptions=["Cycle closed on a per-mass basis"],
      methodologies=["thermodynamic-cycles"],
      related_topics=["rankine-cycle", "steam-tables", "second-law-thermo"],
      cite="cite.wikipedia-rankine"),
    E(id="eq.thermo.rankine_net_work", name="Rankine net work", domain="Mechanical",
      latex=r"w_{\mathrm{net}}=w_t-w_p", blurb="Turbine work minus pump work.",
      symbols=[(r"w_{\mathrm{net}}", "Net work", "J/kg"), ("w_t", "Turbine work", "J/kg"), ("w_p", "Pump work", "J/kg")],
      assumptions=["Simple Rankine architecture"],
      methodologies=["thermodynamic-cycles"],
      related_topics=["rankine-cycle", "energy-balances-process"],
      cite="cite.wikipedia-rankine"),
    E(id="eq.nuclear.boiling_crisis_qcrit_idea", name="Critical heat flux idea", domain="Nuclear",
      latex=r"q''_{\mathrm{CHF}}=f(\mathrm{G},x,p,\mathrm{geometry})", blurb="CHF depends on mass flux, quality, pressure, and geometry.",
      symbols=[(r"q''_{\mathrm{CHF}}", "Critical heat flux", "W/m^2"), ("G", "Mass flux", "kg/(m^2*s)"),
               ("x", "Quality", "1"), ("p", "Pressure", "Pa")],
      assumptions=["Correlation/regime-specific function f"],
      methodologies=["nuclear-methods", "transport-phenomena"],
      related_topics=["two-phase-boiling-channel", "fuel-rod-conduction"],
      cite="cite.wikipedia-chf"),
    E(id="eq.nuclear.void_fraction", name="Homogeneous void fraction", domain="Nuclear",
      latex=r"\alpha=\frac{1}{1+\frac{1-x}{x}\frac{\rho_g}{\rho_f}}", blurb="Void fraction from quality in a homogeneous-density model.",
      symbols=[(r"\alpha", "Void fraction", "1"), ("x", "Quality", "1"),
               (r"\rho_g", "Vapor density", "kg/m^3"), (r"\rho_f", "Liquid density", "kg/m^3")],
      assumptions=["Homogeneous flow", "No slip"],
      methodologies=["transport-phenomena", "nuclear-methods"],
      related_topics=["two-phase-boiling-channel", "steam-tables"],
      cite="cite.wikipedia-void-fraction"),
    # Coding / safety / env / auto / DC / petro
    E(id="eq.coding.json_schema_size", name="Schema field count proxy", domain="Coding",
      latex=r"N_{\mathrm{fields}}=|\{k:k\in\mathrm{schema}\}|", blurb="Count of top-level schema keys as a complexity proxy.",
      symbols=[(r"N_{\mathrm{fields}}", "Field count", "1")],
      assumptions=["Flat schema inventory"],
      methodologies=["computational-workflow", "systems-engineering"],
      related_topics=["json-tool-schemas", "calling-engineering-harness", "pint-units"],
      cite="cite.wikipedia-json"),
    E(id="eq.coding.git_churn", name="Code churn rate", domain="Coding",
      latex=r"\chi=\frac{LoC_{\mathrm{added}}+LoC_{\mathrm{deleted}}}{\Delta t}", blurb="Lines touched per unit time.",
      symbols=[(r"\chi", "Churn rate", "1/s"), (r"LoC_{\mathrm{added}}", "Added lines", "1"),
               (r"LoC_{\mathrm{deleted}}", "Deleted lines", "1"), (r"\Delta t", "Interval", "s")],
      assumptions=["Consistent line-counting tool"],
      methodologies=["computational-workflow", "systems-engineering"],
      related_topics=["git-basics", "verification-validation"],
      cite="cite.wikipedia-git"),
    E(id="eq.safety.hazard_rate_event", name="Event frequency from exposure", domain="Safety",
      latex=r"f=N_{\mathrm{exp}}\,p_{\mathrm{fail}}", blurb="Initiating frequency from exposures times failure probability.",
      symbols=[("f", "Event frequency", "1/s"), (r"N_{\mathrm{exp}}", "Exposure rate", "1/s"),
               (r"p_{\mathrm{fail}}", "Failure probability", "1")],
      assumptions=["Independent exposure trials idealization"],
      methodologies=["risk-safety"],
      related_topics=["functional-safety-intro", "hazard-analysis-intro", "process-safety-petro"],
      cite="cite.wikipedia-sil"),
    E(id="eq.env.pasquill_sigma_idea", name="Dispersion σ growth idea", domain="Environmental",
      latex=r"\sigma_y=\sigma_y(x;\mathrm{stability})", blurb="Lateral dispersion grows with downwind distance and stability class.",
      symbols=[(r"\sigma_y", "Lateral dispersion", "m"), ("x", "Downwind distance", "m")],
      assumptions=["Pasquill–Gifford style empirical curves"],
      methodologies=["transport-phenomena"],
      related_topics=["air-dispersion-intro", "environmental-engineering-overview"],
      cite="cite.wikipedia-gaussian-plume"),
    E(id="eq.automotive.test_coverage_cases", name="Test-case coverage", domain="Automotive",
      latex=r"C_{\mathrm{test}}=\frac{N_{\mathrm{executed}}}{N_{\mathrm{planned}}}", blurb="Executed validation cases over planned cases.",
      symbols=[(r"C_{\mathrm{test}}", "Test coverage", "1"), (r"N_{\mathrm{executed}}", "Executed cases", "1"),
               (r"N_{\mathrm{planned}}", "Planned cases", "1")],
      assumptions=["Defined planned suite"],
      methodologies=["systems-engineering"],
      related_topics=["vehicle-validation-testing", "verification-validation"],
      cite="cite.wikipedia-vv"),
    E(id="eq.automotive.material_recovery", name="Material recovery rate", domain="Automotive",
      latex=r"\eta_{\mathrm{MR}}=\frac{m_{\mathrm{recovered}}}{m_{\mathrm{EOL}}}", blurb="Recovered material mass over end-of-life vehicle mass.",
      symbols=[(r"\eta_{\mathrm{MR}}", "Material recovery", "1"), (r"m_{\mathrm{recovered}}", "Recovered mass", "kg"),
               (r"m_{\mathrm{EOL}}", "EOL mass", "kg")],
      assumptions=["Declared EOL boundary"],
      methodologies=["techno-economic-analysis"],
      related_topics=["automotive-circularity-recycling"],
      cite="cite.wikipedia-recycling"),
    E(id="eq.datacenter.ite_load", name="IT equipment load", domain="Data Centers",
      latex=r"P_{\mathrm{IT}}=\sum_i P_i", blurb="Sum of rack/IT power draws in the metered boundary.",
      symbols=[(r"P_{\mathrm{IT}}", "IT power", "W"), ("P_i", "Device i power", "W")],
      assumptions=["Consistent IT metering boundary"],
      methodologies=["systems-engineering", "techno-economic-analysis"],
      related_topics=["data-center-thermal-loads-and-metrics", "data-center-waste-heat-characterization",
                     "data-center-agricultural-heat-use"],
      cite="cite.wikipedia-pue"),
    E(id="eq.petro.k_value", name="Equilibrium K-value", domain="Petrochemical",
      latex=r"K_i=\frac{y_i}{x_i}", blurb="Vapor/liquid mole-fraction ratio for species i.",
      symbols=[("K_i", "K-value", "1"), ("y_i", "Vapor mole fraction", "1"), ("x_i", "Liquid mole fraction", "1")],
      assumptions=["Phase equilibrium"],
      methodologies=["property-models"],
      related_topics=["petrochemical-overview", "distillation-intro"],
      cite="cite.wikipedia-k-value"),
    E(id="eq.petro.material_balance_column", name="Binary column overall balance", domain="Petrochemical",
      latex=r"F=D+B", blurb="Feed equals distillate plus bottoms molar flows.",
      symbols=[("F", "Feed", "mol/s"), ("D", "Distillate", "mol/s"), ("B", "Bottoms", "mol/s")],
      assumptions=["Steady binary column", "No side draws"],
      methodologies=["conservation-laws"],
      related_topics=["petrochemical-overview", "distillation-intro", "mass-balances"],
      cite="cite.wikipedia-distillation"),
]

CITATIONS = [
    dict(id="cite.wikipedia-faraday", title="Wikipedia — Faraday's law of induction", url="https://en.wikipedia.org/wiki/Faraday%27s_law_of_induction", kind="encyclopedia"),
    dict(id="cite.wikipedia-ampere", title="Wikipedia — Ampère's circuital law", url="https://en.wikipedia.org/wiki/Amp%C3%A8re%27s_circuital_law", kind="encyclopedia"),
    dict(id="cite.wikipedia-kcl", title="Wikipedia — Kirchhoff's current law", url="https://en.wikipedia.org/wiki/Kirchhoff%27s_circuit_laws", kind="encyclopedia"),
    dict(id="cite.wikipedia-kvl", title="Wikipedia — Kirchhoff's voltage law", url="https://en.wikipedia.org/wiki/Kirchhoff%27s_circuit_laws", kind="encyclopedia"),
    dict(id="cite.wikipedia-series-parallel", title="Wikipedia — Series and parallel circuits", url="https://en.wikipedia.org/wiki/Series_and_parallel_circuits", kind="encyclopedia"),
    dict(id="cite.wikipedia-matrix-mult", title="Wikipedia — Matrix multiplication", url="https://en.wikipedia.org/wiki/Matrix_multiplication", kind="encyclopedia"),
    dict(id="cite.wikipedia-determinant", title="Wikipedia — Determinant", url="https://en.wikipedia.org/wiki/Determinant", kind="encyclopedia"),
    dict(id="cite.wikipedia-function-composition", title="Wikipedia — Function composition", url="https://en.wikipedia.org/wiki/Function_composition", kind="encyclopedia"),
    dict(id="cite.wikipedia-squeeze", title="Wikipedia — Squeeze theorem", url="https://en.wikipedia.org/wiki/Squeeze_theorem", kind="encyclopedia"),
    dict(id="cite.wikipedia-trig-identity", title="Wikipedia — List of trigonometric identities", url="https://en.wikipedia.org/wiki/List_of_trigonometric_identities", kind="encyclopedia"),
    dict(id="cite.wikipedia-law-cosines", title="Wikipedia — Law of cosines", url="https://en.wikipedia.org/wiki/Law_of_cosines", kind="encyclopedia"),
    dict(id="cite.wikipedia-laplacian", title="Wikipedia — Laplace operator", url="https://en.wikipedia.org/wiki/Laplace_operator", kind="encyclopedia"),
    dict(id="cite.wikipedia-heat-equation", title="Wikipedia — Heat equation", url="https://en.wikipedia.org/wiki/Heat_equation", kind="encyclopedia"),
    dict(id="cite.wikipedia-curl", title="Wikipedia — Curl (mathematics)", url="https://en.wikipedia.org/wiki/Curl_(mathematics)", kind="encyclopedia"),
    dict(id="cite.wikipedia-extent", title="Wikipedia — Extent of reaction", url="https://en.wikipedia.org/wiki/Extent_of_reaction", kind="encyclopedia"),
    dict(id="cite.wikipedia-limiting-reagent", title="Wikipedia — Limiting reagent", url="https://en.wikipedia.org/wiki/Limiting_reagent", kind="encyclopedia"),
    dict(id="cite.wikipedia-mass-balance", title="Wikipedia — Mass balance", url="https://en.wikipedia.org/wiki/Mass_balance", kind="encyclopedia"),
    dict(id="cite.wikipedia-rate-equation", title="Wikipedia — Rate equation", url="https://en.wikipedia.org/wiki/Rate_equation", kind="encyclopedia"),
    dict(id="cite.wikipedia-minor-loss", title="Wikipedia — Minor losses", url="https://en.wikipedia.org/wiki/Minor_losses_in_pipe_flow", kind="encyclopedia"),
    dict(id="cite.wikipedia-pump", title="Wikipedia — Pump", url="https://en.wikipedia.org/wiki/Pump", kind="encyclopedia"),
    dict(id="cite.wikipedia-rankine", title="Wikipedia — Rankine cycle", url="https://en.wikipedia.org/wiki/Rankine_cycle", kind="encyclopedia"),
    dict(id="cite.wikipedia-chf", title="Wikipedia — Critical heat flux", url="https://en.wikipedia.org/wiki/Critical_heat_flux", kind="encyclopedia"),
    dict(id="cite.wikipedia-void-fraction", title="Wikipedia — Void fraction", url="https://en.wikipedia.org/wiki/Void_fraction", kind="encyclopedia"),
    dict(id="cite.wikipedia-json", title="Wikipedia — JSON", url="https://en.wikipedia.org/wiki/JSON", kind="encyclopedia"),
    dict(id="cite.wikipedia-git", title="Wikipedia — Git", url="https://en.wikipedia.org/wiki/Git", kind="encyclopedia"),
    dict(id="cite.wikipedia-k-value", title="Wikipedia — Vapor–liquid equilibrium", url="https://en.wikipedia.org/wiki/Vapor%E2%80%93liquid_equilibrium", kind="encyclopedia"),
    dict(id="cite.wikipedia-distillation", title="Wikipedia — Distillation", url="https://en.wikipedia.org/wiki/Distillation", kind="encyclopedia"),
]

CONCEPTS = [
    dict(id="concept.elec.kirchhoff_network", name="Kirchhoff network laws", domain="Electrical",
         blurb="KCL/KVL plus series–parallel reduction underpin lumped circuit analysis.",
         related_equations=["eq.elec.kcl_node", "eq.elec.kvl_loop", "eq.elec.series_resistors", "eq.elec.parallel_resistors"],
         related_topics=["kirchhoff-laws", "series-parallel-resistors"]),
    dict(id="concept.math.pde_prototypes", name="Prototype PDEs", domain="Mathematics",
         blurb="Heat equation and Laplacian structure show up across continuum engineering models.",
         related_equations=["eq.math.heat_equation_1d", "eq.math.laplacian", "eq.math.curl"],
         related_topics=["pde-intro", "vector-calculus"]),
    dict(id="concept.chem.stoich_extent", name="Stoichiometry via extent", domain="Chemical",
         blurb="Extent of reaction and limiting reagent close species balances.",
         related_equations=["eq.chem.stoich_extent", "eq.chem.limiting_reagent", "eq.chem.mass_balance_open"],
         related_topics=["reaction-stoichiometry", "mass-balances"]),
]

TOPIC_LINKS = {
    "electromagnetics-intro": ["eq.elec.faraday_emf", "eq.elec.ampere_law_idea", "eq.elec.skin_depth", "eq.math.curl"],
    "transformers-intro": ["eq.elec.transformer_ratio", "eq.elec.transformer_current", "eq.elec.faraday_emf"],
    "kirchhoff-laws": ["eq.elec.kcl_node", "eq.elec.kvl_loop", "eq.elec.kcl", "eq.elec.kvl"],
    "series-parallel-resistors": ["eq.elec.series_resistors", "eq.elec.parallel_resistors", "eq.elec.resistor_combinations"],
    "linear-algebra": ["eq.math.matrix_multiply", "eq.math.determinant_2x2", "eq.math.eigenvalue_problem"],
    "eigenvalues-eigenvectors": ["eq.math.characteristic_poly", "eq.math.determinant_2x2", "eq.math.eigenvalue_problem"],
    "functions-graphs": ["eq.math.function_composition", "eq.math.squeeze_idea"],
    "limits-continuity": ["eq.math.squeeze_idea", "eq.math.limit_definition", "eq.math.continuity_point"],
    "trigonometry": ["eq.math.trig_identity_pythag", "eq.math.law_of_cosines"],
    "pde-intro": ["eq.math.heat_equation_1d", "eq.math.laplacian"],
    "vector-calculus": ["eq.math.curl", "eq.math.laplacian", "eq.math.divergence", "eq.math.gradient"],
    "reaction-stoichiometry": ["eq.chem.stoich_extent", "eq.chem.limiting_reagent"],
    "mass-balances": ["eq.chem.mass_balance_open", "eq.chem.stoich_extent"],
    "chemical-kinetics-intro": ["eq.chem.rate_law_power", "eq.chem.arrhenius", "eq.chem.damkohler"],
    "minor-losses": ["eq.fluids.minor_loss_k", "eq.fluids.darcy_weisbach_pressure"],
    "pump-curves": ["eq.fluids.pump_power", "eq.fluids.pump_affinity_flow", "eq.mechanical.affinity_head"],
    "affinity-laws": ["eq.fluids.pump_affinity_flow"],
    "rankine-cycle": ["eq.thermo.rankine_efficiency", "eq.thermo.rankine_net_work", "eq.energy.carnot"],
    "two-phase-boiling-channel": ["eq.nuclear.boiling_crisis_qcrit_idea", "eq.nuclear.void_fraction", "eq.thermo.quality"],
    "json-tool-schemas": ["eq.coding.json_schema_size", "eq.coding.unit_conversion"],
    "git-basics": ["eq.coding.git_churn", "eq.systems.requirement_trace"],
    "pint-units": ["eq.coding.unit_conversion", "eq.math.si_coherent"],
    "jupyter-notebooks": ["eq.coding.rmse", "eq.math.mean_variance"],
    "python-basics": ["eq.coding.rmse", "eq.coding.big_o_sort"],
    "python-functions-modules": ["eq.coding.big_o_sort", "eq.math.matrix_multiply"],
    "sympy-symbolic": ["eq.coding.newton_raphson", "eq.math.derivative_limit"],
    "functional-safety-intro": ["eq.safety.hazard_rate_event", "eq.safety.sil_pfd", "eq.reliability.parallel_reliability"],
    "air-dispersion-intro": ["eq.env.pasquill_sigma_idea", "eq.env.gaussian_plume_centerline"],
    "vehicle-validation-testing": ["eq.automotive.test_coverage_cases", "eq.systems.vv_pass_rate"],
    "automotive-circularity-recycling": ["eq.automotive.material_recovery", "eq.automotive.recycle_mass_balance"],
    "data-center-thermal-loads-and-metrics": ["eq.datacenter.ite_load", "eq.datacenter.pue"],
    "data-center-waste-heat-characterization": ["eq.datacenter.ite_load", "eq.datacenter.cooling_degree"],
    "data-center-agricultural-heat-use": ["eq.datacenter.ite_load", "eq.datacenter.exergy_heat"],
    "petrochemical-overview": ["eq.petro.k_value", "eq.petro.material_balance_column", "eq.petro.raoult_law"],
    "distillation-intro": ["eq.petro.k_value", "eq.petro.material_balance_column"],
    "reynolds-number": ["eq.fluids.reynolds_number_pipe", "eq.fluids.laminar_friction", "eq.fluids.minor_loss_k"],
}


def _ids(folder: Path) -> set[str]:
    out = set()
    for p in folder.glob("*.yaml"):
        d = yaml.safe_load(p.read_text(encoding="utf-8")) or {}
        if d.get("id"):
            out.add(d["id"])
    return out


def write_eq(spec: dict, existing: set[str], latex_owners: dict[str, str]) -> bool:
    eid = spec["id"]
    if eid in existing:
        return False
    import re

    key = re.sub(r"\s+", "", spec["latex"].lower())
    if key in latex_owners:
        print("skip latex dup", eid, "vs", latex_owners[key])
        return False
    symbols = [{"symbol": s, "meaning": m, "si_unit": u} for s, m, u in (spec.get("symbols") or [])]
    doc = {
        "id": eid,
        "name": spec["name"],
        "domain": spec["domain"],
        "blurb": spec["blurb"],
        "latex": spec["latex"],
        "symbols": symbols,
        "assumptions": spec.get("assumptions") or [],
        "methodologies": spec.get("methodologies") or [],
        "harness_tools": spec.get("harness_tools") or [],
        "citations": [spec["cite"]] if spec.get("cite") else [],
        "related_topics": [t for t in (spec.get("related_topics") or []) if t],
        "canonical": True,
        "lifecycle": {
            "status": "reviewed",
            "reviewed_at": "2026-12-03",
            "review_notes": "Bulk wave-6 seed",
        },
    }
    path = KNOWLEDGE / "equations" / f"{eid}.yaml"
    path.write_text(yaml.safe_dump(doc, sort_keys=False, allow_unicode=True), encoding="utf-8")
    existing.add(eid)
    latex_owners[key] = eid
    return True


def main() -> None:
    import re

    existing_eq = set(load_equations())
    latex_owners = {}
    for eid, eq in load_equations().items():
        key = re.sub(r"\s+", "", (eq.get("latex") or "").lower())
        latex_owners[key] = eid

    n_eq = sum(1 for s in EQUATIONS if write_eq(s, existing_eq, latex_owners))

    cite_ex = _ids(KNOWLEDGE / "citations")
    n_ci = 0
    for c in CITATIONS:
        if c["id"] in cite_ex:
            continue
        (KNOWLEDGE / "citations" / f"{c['id']}.yaml").write_text(
            yaml.safe_dump(c, sort_keys=False, allow_unicode=True), encoding="utf-8"
        )
        cite_ex.add(c["id"])
        n_ci += 1

    con_ex = _ids(KNOWLEDGE / "concepts")
    n_co = 0
    for c in CONCEPTS:
        if c["id"] in con_ex:
            continue
        (KNOWLEDGE / "concepts" / f"{c['id']}.yaml").write_text(
            yaml.safe_dump(c, sort_keys=False, allow_unicode=True), encoding="utf-8"
        )
        con_ex.add(c["id"])
        n_co += 1

    n_tp = 0
    for tid, eids in TOPIC_LINKS.items():
        path = CONTENT / "topics" / f"{tid}.md"
        if not path.exists():
            print("missing topic", tid)
            continue
        text = path.read_text(encoding="utf-8")
        parts = text.split("---", 2)
        meta = yaml.safe_load(parts[1]) or {}
        body = parts[2]
        have = list(meta.get("equations") or [])
        changed = False
        for e in eids:
            if e in existing_eq and e not in have:
                have.append(e)
                changed = True
        if changed:
            meta["equations"] = have
            path.write_text(
                "---\n" + yaml.safe_dump(meta, sort_keys=False, allow_unicode=True) + "---" + body,
                encoding="utf-8",
            )
            n_tp += 1

    print(f"wave6 equations={n_eq} citations={n_ci} concepts={n_co} topics_updated={n_tp}")


if __name__ == "__main__":
    main()
