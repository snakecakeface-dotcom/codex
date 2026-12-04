# -*- coding: utf-8 -*-
"""Fourth bulk knowledge wave — fill remaining 1–2-eq topics + more depth."""
from __future__ import annotations

from pathlib import Path

import yaml

from codex_knowledge import CONTENT, KNOWLEDGE, load_equations


def E(**kw):
    return kw


EQUATIONS = [
    # --- Math sparse topics ---
    E(id="eq.math.definite_integral", name="Definite integral (FTC idea)", domain="Mathematics",
      latex=r"\int_{a}^{b}f(x)\,dx=F(b)-F(a)", blurb="Net accumulation equals antiderivative difference.",
      symbols=[("a", "Lower limit", "1"), ("b", "Upper limit", "1"), ("F", "Antiderivative", "1")],
      assumptions=["F'=f on [a,b]"],
      methodologies=["calculus-foundations"],
      related_topics=["integrals", "derivatives", "multivariable-calculus"],
      cite="cite.wikipedia-integral"),
    E(id="eq.math.average_value", name="Average value of a function", domain="Mathematics",
      latex=r"f_{\mathrm{avg}}=\frac{1}{b-a}\int_{a}^{b}f(x)\,dx", blurb="Mean value of f over [a,b].",
      symbols=[("a", "Lower limit", "1"), ("b", "Upper limit", "1")],
      assumptions=["Integrable f"],
      methodologies=["calculus-foundations"],
      related_topics=["integrals", "probability-statistics"],
      cite="cite.wikipedia-integral"),
    E(id="eq.math.partial_derivative", name="Partial derivative", domain="Mathematics",
      latex=r"f_x=\frac{\partial f}{\partial x}", blurb="Rate of change of multivariable f holding other variables fixed.",
      symbols=[("f", "Scalar field", "1"), ("x", "Independent variable", "1")],
      assumptions=["Differentiable neighborhood"],
      methodologies=["calculus-foundations"],
      related_topics=["multivariable-calculus", "derivatives"],
      cite="cite.wikipedia-partial"),
    E(id="eq.math.gradient", name="Gradient", domain="Mathematics",
      latex=r"\nabla f=\left(\frac{\partial f}{\partial x},\frac{\partial f}{\partial y},\frac{\partial f}{\partial z}\right)",
      blurb="Vector of partial derivatives; direction of steepest ascent.",
      symbols=[("f", "Scalar field", "1")],
      assumptions=["Cartesian coordinates shown"],
      methodologies=["calculus-foundations", "continuum-fields"],
      related_topics=["multivariable-calculus", "fourier-conduction"],
      cite="cite.wikipedia-gradient"),
    E(id="eq.math.divergence", name="Divergence", domain="Mathematics",
      latex=r"\nabla\cdot\mathbf{F}=\frac{\partial F_x}{\partial x}+\frac{\partial F_y}{\partial y}+\frac{\partial F_z}{\partial z}",
      blurb="Net outward flux density of a vector field.",
      symbols=[(r"\mathbf{F}", "Vector field", "1")],
      assumptions=["Cartesian form"],
      methodologies=["calculus-foundations", "continuum-fields", "conservation-laws"],
      related_topics=["multivariable-calculus", "continuity-equation"],
      cite="cite.wikipedia-divergence"),
    E(id="eq.math.mean_variance", name="Sample mean", domain="Mathematics",
      latex=r"\bar{x}=\frac{1}{n}\sum_{i=1}^{n}x_i", blurb="Arithmetic mean of n samples.",
      symbols=[(r"\bar{x}", "Sample mean", "1"), ("n", "Sample size", "1"), ("x_i", "Observation", "1")],
      assumptions=["Finite sample"],
      methodologies=["numerical-approximation"],
      related_topics=["probability-statistics", "process-capability"],
      cite="cite.wikipedia-mean"),
    E(id="eq.math.sample_variance", name="Sample variance", domain="Mathematics",
      latex=r"s^{2}=\frac{1}{n-1}\sum_{i=1}^{n}(x_i-\bar{x})^{2}", blurb="Unbiased sample variance estimator.",
      symbols=[("s", "Sample std-dev", "1"), ("n", "Sample size", "1")],
      assumptions=["n>1"],
      methodologies=["numerical-approximation", "reliability-methods"],
      related_topics=["probability-statistics", "process-capability", "automotive-manufacturing-quality"],
      cite="cite.wikipedia-variance"),
    E(id="eq.math.normal_pdf", name="Normal PDF", domain="Mathematics",
      latex=r"f(x)=\frac{1}{\sigma\sqrt{2\pi}}\exp\!\left(-\frac{(x-\mu)^{2}}{2\sigma^{2}}\right)",
      blurb="Gaussian probability density.",
      symbols=[(r"\mu", "Mean", "1"), (r"\sigma", "Std-dev", "1")],
      assumptions=["Continuous real support"],
      methodologies=["numerical-approximation", "reliability-methods"],
      related_topics=["probability-statistics", "failure-distributions"],
      cite="cite.wikipedia-normal"),
    E(id="eq.math.si_coherent", name="SI coherent derived unit idea", domain="Mathematics",
      latex=r"[Q]=\prod_i\mathrm{B}_i^{e_i}", blurb="Coherent derived quantity as product of base-unit powers.",
      symbols=[("Q", "Quantity", "1"), ("B_i", "Base unit", "1"), ("e_i", "Exponent", "1")],
      assumptions=["SI coherent unit system"],
      methodologies=["dimensional-analysis", "computational-workflow"],
      related_topics=["si-units", "dimensional-analysis", "pint-units"],
      cite="cite.nist-si"),
    # --- Mechanical / thermo / fluids sparse ---
    E(id="eq.mechanical.affinity_head", name="Pump affinity (head)", domain="Mechanical",
      latex=r"\frac{H_2}{H_1}=\left(\frac{N_2}{N_1}\right)^{2}", blurb="Affinity scaling of head with speed (geom. similar).",
      symbols=[("H", "Head", "m"), ("N", "Rotational speed", "1/s")],
      assumptions=["Dynamically similar incompressible turbomachine"],
      methodologies=["dimensional-analysis"],
      related_topics=["affinity-laws"],
      cite="cite.wikipedia-affinity"),
    E(id="eq.mechanical.affinity_power", name="Pump affinity (power)", domain="Mechanical",
      latex=r"\frac{P_2}{P_1}=\left(\frac{N_2}{N_1}\right)^{3}", blurb="Affinity scaling of power with speed.",
      symbols=[("P", "Power", "W"), ("N", "Rotational speed", "1/s")],
      assumptions=["Same fluid density", "Similar operating point"],
      methodologies=["dimensional-analysis"],
      related_topics=["affinity-laws"],
      cite="cite.wikipedia-affinity"),
    E(id="eq.mech.density_def", name="Density", domain="Mechanical",
      latex=r"\rho=\frac{m}{V}", blurb="Mass per unit volume.",
      symbols=[(r"\rho", "Density", "kg/m^3"), ("m", "Mass", "kg"), ("V", "Volume", "m^3")],
      assumptions=["Homogeneous sample"],
      methodologies=["constitutive-relations", "conservation-laws"],
      related_topics=["continuum-and-properties", "si-units"],
      cite="cite.nist-si"),
    E(id="eq.mech.pressure_def", name="Pressure", domain="Mechanical",
      latex=r"p=\frac{F}{A}", blurb="Normal force per unit area.",
      symbols=[("p", "Pressure", "Pa"), ("F", "Normal force", "N"), ("A", "Area", "m^2")],
      assumptions=["Uniform pressure over A"],
      methodologies=["conservation-laws", "continuum-fields"],
      related_topics=["continuum-and-properties", "hydrostatics"],
      cite="cite.nist-si"),
    E(id="eq.fluids.friction_factor_darcy", name="Darcy friction head loss", domain="Mechanical",
      latex=r"h_f=f\frac{L}{D}\frac{V^{2}}{2g}", blurb="Head loss form of the Darcy–Weisbach equation.",
      symbols=[("h_f", "Friction head loss", "m"), ("f", "Darcy friction factor", "1"),
               ("L", "Length", "m"), ("D", "Diameter", "m"), ("V", "Speed", "m/s"), ("g", "Gravity", "m/s^2")],
      assumptions=["Incompressible duct flow"],
      methodologies=["dimensional-analysis", "transport-phenomena"],
      related_topics=["darcy-weisbach", "reynolds-number", "open-channel-flow"],
      cite="cite.wikipedia-darcy"),
    E(id="eq.thermo.carnot_efficiency", name="Carnot efficiency", domain="Mechanical",
      latex=r"\eta_C=1-\frac{T_C}{T_H}", blurb="Maximum efficiency of a heat engine between two reservoirs.",
      symbols=[(r"\eta_C", "Carnot efficiency", "1"), ("T_C", "Cold reservoir", "K"), ("T_H", "Hot reservoir", "K")],
      assumptions=["Reversible cycle", "Absolute temperatures"],
      methodologies=["thermodynamic-cycles"],
      related_topics=["second-law-thermo", "energy-balances-process", "renewables-storage-intro"],
      cite="cite.wikipedia-carnot"),
    E(id="eq.thermo.entropy_balance_idea", name="Entropy production inequality", domain="Mechanical",
      latex=r"\dot{S}_{\mathrm{gen}}\ge 0", blurb="Second-law statement: entropy generation is nonnegative.",
      symbols=[(r"\dot{S}_{\mathrm{gen}}", "Entropy generation rate", "W/K")],
      assumptions=["Isolated or properly bookkept open system"],
      methodologies=["thermodynamic-cycles", "conservation-laws"],
      related_topics=["second-law-thermo", "energy-balances-process"],
      cite="cite.wikipedia-entropy"),
    E(id="eq.thermo.enthalpy_def", name="Enthalpy definition", domain="Mechanical",
      latex=r"H=U+pV", blurb="Internal energy plus pressure–volume product.",
      symbols=[("H", "Enthalpy", "J"), ("U", "Internal energy", "J"), ("p", "Pressure", "Pa"), ("V", "Volume", "m^3")],
      assumptions=["Equilibrium state property"],
      methodologies=["property-models", "thermodynamic-cycles"],
      related_topics=["steam-tables", "energy-balances-process", "ideal-gas"],
      cite="cite.wikipedia-enthalpy"),
    E(id="eq.thermo.quality", name="Vapor quality", domain="Mechanical",
      latex=r"x=\frac{m_g}{m_f+m_g}", blurb="Mass fraction of vapor in a saturated mixture.",
      symbols=[("x", "Quality", "1"), ("m_g", "Vapor mass", "kg"), ("m_f", "Liquid mass", "kg")],
      assumptions=["Saturated two-phase mixture"],
      methodologies=["property-models"],
      related_topics=["steam-tables", "two-phase-boiling-channel"],
      cite="cite.wikipedia-vapor-quality"),
    E(id="eq.thermo.clapeyron_slope", name="Clapeyron saturation slope", domain="Mechanical",
      latex=r"\frac{dp}{dT}=\frac{\Delta h}{T\Delta v}", blurb="Slope of the coexistence curve.",
      symbols=[("p", "Pressure", "Pa"), ("T", "Temperature", "K"), (r"\Delta h", "Latent enthalpy", "J/kg"),
               (r"\Delta v", "Specific volume jump", "m^3/kg")],
      assumptions=["Two-phase equilibrium"],
      methodologies=["property-models", "thermodynamic-cycles"],
      related_topics=["steam-tables", "second-law-thermo"],
      cite="cite.wikipedia-clapeyron"),
    # --- Heat / radiation / thermal resistance ---
    E(id="eq.heat.stefan_boltzmann", name="Stefan–Boltzmann law", domain="Chemical",
      latex=r"E_b=\sigma T^{4}", blurb="Blackbody emissive power.",
      symbols=[("E_b", "Emissive power", "W/m^2"), (r"\sigma", "Stefan–Boltzmann constant", "W/(m^2*K^4)"),
               ("T", "Temperature", "K")],
      assumptions=["Blackbody"],
      methodologies=["transport-phenomena", "constitutive-relations"],
      related_topics=["radiation-intro", "thermal-resistance"],
      cite="cite.wikipedia-stefan-boltzmann"),
    E(id="eq.heat.gray_body", name="Gray-body emission", domain="Chemical",
      latex=r"E=\varepsilon\sigma T^{4}", blurb="Emissive power with emissivity ε.",
      symbols=[("E", "Emissive power", "W/m^2"), (r"\varepsilon", "Emissivity", "1"),
               (r"\sigma", "Stefan–Boltzmann constant", "W/(m^2*K^4)"), ("T", "Temperature", "K")],
      assumptions=["Gray, diffuse surface idealization"],
      methodologies=["transport-phenomena"],
      related_topics=["radiation-intro"],
      cite="cite.wikipedia-emissivity"),
    E(id="eq.heat.conduction_resistance", name="Plane-wall conduction resistance", domain="Chemical",
      latex=r"R_{\mathrm{cond}}=\frac{L}{kA}", blurb="Thermal resistance of a plane wall.",
      symbols=[(r"R_{\mathrm{cond}}", "Conduction resistance", "K/W"), ("L", "Thickness", "m"),
               ("k", "Conductivity", "W/(m*K)"), ("A", "Area", "m^2")],
      assumptions=["1D steady conduction", "Constant k"],
      methodologies=["network-analogy", "transport-phenomena"],
      related_topics=["thermal-resistance", "fourier-conduction"],
      cite="cite.wikipedia-thermal-resistance"),
    E(id="eq.heat.convection_resistance", name="Convection resistance", domain="Chemical",
      latex=r"R_{\mathrm{conv}}=\frac{1}{hA}", blurb="Surface convection thermal resistance.",
      symbols=[(r"R_{\mathrm{conv}}", "Convection resistance", "K/W"), ("h", "HTC", "W/(m^2*K)"), ("A", "Area", "m^2")],
      assumptions=["Newton cooling linearization"],
      methodologies=["network-analogy", "transport-phenomena"],
      related_topics=["thermal-resistance", "convection-intro"],
      cite="cite.wikipedia-thermal-resistance"),
    E(id="eq.thermo.steady_flow_energy", name="Steady-flow energy (simplified)", domain="Chemical",
      latex=r"\dot{Q}-\dot{W}=\dot{m}\big(\Delta h+\tfrac{1}{2}\Delta V^{2}+g\Delta z\big)",
      blurb="Open-system energy balance for a single stream (SFEE).",
      symbols=[(r"\dot{Q}", "Heat rate", "W"), (r"\dot{W}", "Power", "W"), (r"\dot{m}", "Mass flow", "kg/s"),
               ("h", "Specific enthalpy", "J/kg")],
      assumptions=["Steady single inlet/outlet", "Neglected shaft KE as noted"],
      methodologies=["conservation-laws", "thermodynamic-cycles"],
      related_topics=["energy-balances-process", "steam-tables"],
      cite="cite.wikipedia-first-law"),
    # --- Electrical sparse ---
    E(id="eq.elec.conductance", name="Conductance", domain="Electrical",
      latex=r"G=\frac{1}{R}=\frac{I}{V}", blurb="Reciprocal of resistance; current per volt.",
      symbols=[("G", "Conductance", "S"), ("R", "Resistance", "ohm"), ("I", "Current", "A"), ("V", "Voltage", "V")],
      assumptions=["Ohmic device"],
      methodologies=["circuit-analysis", "constitutive-relations"],
      related_topics=["ohms-law", "charge-current-voltage"],
      cite="cite.wikipedia-ohm"),
    E(id="eq.elec.resistivity", name="Resistance from resistivity", domain="Electrical",
      latex=r"R=\rho\frac{L}{A}", blurb="Ohmic resistance of a uniform conductor.",
      symbols=[("R", "Resistance", "ohm"), (r"\rho", "Resistivity", "ohm*m"), ("L", "Length", "m"), ("A", "Area", "m^2")],
      assumptions=["Uniform cross-section", "Isotropic material"],
      methodologies=["constitutive-relations", "circuit-analysis"],
      related_topics=["ohms-law", "charge-current-voltage"],
      cite="cite.wikipedia-resistivity"),
    E(id="eq.elec.power_vi", name="Instantaneous electric power", domain="Electrical",
      latex=r"p=vi", blurb="Instantaneous power as voltage times current.",
      symbols=[("p", "Power", "W"), ("v", "Voltage", "V"), ("i", "Current", "A")],
      assumptions=["Lumped port variables"],
      methodologies=["circuit-analysis", "conservation-laws"],
      related_topics=["ohms-law", "electrical-power", "charge-current-voltage"],
      cite="cite.wikipedia-electric-power"),
    # --- Aerospace ---
    E(id="eq.aerospace.static_margin", name="Static margin", domain="Aerospace",
      latex=r"K_n=\frac{x_{\mathrm{np}}-x_{\mathrm{cg}}}{\bar{c}}", blurb="Nondimensional distance between neutral point and CG.",
      symbols=[("K_n", "Static margin", "1"), (r"x_{\mathrm{np}}", "Neutral point", "m"),
               (r"x_{\mathrm{cg}}", "CG location", "m"), (r"\bar{c}", "MAC", "m")],
      assumptions=["Linear aerodynamic derivatives"],
      methodologies=["feedback-control", "lumped-dynamics"],
      related_topics=["aircraft-stability-control", "flight-mechanics-intro", "aerospace-overview"],
      cite="cite.wikipedia-static-margin"),
    E(id="eq.aerospace.load_factor", name="Load factor", domain="Aerospace",
      latex=r"n=\frac{L}{W}", blurb="Lift divided by weight.",
      symbols=[("n", "Load factor", "1"), ("L", "Lift", "N"), ("W", "Weight", "N")],
      assumptions=["Quasi-steady flight"],
      methodologies=["lumped-dynamics", "structural-mechanics"],
      related_topics=["aircraft-stability-control", "flight-mechanics-intro"],
      cite="cite.wikipedia-load-factor"),
    E(id="eq.aerospace.turn_rate", name="Coordinated turn rate", domain="Aerospace",
      latex=r"\dot{\psi}=\frac{g}{V}\tan\phi", blurb="Heading rate in a level coordinated turn.",
      symbols=[(r"\dot{\psi}", "Turn rate", "rad/s"), ("g", "Gravity", "m/s^2"), ("V", "Speed", "m/s"),
               (r"\phi", "Bank angle", "rad")],
      assumptions=["Level coordinated turn", "No sideslip"],
      methodologies=["lumped-dynamics"],
      related_topics=["aircraft-stability-control", "flight-mechanics-intro"],
      cite="cite.wikipedia-banked-turn"),
    # --- Automotive / DC / coding remaining ---
    E(id="eq.automotive.recycle_mass_balance", name="Recycled mass fraction", domain="Automotive",
      latex=r"r=\frac{m_{\mathrm{recycled}}}{m_{\mathrm{total}}}", blurb="Recycled mass over total end-of-life mass.",
      symbols=[("r", "Recycle fraction", "1"), (r"m_{\mathrm{recycled}}", "Recycled mass", "kg"),
               (r"m_{\mathrm{total}}", "Total mass", "kg")],
      assumptions=["Defined system boundary for EOL accounting"],
      methodologies=["techno-economic-analysis", "systems-engineering"],
      related_topics=["automotive-circularity-recycling", "automotive-engineering-overview"],
      cite="cite.wikipedia-recycling"),
    E(id="eq.systems.req_volatility", name="Requirements change rate", domain="Systems",
      latex=r"v_{\mathrm{req}}=\frac{N_{\mathrm{changed}}}{N_{\mathrm{req}}\,\Delta t}", blurb="Fraction of requirements changed per unit time.",
      symbols=[(r"v_{\mathrm{req}}", "Change rate", "1/s"), (r"N_{\mathrm{changed}}", "Changed requirements", "1"),
               (r"N_{\mathrm{req}}", "Total requirements", "1"), (r"\Delta t", "Interval", "s")],
      assumptions=["Stable ID inventory over Δt"],
      methodologies=["systems-engineering"],
      related_topics=["vehicle-requirements-architecture", "requirements-interfaces"],
      cite="cite.wikipedia-requirements"),
    E(id="eq.datacenter.exergy_heat", name="Carnot factor for waste heat", domain="Data Centers",
      latex=r"\eta_{\mathrm{C}}=1-\frac{T_0}{T_h}", blurb="Ideal work potential fraction of heat at T_h relative to ambient T_0.",
      symbols=[(r"\eta_{\mathrm{C}}", "Carnot factor", "1"), ("T_0", "Ambient", "K"), ("T_h", "Heat source", "K")],
      assumptions=["Heat rejected at uniform T_h"],
      methodologies=["thermodynamic-cycles", "techno-economic-analysis"],
      related_topics=["data-center-district-heating", "data-center-agricultural-heat-use",
                     "data-center-waste-heat-power-generation"],
      cite="cite.wikipedia-exergy"),
    E(id="eq.datacenter.cop_heat_pump", name="Heat-pump COP (heating)", domain="Data Centers",
      latex=r"\mathrm{COP}_H=\frac{Q_H}{W}", blurb="Useful heat delivered per work input.",
      symbols=[(r"\mathrm{COP}_H", "Heating COP", "1"), ("Q_H", "Heat delivered", "J"), ("W", "Work input", "J")],
      assumptions=["Consistent metering period"],
      methodologies=["thermodynamic-cycles", "techno-economic-analysis"],
      related_topics=["data-center-district-heating", "data-center-cooling-heat-reuse"],
      cite="cite.wikipedia-heat-pump"),
    E(id="eq.coding.rmse", name="Root-mean-square error", domain="Coding",
      latex=r"\mathrm{RMSE}=\sqrt{\frac{1}{n}\sum_{i=1}^{n}(y_i-\hat{y}_i)^{2}}", blurb="RMS prediction/error metric.",
      symbols=[("n", "Sample count", "1"), ("y_i", "Reference", "1"), (r"\hat{y}_i", "Prediction", "1")],
      assumptions=["Comparable units"],
      methodologies=["numerical-approximation", "computational-workflow"],
      related_topics=["testing-numerical-code", "matplotlib-plotting", "jupyter-notebooks", "python-basics"],
      cite="cite.wikipedia-rmse"),
    E(id="eq.nuclear.binding_energy_per_nucleon", name="Binding energy per nucleon", domain="Nuclear",
      latex=r"BE/A=\frac{\big[Zm_H+(A-Z)m_n-m_{\mathrm{atom}}\big]c^{2}}{A}",
      blurb="Average binding energy indicating nuclear stability trends.",
      symbols=[("BE", "Binding energy", "J"), ("A", "Mass number", "1"), ("Z", "Atomic number", "1")],
      assumptions=["Atomic mass formulation as stated"],
      methodologies=["nuclear-methods"],
      related_topics=["atomic-nucleus", "fission-basics"],
      cite="cite.wikipedia-binding-energy"),
    E(id="eq.civil.equilibrium_force", name="Static force equilibrium", domain="Civil",
      latex=r"\sum\mathbf{F}=0", blurb="Net force vanishes for a static particle/body.",
      symbols=[(r"\mathbf{F}", "Force", "N")],
      assumptions=["Static (or quasi-static) equilibrium"],
      methodologies=["structural-mechanics", "conservation-laws"],
      related_topics=["statics-structures", "civil-engineering-overview"],
      cite="cite.wikipedia-statics"),
    E(id="eq.civil.equilibrium_moment", name="Static moment equilibrium", domain="Civil",
      latex=r"\sum\mathbf{M}=0", blurb="Net moment vanishes in static equilibrium.",
      symbols=[(r"\mathbf{M}", "Moment", "N*m")],
      assumptions=["Static equilibrium about a chosen point/axis"],
      methodologies=["structural-mechanics"],
      related_topics=["statics-structures", "civil-engineering-overview"],
      cite="cite.wikipedia-statics"),
]

CITATIONS = [
    dict(id="cite.wikipedia-integral", title="Wikipedia — Integral", url="https://en.wikipedia.org/wiki/Integral", kind="encyclopedia"),
    dict(id="cite.wikipedia-partial", title="Wikipedia — Partial derivative", url="https://en.wikipedia.org/wiki/Partial_derivative", kind="encyclopedia"),
    dict(id="cite.wikipedia-gradient", title="Wikipedia — Gradient", url="https://en.wikipedia.org/wiki/Gradient", kind="encyclopedia"),
    dict(id="cite.wikipedia-divergence", title="Wikipedia — Divergence", url="https://en.wikipedia.org/wiki/Divergence", kind="encyclopedia"),
    dict(id="cite.wikipedia-mean", title="Wikipedia — Mean", url="https://en.wikipedia.org/wiki/Mean", kind="encyclopedia"),
    dict(id="cite.wikipedia-variance", title="Wikipedia — Variance", url="https://en.wikipedia.org/wiki/Variance", kind="encyclopedia"),
    dict(id="cite.wikipedia-normal", title="Wikipedia — Normal distribution", url="https://en.wikipedia.org/wiki/Normal_distribution", kind="encyclopedia"),
    dict(id="cite.wikipedia-affinity", title="Wikipedia — Affinity laws", url="https://en.wikipedia.org/wiki/Affinity_laws", kind="encyclopedia"),
    dict(id="cite.wikipedia-darcy", title="Wikipedia — Darcy–Weisbach equation", url="https://en.wikipedia.org/wiki/Darcy%E2%80%93Weisbach_equation", kind="encyclopedia"),
    dict(id="cite.wikipedia-carnot", title="Wikipedia — Carnot cycle", url="https://en.wikipedia.org/wiki/Carnot_cycle", kind="encyclopedia"),
    dict(id="cite.wikipedia-entropy", title="Wikipedia — Entropy", url="https://en.wikipedia.org/wiki/Entropy", kind="encyclopedia"),
    dict(id="cite.wikipedia-enthalpy", title="Wikipedia — Enthalpy", url="https://en.wikipedia.org/wiki/Enthalpy", kind="encyclopedia"),
    dict(id="cite.wikipedia-vapor-quality", title="Wikipedia — Vapor quality", url="https://en.wikipedia.org/wiki/Vapor_quality", kind="encyclopedia"),
    dict(id="cite.wikipedia-clapeyron", title="Wikipedia — Clausius–Clapeyron relation", url="https://en.wikipedia.org/wiki/Clausius%E2%80%93Clapeyron_relation", kind="encyclopedia"),
    dict(id="cite.wikipedia-stefan-boltzmann", title="Wikipedia — Stefan–Boltzmann law", url="https://en.wikipedia.org/wiki/Stefan%E2%80%93Boltzmann_law", kind="encyclopedia"),
    dict(id="cite.wikipedia-emissivity", title="Wikipedia — Emissivity", url="https://en.wikipedia.org/wiki/Emissivity", kind="encyclopedia"),
    dict(id="cite.wikipedia-thermal-resistance", title="Wikipedia — Thermal resistance", url="https://en.wikipedia.org/wiki/Thermal_resistance", kind="encyclopedia"),
    dict(id="cite.wikipedia-first-law", title="Wikipedia — First law of thermodynamics", url="https://en.wikipedia.org/wiki/First_law_of_thermodynamics", kind="encyclopedia"),
    dict(id="cite.wikipedia-ohm", title="Wikipedia — Ohm's law", url="https://en.wikipedia.org/wiki/Ohm%27s_law", kind="encyclopedia"),
    dict(id="cite.wikipedia-resistivity", title="Wikipedia — Electrical resistivity and conductivity", url="https://en.wikipedia.org/wiki/Electrical_resistivity_and_conductivity", kind="encyclopedia"),
    dict(id="cite.wikipedia-electric-power", title="Wikipedia — Electric power", url="https://en.wikipedia.org/wiki/Electric_power", kind="encyclopedia"),
    dict(id="cite.wikipedia-static-margin", title="Wikipedia — Static margin", url="https://en.wikipedia.org/wiki/Static_margin", kind="encyclopedia"),
    dict(id="cite.wikipedia-load-factor", title="Wikipedia — Load factor (aeronautics)", url="https://en.wikipedia.org/wiki/Load_factor_(aeronautics)", kind="encyclopedia"),
    dict(id="cite.wikipedia-banked-turn", title="Wikipedia — Banked turn", url="https://en.wikipedia.org/wiki/Banked_turn", kind="encyclopedia"),
    dict(id="cite.wikipedia-exergy", title="Wikipedia — Exergy", url="https://en.wikipedia.org/wiki/Exergy", kind="encyclopedia"),
    dict(id="cite.wikipedia-heat-pump", title="Wikipedia — Heat pump", url="https://en.wikipedia.org/wiki/Heat_pump", kind="encyclopedia"),
    dict(id="cite.wikipedia-rmse", title="Wikipedia — Root-mean-square deviation", url="https://en.wikipedia.org/wiki/Root-mean-square_deviation", kind="encyclopedia"),
    dict(id="cite.wikipedia-binding-energy", title="Wikipedia — Binding energy", url="https://en.wikipedia.org/wiki/Nuclear_binding_energy", kind="encyclopedia"),
    dict(id="cite.wikipedia-statics", title="Wikipedia — Statics", url="https://en.wikipedia.org/wiki/Statics", kind="encyclopedia"),
]

CONCEPTS = [
    dict(id="concept.math.vector_calculus_ops", name="Gradient and divergence", domain="Mathematics",
         blurb="∇f and ∇·F connect multivariable calculus to continuum balances.",
         related_equations=["eq.math.gradient", "eq.math.divergence", "eq.math.partial_derivative"],
         related_topics=["multivariable-calculus", "continuity-equation"]),
    dict(id="concept.thermo.second_law_limits", name="Second-law limits", domain="Mechanical",
         blurb="Carnot efficiency and entropy generation bound real thermal machines.",
         related_equations=["eq.thermo.carnot_efficiency", "eq.thermo.entropy_balance_idea"],
         related_topics=["second-law-thermo", "energy-balances-process"]),
    dict(id="concept.heat.thermal_network", name="Thermal resistance network", domain="Chemical",
         blurb="Conduction and convection resistances combine like electrical networks.",
         related_equations=["eq.heat.conduction_resistance", "eq.heat.convection_resistance"],
         related_topics=["thermal-resistance", "fourier-conduction"]),
    dict(id="concept.aerospace.longitudinal_static", name="Longitudinal static stability", domain="Aerospace",
         blurb="Static margin links CG placement to restoring pitching behavior.",
         related_equations=["eq.aerospace.static_margin", "eq.aerospace.load_factor"],
         related_topics=["aircraft-stability-control"]),
    dict(id="concept.stats.gaussian_summary", name="Gaussian summary stats", domain="Mathematics",
         blurb="Mean/variance and the normal PDF underpin capability and uncertainty work.",
         related_equations=["eq.math.mean_variance", "eq.math.sample_variance", "eq.math.normal_pdf"],
         related_topics=["probability-statistics", "process-capability"]),
]

# Mix new eqs + existing SSOT ids into sparse topics
TOPIC_LINKS = {
    "integrals": ["eq.math.definite_integral", "eq.math.average_value"],
    "multivariable-calculus": ["eq.math.partial_derivative", "eq.math.gradient", "eq.math.divergence"],
    "probability-statistics": ["eq.math.mean_variance", "eq.math.sample_variance", "eq.math.normal_pdf"],
    "si-units": ["eq.math.si_coherent", "eq.mech.density_def", "eq.mech.pressure_def"],
    "affinity-laws": ["eq.mechanical.affinity_head", "eq.mechanical.affinity_power", "eq.mechanical.pump_affinity"],
    "continuum-and-properties": ["eq.mech.density_def", "eq.mech.pressure_def", "eq.mech.newtons_second"],
    "darcy-weisbach": ["eq.fluids.friction_factor_darcy", "eq.fluids.darcy_weisbach_pressure", "eq.fluids.reynolds_number_pipe"],
    "reynolds-number": ["eq.fluids.reynolds_number_pipe", "eq.fluids.friction_factor_darcy"],
    "second-law-thermo": ["eq.thermo.carnot_efficiency", "eq.thermo.entropy_balance_idea"],
    "steam-tables": ["eq.thermo.enthalpy_def", "eq.thermo.quality", "eq.thermo.clapeyron_slope"],
    "energy-balances-process": ["eq.thermo.steady_flow_energy", "eq.thermo.enthalpy_def", "eq.thermo.carnot_efficiency"],
    "radiation-intro": ["eq.heat.stefan_boltzmann", "eq.heat.gray_body", "eq.heat.radiation_exchange"],
    "thermal-resistance": ["eq.heat.conduction_resistance", "eq.heat.convection_resistance", "eq.heat.plane_wall_resistance"],
    "ohms-law": ["eq.elec.ohms_law", "eq.elec.conductance", "eq.elec.resistivity", "eq.elec.power_vi"],
    "charge-current-voltage": ["eq.elec.charge_current", "eq.elec.conductance", "eq.elec.power_vi"],
    "aircraft-stability-control": ["eq.aerospace.static_margin", "eq.aerospace.load_factor", "eq.aerospace.turn_rate"],
    "flight-mechanics-intro": ["eq.aerospace.load_factor", "eq.aerospace.turn_rate", "eq.aerospace.static_margin"],
    "automotive-circularity-recycling": ["eq.automotive.recycle_mass_balance", "eq.automotive.recycle_rate"],
    "vehicle-requirements-architecture": ["eq.systems.req_volatility", "eq.systems.requirement_trace", "eq.automotive.requirement_coverage"],
    "data-center-district-heating": ["eq.datacenter.exergy_heat", "eq.datacenter.cop_heat_pump", "eq.datacenter.heat_recovery_fraction"],
    "data-center-agricultural-heat-use": ["eq.datacenter.exergy_heat", "eq.datacenter.heat_recovery_fraction"],
    "data-center-waste-heat-power-generation": ["eq.datacenter.exergy_heat"],
    "matplotlib-plotting": ["eq.coding.rmse", "eq.math.mean_variance"],
    "jupyter-notebooks": ["eq.coding.rmse", "eq.coding.relative_error"],
    "python-basics": ["eq.coding.rmse", "eq.coding.relative_error"],
    "atomic-nucleus": ["eq.nuclear.binding_energy_per_nucleon"],
    "statics-structures": ["eq.civil.equilibrium_force", "eq.civil.equilibrium_moment", "eq.civil.beam_bending"],
    "civil-engineering-overview": ["eq.civil.equilibrium_force", "eq.civil.beam_bending", "eq.civil.beam_deflection_simple"],
    "continuity-equation": ["eq.math.divergence", "eq.fluids.continuity"],
    "algebra-essentials": ["eq.math.quadratic_formula", "eq.math.mean_variance"],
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
            "review_notes": "Bulk wave-4 seed",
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

    print(f"wave4 equations={n_eq} citations={n_ci} concepts={n_co} topics_updated={n_tp}")


if __name__ == "__main__":
    main()
