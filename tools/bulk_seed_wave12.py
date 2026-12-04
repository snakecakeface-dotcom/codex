# -*- coding: utf-8 -*-
"""Wave 12 — more equations across aero/controls/energy/civil/materials/coding."""
from __future__ import annotations

from pathlib import Path
import re
import yaml
from codex_knowledge import CONTENT, KNOWLEDGE, load_equations


def E(**kw):
    return kw


EQUATIONS = [
    E(id="eq.aerospace.induced_drag", name="Induced drag coefficient", domain="Aerospace",
      latex=r"C_{D_i}=\frac{C_L^{2}}{\pi\,e\,\mathrm{AR}}", blurb="Induced drag from lift and aspect ratio.",
      symbols=[(r"C_{D_i}", "Induced drag coeff", "1"), (r"C_L", "Lift coeff", "1"),
               ("e", "Oswald factor", "1"), ("AR", "Aspect ratio", "1")],
      assumptions=["Linear lifting-line / Oswald model"],
      methodologies=["dimensional-analysis", "lumped-dynamics"],
      related_topics=["aerodynamics-fundamentals", "flight-mechanics-intro", "aircraft-performance"],
      cite="cite.wikipedia-induced-drag"),
    E(id="eq.aerospace.aspect_ratio", name="Wing aspect ratio", domain="Aerospace",
      latex=r"\mathrm{AR}=\frac{b^{2}}{S}", blurb="Span squared over wing area.",
      symbols=[("AR", "Aspect ratio", "1"), ("b", "Span", "m"), ("S", "Area", "m^2")],
      assumptions=["Projected planform definitions"],
      methodologies=["dimensional-analysis"],
      related_topics=["aerodynamics-fundamentals", "aircraft-performance", "aerospace-overview"],
      cite="cite.wikipedia-aspect-ratio"),
    E(id="eq.aerospace.thrust_required", name="Thrust required (level)", domain="Aerospace",
      latex=r"T_R=D=\frac{1}{2}\rho V^{2}S C_D", blurb="Level-flight thrust equals drag.",
      symbols=[("T_R", "Thrust required", "N"), ("D", "Drag", "N"), (r"\rho", "Density", "kg/m^3"),
               ("V", "Speed", "m/s"), ("S", "Area", "m^2"), (r"C_D", "Drag coeff", "1")],
      assumptions=["Steady level flight"],
      methodologies=["lumped-dynamics"],
      related_topics=["aircraft-performance", "flight-mechanics-intro", "propulsion-intro"],
      cite="cite.wikipedia-drag-coefficient"),
    E(id="eq.aerospace.endurance_prop", name="Prop endurance idea", domain="Aerospace",
      latex=r"E\propto\frac{\eta_p}{c}\frac{C_L^{3/2}}{C_D}\sqrt{\rho S}\,\frac{1}{W^{1/2}}",
      blurb="Propeller airplane endurance scales with aerodynamic efficiency and weight.",
      symbols=[("E", "Endurance", "s"), (r"\eta_p", "Prop efficiency", "1"), ("c", "SFC", "1/s"),
               (r"C_L", "Lift coeff", "1"), (r"C_D", "Drag coeff", "1"), ("W", "Weight", "N")],
      assumptions=["Breguet-style constant-altitude model"],
      methodologies=["lumped-dynamics", "techno-economic-analysis"],
      related_topics=["aircraft-performance", "propulsion-intro", "flight-mechanics-intro"],
      cite="cite.wikipedia-breguet"),
    E(id="eq.controls.nyquist_encirclements", name="Nyquist stability idea", domain="Controls",
      latex=r"Z=N+P", blurb="Closed-loop RHP zeros from encirclements N and open-loop RHP poles P.",
      symbols=[("Z", "Closed-loop RHP poles", "1"), ("N", "CW encirclements of -1", "1"),
               ("P", "Open-loop RHP poles", "1")],
      assumptions=["Standard Nyquist contour"],
      methodologies=["feedback-control"],
      related_topics=["stability-margins", "transfer-functions", "control-systems-overview"],
      cite="cite.wikipedia-nyquist-stability"),
    E(id="eq.controls.rise_time_approx", name="10–90% rise time approx", domain="Controls",
      latex=r"t_r\approx\frac{1.8}{\omega_n}", blurb="Approximate rise time for an underdamped second-order step.",
      symbols=[("t_r", "Rise time", "s"), (r"\omega_n", "Natural frequency", "rad/s")],
      assumptions=["Prototype second-order underdamped"],
      methodologies=["feedback-control"],
      related_topics=["pid-control", "transfer-functions", "control-systems-overview"],
      cite="cite.wikipedia-rise-time"),
    E(id="eq.energy.pv_power", name="PV array power", domain="Energy",
      latex=r"P=\eta\,G\,A", blurb="Electrical power from efficiency, irradiance, and area.",
      symbols=[("P", "Power", "W"), (r"\eta", "Efficiency", "1"), ("G", "Irradiance", "W/m^2"), ("A", "Area", "m^2")],
      assumptions=["STC-like linear efficiency model"],
      methodologies=["techno-economic-analysis", "thermodynamic-cycles"],
      related_topics=["renewables-storage-intro", "energy-systems-overview", "power-grid-basics"],
      cite="cite.wikipedia-pv"),
    E(id="eq.energy.wind_power", name="Wind power through area", domain="Energy",
      latex=r"P=\tfrac{1}{2}\rho A V^{3}", blurb="Kinetic power in a wind stream of area A.",
      symbols=[("P", "Power", "W"), (r"\rho", "Air density", "kg/m^3"), ("A", "Swept area", "m^2"),
               ("V", "Wind speed", "m/s")],
      assumptions=["Uniform freestream"],
      methodologies=["conservation-laws", "techno-economic-analysis"],
      related_topics=["renewables-storage-intro", "energy-systems-overview"],
      cite="cite.wikipedia-wind-power"),
    E(id="eq.civil.rankine_active", name="Rankine active earth pressure", domain="Civil",
      latex=r"K_a=\frac{1-\sin\phi}{1+\sin\phi}", blurb="Active earth-pressure coefficient for a horizontal backfill.",
      symbols=[("K_a", "Active coefficient", "1"), (r"\phi", "Friction angle", "rad")],
      assumptions=["Rankine cohesionless soil", "Vertical wall"],
      methodologies=["structural-mechanics"],
      related_topics=["civil-engineering-overview", "statics-structures"],
      cite="cite.wikipedia-rankine-earth"),
    E(id="eq.civil.chezy", name="Chézy discharge", domain="Civil",
      latex=r"V=C\sqrt{R_h S}", blurb="Uniform-flow velocity via Chézy C.",
      symbols=[("V", "Velocity", "m/s"), ("C", "Chézy C", "m^{1/2}/s"), ("R_h", "Hydraulic radius", "m"),
               ("S", "Slope", "1")],
      assumptions=["Uniform open-channel flow"],
      methodologies=["transport-phenomena", "dimensional-analysis"],
      related_topics=["open-channel-flow", "civil-engineering-overview"],
      cite="cite.wikipedia-chezy"),
    E(id="eq.materials.diffusivity_arrhenius", name="Diffusivity Arrhenius", domain="Materials",
      latex=r"D=D_0 e^{-Q/(RT)}", blurb="Temperature-activated solid-state diffusivity.",
      symbols=[("D", "Diffusivity", "m^2/s"), ("D_0", "Pre-factor", "m^2/s"), ("Q", "Activation energy", "J/mol"),
               ("R", "Gas constant", "J/(mol*K)"), ("T", "Temperature", "K")],
      assumptions=["Single activated mechanism"],
      methodologies=["property-models", "constitutive-relations"],
      related_topics=["materials-overview", "materials-selection-intro", "fick-diffusion"],
      cite="cite.wikipedia-diffusion"),
    E(id="eq.materials.hardness_vickers", name="Vickers hardness", domain="Materials",
      latex=r"\mathrm{HV}=1.854\frac{F}{d^{2}}", blurb="Vickers number from load and diagonal (conventional units form).",
      symbols=[("HV", "Vickers hardness", "1"), ("F", "Load", "N"), ("d", "Diagonal", "m")],
      assumptions=["Standard Vickers geometry / unit convention"],
      methodologies=["constitutive-relations", "manufacturing-process"],
      related_topics=["materials-overview", "stress-strain-curves", "manufacturing-overview"],
      cite="cite.wikipedia-vickers"),
    E(id="eq.coding.broadcast_shape", name="Array size product", domain="Coding",
      latex=r"N=\prod_i n_i", blurb="Total elements as product of dimension lengths.",
      symbols=[("N", "Element count", "1"), ("n_i", "Axis length", "1")],
      assumptions=["Dense rectangular array"],
      methodologies=["computational-workflow"],
      related_topics=["numpy-arrays", "python-basics", "python-functions-modules"],
      cite="cite.wikipedia-array"),
    E(id="eq.coding.sympy_subs_count", name="Expression node count proxy", domain="Coding",
      latex=r"C=\mathrm{count\_ops}(expr)", blurb="Operation-count complexity of a symbolic expression.",
      symbols=[("C", "Op count", "1")],
      assumptions=["Defined count_ops metric"],
      methodologies=["computational-workflow", "numerical-approximation"],
      related_topics=["sympy-symbolic", "testing-numerical-code"],
      cite="cite.wikipedia-computer-algebra"),
    E(id="eq.math.de_moivre", name="De Moivre's formula", domain="Mathematics",
      latex=r"(\cos\theta+i\sin\theta)^{n}=\cos(n\theta)+i\sin(n\theta)", blurb="Powers of complex numbers on the unit circle.",
      symbols=[(r"\theta", "Angle", "rad"), ("n", "Integer power", "1")],
      assumptions=["Integer n (principal form)"],
      methodologies=["calculus-foundations", "linear-algebra-methods"],
      related_topics=["complex-numbers", "trigonometry", "ac-phasors"],
      cite="cite.wikipedia-demoivre"),
    E(id="eq.math.binomial_theorem", name="Binomial theorem", domain="Mathematics",
      latex=r"(x+y)^{n}=\sum_{k=0}^{n}\binom{n}{k}x^{n-k}y^{k}", blurb="Expansion of a binomial power.",
      symbols=[("x", "Term", "1"), ("y", "Term", "1"), ("n", "Nonneg. integer", "1")],
      assumptions=["Nonnegative integer n"],
      methodologies=["calculus-foundations"],
      related_topics=["algebra-essentials", "probability-statistics"],
      cite="cite.wikipedia-binomial-theorem"),
    E(id="eq.math.dot_product", name="Dot product", domain="Mathematics",
      latex=r"\mathbf{a}\cdot\mathbf{b}=|\mathbf{a}||\mathbf{b}|\cos\theta", blurb="Geometric definition of the scalar product.",
      symbols=[(r"\mathbf{a}", "Vector a", "1"), (r"\mathbf{b}", "Vector b", "1"), (r"\theta", "Angle", "rad")],
      assumptions=["Euclidean space"],
      methodologies=["linear-algebra-methods", "calculus-foundations"],
      related_topics=["linear-algebra", "vector-calculus", "statics-structures"],
      cite="cite.wikipedia-dot-product"),
    E(id="eq.math.cross_product_mag", name="Cross product magnitude", domain="Mathematics",
      latex=r"|\mathbf{a}\times\mathbf{b}|=|\mathbf{a}||\mathbf{b}|\sin\theta", blurb="Area of the parallelogram spanned by a and b.",
      symbols=[(r"\mathbf{a}", "Vector a", "1"), (r"\mathbf{b}", "Vector b", "1"), (r"\theta", "Angle", "rad")],
      assumptions=["3D Euclidean vectors"],
      methodologies=["linear-algebra-methods", "calculus-foundations"],
      related_topics=["vector-calculus", "statics-structures", "robot-kinematics"],
      cite="cite.wikipedia-cross-product"),
    E(id="eq.elec.rl_current", name="RL rising current", domain="Electrical",
      latex=r"i(t)=\frac{V}{R}(1-e^{-(R/L)t})", blurb="Series RL current toward V/R after a step.",
      symbols=[("i", "Current", "A"), ("V", "Step voltage", "V"), ("R", "Resistance", "ohm"),
               ("L", "Inductance", "H"), ("t", "Time", "s")],
      assumptions=["Zero initial current"],
      methodologies=["circuit-analysis", "lumped-dynamics"],
      related_topics=["rc-rl-transients", "capacitors-inductors"],
      cite="cite.wikipedia-rl"),
    E(id="eq.elec.power_triangle", name="Apparent power", domain="Electrical",
      latex=r"S=\sqrt{P^{2}+Q^{2}}", blurb="Apparent power from real and reactive power.",
      symbols=[("S", "Apparent power", "V*A"), ("P", "Real power", "W"), ("Q", "Reactive power", "var")],
      assumptions=["Sinusoidal steady state"],
      methodologies=["circuit-analysis"],
      related_topics=["electrical-power", "power-grid-basics", "ac-phasors"],
      cite="cite.wikipedia-ac-power"),
    E(id="eq.fluids.affinity_diameter", name="Affinity law (diameter, Q)", domain="Mechanical",
      latex=r"\frac{Q_2}{Q_1}=\left(\frac{D_2}{D_1}\right)^{3}", blurb="Flow scales with impeller diameter cubed (similar pumps).",
      symbols=[("Q", "Flow", "m^3/s"), ("D", "Diameter", "m")],
      assumptions=["Geometric similarity", "Same speed"],
      methodologies=["dimensional-analysis"],
      related_topics=["affinity-laws", "pump-curves"],
      cite="cite.wikipedia-affinity"),
    E(id="eq.thermo.cp_cv", name="Heat capacity ratio link", domain="Mechanical",
      latex=r"c_p-c_v=R", blurb="Ideal-gas molar/specific heat relation (specific gas constant form).",
      symbols=[("c_p", "Specific heat p", "J/(kg*K)"), ("c_v", "Specific heat v", "J/(kg*K)"),
               ("R", "Specific gas constant", "J/(kg*K)")],
      assumptions=["Ideal gas", "Specific (per-mass) basis"],
      methodologies=["property-models", "thermodynamic-cycles"],
      related_topics=["ideal-gas", "first-law-thermo", "compressible-flow-intro"],
      cite="cite.wikipedia-heat-capacity"),
    E(id="eq.heat.biot_number", name="Biot number", domain="Chemical",
      latex=r"\mathrm{Bi}=\frac{hL}{k}", blurb="Surface convection vs internal conduction resistance.",
      symbols=[("Bi", "Biot number", "1"), ("h", "HTC", "W/(m^2*K)"), ("L", "Length", "m"),
               ("k", "Conductivity", "W/(m*K)")],
      assumptions=["Consistent characteristic length"],
      methodologies=["dimensional-analysis", "transport-phenomena"],
      related_topics=["thermal-resistance", "fourier-conduction", "convection-intro"],
      cite="cite.wikipedia-biot"),
    E(id="eq.nuclear.linear_power_peak", name="Peaking factor", domain="Nuclear",
      latex=r"F_q=\frac{q''_{\max}}{q''_{\mathrm{avg}}}", blurb="Local heat-flux peaking relative to core average.",
      symbols=[("F_q", "Peaking factor", "1"), (r"q''_{\max}", "Peak heat flux", "W/m^2"),
               (r"q''_{\mathrm{avg}}", "Average heat flux", "W/m^2")],
      assumptions=["Defined core averaging domain"],
      methodologies=["nuclear-methods"],
      related_topics=["fuel-rod-conduction", "two-phase-boiling-channel", "criticality-intro"],
      cite="cite.wikipedia-chf"),
    E(id="eq.chem.thiele_modulus", name="Thiele modulus", domain="Chemical",
      latex=r"\phi=L\sqrt{\frac{k}{D_{\mathrm{eff}}}}", blurb="Reaction vs diffusion rate inside a catalyst particle.",
      symbols=[(r"\phi", "Thiele modulus", "1"), ("L", "Length", "m"), ("k", "Rate constant", "1/s"),
               (r"D_{\mathrm{eff}}", "Effective diffusivity", "m^2/s")],
      assumptions=["Isothermal first-order schematic"],
      methodologies=["transport-phenomena", "dimensional-analysis"],
      related_topics=["reactors-intro", "chemical-kinetics-intro", "fick-diffusion"],
      cite="cite.wikipedia-thiele"),
    E(id="eq.datacenter.pue_category", name="IT fraction from PUE", domain="Data Centers",
      latex=r"f_{\mathrm{IT}}=\frac{1}{\mathrm{PUE}}", blurb="IT power share of facility power.",
      symbols=[(r"f_{\mathrm{IT}}", "IT fraction", "1"), ("PUE", "Power usage effectiveness", "1")],
      assumptions=["Same PUE metering boundary"],
      methodologies=["techno-economic-analysis"],
      related_topics=["data-center-thermal-loads-and-metrics", "data-center-option-optimization",
                     "data-center-investment-case"],
      cite="cite.wikipedia-pue"),
    E(id="eq.automotive.powertrain_efficiency", name="Powertrain efficiency", domain="Automotive",
      latex=r"\eta_{pt}=\frac{P_{\mathrm{wheel}}}{P_{\mathrm{engine}}}", blurb="Wheel power over engine/output power.",
      symbols=[(r"\eta_{pt}", "Powertrain efficiency", "1"), (r"P_{\mathrm{wheel}}", "Wheel power", "W"),
               (r"P_{\mathrm{engine}}", "Engine power", "W")],
      assumptions=["Defined metering points"],
      methodologies=["lumped-dynamics", "techno-economic-analysis"],
      related_topics=["automotive-powertrain-systems", "automotive-engineering-overview",
                     "vehicle-operation-maintenance"],
      cite="cite.wikipedia-powertrain"),
    E(id="eq.enviro.settling_velocity_stokes", name="Stokes settling velocity", domain="Environmental",
      latex=r"v_s=\frac{g(\rho_p-\rho)d^{2}}{18\mu}", blurb="Terminal settling speed of a small sphere.",
      symbols=[("v_s", "Settling speed", "m/s"), ("g", "Gravity", "m/s^2"), (r"\rho_p", "Particle density", "kg/m^3"),
               (r"\rho", "Fluid density", "kg/m^3"), ("d", "Diameter", "m"), (r"\mu", "Viscosity", "Pa*s")],
      assumptions=["Re≪1", "Spherical particle"],
      methodologies=["transport-phenomena", "dimensional-analysis"],
      related_topics=["water-treatment-intro", "environmental-engineering-overview", "reynolds-number"],
      cite="cite.wikipedia-stokes"),
    E(id="eq.systems.requirement_volatility_count", name="Changed requirements count", domain="Systems",
      latex=r"N_{\Delta}=N_{\mathrm{added}}+N_{\mathrm{modified}}+N_{\mathrm{removed}}",
      blurb="Requirements churn count over a baseline interval.",
      symbols=[(r"N_{\Delta}", "Changed count", "1")],
      assumptions=["Consistent requirement IDs"],
      methodologies=["systems-engineering"],
      related_topics=["requirements-interfaces", "vehicle-requirements-architecture", "verification-validation"],
      cite="cite.wikipedia-requirements"),
    E(id="eq.mechatronics.pwm_average", name="PWM average voltage", domain="Mechatronics",
      latex=r"V_{\mathrm{avg}}=D\,V_{\mathrm{bus}}", blurb="Average voltage from duty cycle and bus voltage.",
      symbols=[(r"V_{\mathrm{avg}}", "Average voltage", "V"), ("D", "Duty cycle", "1"),
               (r"V_{\mathrm{bus}}", "Bus voltage", "V")],
      assumptions=["High-frequency averaging"],
      methodologies=["circuit-analysis", "feedback-control"],
      related_topics=["embedded-control-loops", "sensors-actuators", "mechatronics-overview"],
      cite="cite.wikipedia-pwm"),
    E(id="eq.robotics.dh_a_alpha", name="DH link length/twist", domain="Robotics",
      latex=r"a_i,\ \alpha_i\ \text{fixed};\ d_i,\ \theta_i\ \text{joint}", blurb="Classic DH parameter roles for link and joint variables.",
      symbols=[("a_i", "Link length", "m"), (r"\alpha_i", "Link twist", "rad"), ("d_i", "Link offset", "m"),
               (r"\theta_i", "Joint angle", "rad")],
      assumptions=["Standard DH assignment"],
      methodologies=["systems-engineering", "linear-algebra-methods"],
      related_topics=["robot-kinematics", "robotics-overview"],
      cite="cite.wikipedia-dh"),
    E(id="eq.reliability.binomial_reliability_demo", name="Success-run reliability bound idea", domain="Reliability",
      latex=r"R\ge (1-C)^{1/n}", blurb="Demonstration reliability lower bound after n successes (approx form).",
      symbols=[("R", "Reliability", "1"), ("C", "Confidence", "1"), ("n", "Successes", "1")],
      assumptions=["IID Bernoulli trials", "Zero failures"],
      methodologies=["reliability-methods"],
      related_topics=["reliability-overview", "vehicle-validation-testing", "probability-statistics"],
      cite="cite.wikipedia-binomial"),
    E(id="eq.safety.sil_pfd_target", name="SIL PFD band idea", domain="Safety",
      latex=r"10^{-(n+1)}<\mathrm{PFD}_{\mathrm{avg}}\le 10^{-n}", blurb="Order-of-magnitude PFD bands used in SIL tables.",
      symbols=[(r"\mathrm{PFD}_{\mathrm{avg}}", "Average PFD", "1"), ("n", "SIL index", "1")],
      assumptions=["Low-demand mode table mapping"],
      methodologies=["risk-safety"],
      related_topics=["functional-safety-intro", "engineering-safety-overview"],
      cite="cite.wikipedia-sil"),
    E(id="eq.biomed.reynolds_vascular", name="Vascular Reynolds number", domain="Biomedical",
      latex=r"\mathrm{Re}=\frac{\rho V D}{\mu}", blurb="Inertia/viscous ratio in a vessel of diameter D.",
      symbols=[(r"\mathrm{Re}", "Reynolds number", "1"), (r"\rho", "Density", "kg/m^3"),
               ("V", "Speed", "m/s"), ("D", "Diameter", "m"), (r"\mu", "Viscosity", "Pa*s")],
      assumptions=["Newtonian blood idealization for Re estimate"],
      methodologies=["dimensional-analysis", "transport-phenomena"],
      related_topics=["physiological-fluid-mechanics", "biomechanics", "reynolds-number"],
      cite="cite.wikipedia-reynolds"),
    E(id="eq.mfg.scrap_cost", name="Scrap cost", domain="Manufacturing",
      latex=r"C_s=c_u N_s", blurb="Scrap cost from unit cost and scrapped count.",
      symbols=[("C_s", "Scrap cost", "1"), ("c_u", "Unit cost", "1"), ("N_s", "Scrapped units", "1")],
      assumptions=["Constant unit cost"],
      methodologies=["manufacturing-process", "techno-economic-analysis"],
      related_topics=["manufacturing-overview", "process-capability", "automotive-manufacturing-quality"],
      cite="cite.wikipedia-oee"),
    E(id="eq.coding.git_diff_stat", name="Net line delta", domain="Coding",
      latex=r"\Delta=\mathrm{ins}-\mathrm{del}", blurb="Net lines changed in a diff.",
      symbols=[(r"\Delta", "Net lines", "1"), ("ins", "Insertions", "1"), ("del", "Deletions", "1")],
      assumptions=["Line-oriented diff"],
      methodologies=["computational-workflow"],
      related_topics=["git-basics", "verification-validation"],
      cite="cite.wikipedia-git"),
    E(id="eq.petro.wallace_ideal_stage", name="Ideal stage material balance", domain="Petrochemical",
      latex=r"V_{n+1}y_{n+1}+L_{n-1}x_{n-1}=V_n y_n+L_n x_n", blurb="Steady binary stage envelope balance.",
      symbols=[("V", "Vapor flow", "mol/s"), ("L", "Liquid flow", "mol/s"), ("x", "Liquid fraction", "1"),
               ("y", "Vapor fraction", "1")],
      assumptions=["Steady adiabatic stage envelope"],
      methodologies=["conservation-laws", "transport-phenomena"],
      related_topics=["distillation-intro", "petrochemical-overview"],
      cite="cite.wikipedia-distillation"),
]

CITATIONS = [
    dict(id="cite.wikipedia-induced-drag", title="Wikipedia — Induced drag", url="https://en.wikipedia.org/wiki/Induced_drag", kind="encyclopedia"),
    dict(id="cite.wikipedia-aspect-ratio", title="Wikipedia — Aspect ratio (aeronautics)", url="https://en.wikipedia.org/wiki/Aspect_ratio_(aeronautics)", kind="encyclopedia"),
    dict(id="cite.wikipedia-nyquist-stability", title="Wikipedia — Nyquist stability criterion", url="https://en.wikipedia.org/wiki/Nyquist_stability_criterion", kind="encyclopedia"),
    dict(id="cite.wikipedia-rise-time", title="Wikipedia — Rise time", url="https://en.wikipedia.org/wiki/Rise_time", kind="encyclopedia"),
    dict(id="cite.wikipedia-pv", title="Wikipedia — Solar panel", url="https://en.wikipedia.org/wiki/Solar_panel", kind="encyclopedia"),
    dict(id="cite.wikipedia-wind-power", title="Wikipedia — Wind power", url="https://en.wikipedia.org/wiki/Wind_power", kind="encyclopedia"),
    dict(id="cite.wikipedia-rankine-earth", title="Wikipedia — Rankine theory", url="https://en.wikipedia.org/wiki/Rankine_theory", kind="encyclopedia"),
    dict(id="cite.wikipedia-chezy", title="Wikipedia — Chézy formula", url="https://en.wikipedia.org/wiki/Ch%C3%A9zy_formula", kind="encyclopedia"),
    dict(id="cite.wikipedia-diffusion", title="Wikipedia — Diffusion", url="https://en.wikipedia.org/wiki/Diffusion", kind="encyclopedia"),
    dict(id="cite.wikipedia-vickers", title="Wikipedia — Vickers hardness test", url="https://en.wikipedia.org/wiki/Vickers_hardness_test", kind="encyclopedia"),
    dict(id="cite.wikipedia-array", title="Wikipedia — Array data structure", url="https://en.wikipedia.org/wiki/Array_(data_structure)", kind="encyclopedia"),
    dict(id="cite.wikipedia-computer-algebra", title="Wikipedia — Computer algebra", url="https://en.wikipedia.org/wiki/Computer_algebra", kind="encyclopedia"),
    dict(id="cite.wikipedia-demoivre", title="Wikipedia — De Moivre's formula", url="https://en.wikipedia.org/wiki/De_Moivre%27s_formula", kind="encyclopedia"),
    dict(id="cite.wikipedia-binomial-theorem", title="Wikipedia — Binomial theorem", url="https://en.wikipedia.org/wiki/Binomial_theorem", kind="encyclopedia"),
    dict(id="cite.wikipedia-dot-product", title="Wikipedia — Dot product", url="https://en.wikipedia.org/wiki/Dot_product", kind="encyclopedia"),
    dict(id="cite.wikipedia-cross-product", title="Wikipedia — Cross product", url="https://en.wikipedia.org/wiki/Cross_product", kind="encyclopedia"),
    dict(id="cite.wikipedia-rl", title="Wikipedia — RL circuit", url="https://en.wikipedia.org/wiki/RL_circuit", kind="encyclopedia"),
    dict(id="cite.wikipedia-ac-power", title="Wikipedia — AC power", url="https://en.wikipedia.org/wiki/AC_power", kind="encyclopedia"),
    dict(id="cite.wikipedia-heat-capacity", title="Wikipedia — Heat capacity", url="https://en.wikipedia.org/wiki/Heat_capacity", kind="encyclopedia"),
    dict(id="cite.wikipedia-biot", title="Wikipedia — Biot number", url="https://en.wikipedia.org/wiki/Biot_number", kind="encyclopedia"),
    dict(id="cite.wikipedia-thiele", title="Wikipedia — Thiele modulus", url="https://en.wikipedia.org/wiki/Thiele_modulus", kind="encyclopedia"),
    dict(id="cite.wikipedia-powertrain", title="Wikipedia — Powertrain", url="https://en.wikipedia.org/wiki/Powertrain", kind="encyclopedia"),
    dict(id="cite.wikipedia-reynolds", title="Wikipedia — Reynolds number", url="https://en.wikipedia.org/wiki/Reynolds_number", kind="encyclopedia"),
    dict(id="cite.wikipedia-dh", title="Wikipedia — Denavit–Hartenberg parameters", url="https://en.wikipedia.org/wiki/Denavit%E2%80%93Hartenberg_parameters", kind="encyclopedia"),
]

CONCEPTS = [
    dict(id="concept.aero.induced_drag", name="Induced drag and AR", domain="Aerospace",
         blurb="Aspect ratio and Oswald efficiency set the lift-dependent drag penalty.",
         related_equations=["eq.aerospace.induced_drag", "eq.aerospace.aspect_ratio"],
         related_topics=["aerodynamics-fundamentals", "aircraft-performance"]),
    dict(id="concept.energy.renewable_flux", name="Renewable power flux models", domain="Energy",
         blurb="PV and wind convert irradiance or kinetic flux into electrical power estimates.",
         related_equations=["eq.energy.pv_power", "eq.energy.wind_power", "eq.energy.betz_limit"],
         related_topics=["renewables-storage-intro"]),
]

TOPIC_LINKS = {
    "aerodynamics-fundamentals": ["eq.aerospace.induced_drag", "eq.aerospace.aspect_ratio", "eq.aerospace.thrust_required"],
    "aircraft-performance": ["eq.aerospace.thrust_required", "eq.aerospace.endurance_prop", "eq.aerospace.aspect_ratio", "eq.aerospace.induced_drag"],
    "flight-mechanics-intro": ["eq.aerospace.induced_drag", "eq.aerospace.thrust_required"],
    "propulsion-intro": ["eq.aerospace.thrust_required", "eq.aerospace.endurance_prop"],
    "stability-margins": ["eq.controls.nyquist_encirclements", "eq.controls.rise_time_approx"],
    "pid-control": ["eq.controls.rise_time_approx"],
    "control-systems-overview": ["eq.controls.nyquist_encirclements"],
    "renewables-storage-intro": ["eq.energy.pv_power", "eq.energy.wind_power"],
    "energy-systems-overview": ["eq.energy.pv_power", "eq.energy.wind_power"],
    "power-grid-basics": ["eq.energy.pv_power"],
    "civil-engineering-overview": ["eq.civil.rankine_active", "eq.civil.chezy"],
    "open-channel-flow": ["eq.civil.chezy"],
    "statics-structures": ["eq.civil.rankine_active", "eq.math.dot_product", "eq.math.cross_product_mag"],
    "materials-overview": ["eq.materials.diffusivity_arrhenius", "eq.materials.hardness_vickers"],
    "materials-selection-intro": ["eq.materials.diffusivity_arrhenius"],
    "stress-strain-curves": ["eq.materials.hardness_vickers"],
    "numpy-arrays": ["eq.coding.broadcast_shape"],
    "python-basics": ["eq.coding.broadcast_shape"],
    "sympy-symbolic": ["eq.coding.sympy_subs_count"],
    "complex-numbers": ["eq.math.de_moivre"],
    "algebra-essentials": ["eq.math.binomial_theorem"],
    "trigonometry": ["eq.math.de_moivre"],
    "linear-algebra": ["eq.math.dot_product", "eq.math.cross_product_mag"],
    "vector-calculus": ["eq.math.dot_product", "eq.math.cross_product_mag"],
    "rc-rl-transients": ["eq.elec.rl_current"],
    "electrical-power": ["eq.elec.power_triangle"],
    "power-grid-basics": ["eq.elec.power_triangle"],
    "affinity-laws": ["eq.fluids.affinity_diameter"],
    "pump-curves": ["eq.fluids.affinity_diameter"],
    "ideal-gas": ["eq.thermo.cp_cv"],
    "first-law-thermo": ["eq.thermo.cp_cv"],
    "thermal-resistance": ["eq.heat.biot_number"],
    "fourier-conduction": ["eq.heat.biot_number"],
    "fuel-rod-conduction": ["eq.nuclear.linear_power_peak"],
    "two-phase-boiling-channel": ["eq.nuclear.linear_power_peak"],
    "reactors-intro": ["eq.chem.thiele_modulus"],
    "chemical-kinetics-intro": ["eq.chem.thiele_modulus"],
    "data-center-option-optimization": ["eq.datacenter.pue_category"],
    "data-center-thermal-loads-and-metrics": ["eq.datacenter.pue_category"],
    "automotive-powertrain-systems": ["eq.automotive.powertrain_efficiency"],
    "automotive-engineering-overview": ["eq.automotive.powertrain_efficiency"],
    "water-treatment-intro": ["eq.enviro.settling_velocity_stokes"],
    "requirements-interfaces": ["eq.systems.requirement_volatility_count"],
    "vehicle-requirements-architecture": ["eq.systems.requirement_volatility_count"],
    "mechatronics-overview": ["eq.mechatronics.pwm_average"],
    "embedded-control-loops": ["eq.mechatronics.pwm_average"],
    "robot-kinematics": ["eq.robotics.dh_a_alpha"],
    "reliability-overview": ["eq.reliability.binomial_reliability_demo"],
    "functional-safety-intro": ["eq.safety.sil_pfd_target"],
    "physiological-fluid-mechanics": ["eq.biomed.reynolds_vascular"],
    "manufacturing-overview": ["eq.mfg.scrap_cost"],
    "git-basics": ["eq.coding.git_diff_stat"],
    "distillation-intro": ["eq.petro.wallace_ideal_stage"],
    "hydrostatics": ["eq.fluids.hydrostatic", "eq.civil.hydrostatic_force_plane"],
}


def _ids(folder: Path) -> set[str]:
    out = set()
    for p in folder.glob("*.yaml"):
        d = yaml.safe_load(p.read_text(encoding="utf-8")) or {}
        if d.get("id"):
            out.add(d["id"])
    return out


def write_eq(spec, existing, latex_owners):
    eid = spec["id"]
    if eid in existing:
        return False
    key = re.sub(r"\s+", "", spec["latex"].lower())
    if key in latex_owners:
        print("skip latex dup", eid, "vs", latex_owners[key])
        return False
    topics_ok = {p.stem for p in (CONTENT / "topics").glob("*.md")}
    related = [t for t in (spec.get("related_topics") or []) if t in topics_ok]
    symbols = [{"symbol": s, "meaning": m, "si_unit": u} for s, m, u in (spec.get("symbols") or [])]
    doc = {
        "id": eid, "name": spec["name"], "domain": spec["domain"], "blurb": spec["blurb"],
        "latex": spec["latex"], "symbols": symbols, "assumptions": spec.get("assumptions") or [],
        "methodologies": spec.get("methodologies") or [], "harness_tools": [],
        "citations": [spec["cite"]] if spec.get("cite") else [], "related_topics": related,
        "canonical": True,
        "lifecycle": {"status": "reviewed", "reviewed_at": "2026-12-03", "review_notes": "Bulk wave-12 seed"},
    }
    (KNOWLEDGE / "equations" / f"{eid}.yaml").write_text(
        yaml.safe_dump(doc, sort_keys=False, allow_unicode=True), encoding="utf-8"
    )
    existing.add(eid)
    latex_owners[key] = eid
    return True


def main():
    existing_eq = set(load_equations())
    latex_owners = {}
    for eid, eq in load_equations().items():
        latex_owners[re.sub(r"\s+", "", (eq.get("latex") or "").lower())] = eid
    n_eq = sum(1 for s in EQUATIONS if write_eq(s, existing_eq, latex_owners))
    cite_ex = _ids(KNOWLEDGE / "citations")
    n_ci = 0
    for c in CITATIONS:
        if c["id"] in cite_ex:
            continue
        (KNOWLEDGE / "citations" / f"{c['id']}.yaml").write_text(
            yaml.safe_dump(c, sort_keys=False, allow_unicode=True), encoding="utf-8"
        )
        cite_ex.add(c["id"]); n_ci += 1
    con_ex = _ids(KNOWLEDGE / "concepts")
    n_co = 0
    for c in CONCEPTS:
        if c["id"] in con_ex:
            continue
        (KNOWLEDGE / "concepts" / f"{c['id']}.yaml").write_text(
            yaml.safe_dump(c, sort_keys=False, allow_unicode=True), encoding="utf-8"
        )
        con_ex.add(c["id"]); n_co += 1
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
                have.append(e); changed = True
        if changed:
            meta["equations"] = have
            path.write_text("---\n" + yaml.safe_dump(meta, sort_keys=False, allow_unicode=True) + "---" + body, encoding="utf-8")
            n_tp += 1
    print(f"wave12 equations={n_eq} citations={n_ci} concepts={n_co} topics_updated={n_tp}")


if __name__ == "__main__":
    main()
