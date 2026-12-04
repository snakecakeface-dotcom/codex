# -*- coding: utf-8 -*-
"""Fifth bulk knowledge wave — reactors, vibration, AC power, more aero/nuclear/chem."""
from __future__ import annotations

from pathlib import Path

import yaml

from codex_knowledge import CONTENT, KNOWLEDGE, load_equations


def E(**kw):
    return kw


EQUATIONS = [
    # Chemical / reactors / mass transfer
    E(id="eq.chem.cstr_design", name="CSTR design equation", domain="Chemical",
      latex=r"V=\frac{F_{A0}X}{-r_A}", blurb="Isothermal CSTR volume for conversion X.",
      symbols=[("V", "Reactor volume", "m^3"), ("F_{A0}", "Inlet molar flow A", "mol/s"),
               ("X", "Conversion", "1"), ("r_A", "Rate of A", "mol/(m^3*s)")],
      assumptions=["Steady single reaction", "Perfect mixing"],
      methodologies=["conservation-laws", "transport-phenomena"],
      related_topics=["reactors-intro", "energy-balances-process"],
      cite="cite.wikipedia-cstr"),
    E(id="eq.chem.pfr_design", name="PFR design equation", domain="Chemical",
      latex=r"V=F_{A0}\int_{0}^{X}\frac{dX}{-r_A}", blurb="Plug-flow volume integral for conversion X.",
      symbols=[("V", "Reactor volume", "m^3"), ("F_{A0}", "Inlet molar flow A", "mol/s"),
               ("X", "Conversion", "1"), ("r_A", "Rate of A", "mol/(m^3*s)")],
      assumptions=["Steady PFR", "No axial dispersion"],
      methodologies=["conservation-laws", "transport-phenomena"],
      related_topics=["reactors-intro"],
      cite="cite.wikipedia-pfr"),
    E(id="eq.chem.arrhenius", name="Arrhenius rate constant", domain="Chemical",
      latex=r"k=A e^{-E_a/(RT)}", blurb="Temperature dependence of a kinetic rate constant.",
      symbols=[("k", "Rate constant", "1"), ("A", "Pre-exponential", "1"), ("E_a", "Activation energy", "J/mol"),
               ("R", "Gas constant", "J/(mol*K)"), ("T", "Temperature", "K")],
      assumptions=["Elementary single-barrier model"],
      methodologies=["property-models", "transport-phenomena"],
      related_topics=["reactors-intro", "chemical-kinetics-intro"],
      cite="cite.wikipedia-arrhenius"),
    E(id="eq.chem.sherwood", name="Sherwood number", domain="Chemical",
      latex=r"\mathrm{Sh}=\frac{k_c L}{D_{AB}}", blurb="Convective mass-transfer coefficient dimensionless group.",
      symbols=[("Sh", "Sherwood number", "1"), ("k_c", "Mass-transfer coeff", "m/s"),
               ("L", "Length", "m"), ("D_{AB}", "Diffusivity", "m^2/s")],
      assumptions=["Defined with consistent characteristic length"],
      methodologies=["dimensional-analysis", "transport-phenomena"],
      related_topics=["fick-diffusion", "nusselt-correlations"],
      cite="cite.wikipedia-sherwood"),
    E(id="eq.chem.schmidt", name="Schmidt number", domain="Chemical",
      latex=r"\mathrm{Sc}=\frac{\nu}{D_{AB}}", blurb="Momentum vs mass diffusivity.",
      symbols=[("Sc", "Schmidt number", "1"), (r"\nu", "Kinematic viscosity", "m^2/s"),
               ("D_{AB}", "Diffusivity", "m^2/s")],
      assumptions=["Constant property reference state"],
      methodologies=["dimensional-analysis", "transport-phenomena"],
      related_topics=["fick-diffusion", "dimensional-analysis"],
      cite="cite.wikipedia-schmidt"),
    E(id="eq.chem.damkohler", name="Damköhler number", domain="Chemical",
      latex=r"\mathrm{Da}=\frac{\tau}{\tau_{\mathrm{rxn}}}", blurb="Residence time relative to reaction time.",
      symbols=[("Da", "Damköhler number", "1"), (r"\tau", "Residence time", "s"),
               (r"\tau_{\mathrm{rxn}}", "Reaction time scale", "s")],
      assumptions=["Single characteristic times chosen consistently"],
      methodologies=["dimensional-analysis", "transport-phenomena"],
      related_topics=["reactors-intro", "dimensional-analysis"],
      cite="cite.wikipedia-damkohler"),
    # Mechanical vibration / dynamics
    E(id="eq.mech.natural_frequency_mass_spring", name="Mass–spring natural frequency", domain="Mechanical",
      latex=r"\omega_n=\sqrt{\frac{k}{m}}", blurb="Undamped natural frequency of a 1-DOF oscillator.",
      symbols=[(r"\omega_n", "Natural frequency", "rad/s"), ("k", "Stiffness", "N/m"), ("m", "Mass", "kg")],
      assumptions=["Linear spring", "No damping in ωn definition"],
      methodologies=["lumped-dynamics"],
      related_topics=["vibrations-intro", "robot-dynamics", "vehicle-dynamics-chassis"],
      cite="cite.wikipedia-harmonic-oscillator"),
    E(id="eq.mech.damping_ratio", name="Viscous damping ratio", domain="Mechanical",
      latex=r"\zeta=\frac{c}{2\sqrt{km}}", blurb="Damping relative to critical damping.",
      symbols=[(r"\zeta", "Damping ratio", "1"), ("c", "Damping coeff", "N*s/m"),
               ("k", "Stiffness", "N/m"), ("m", "Mass", "kg")],
      assumptions=["Linear viscous damper"],
      methodologies=["lumped-dynamics", "feedback-control"],
      related_topics=["vibrations-intro", "pid-control", "transfer-functions"],
      cite="cite.wikipedia-damping-ratio"),
    E(id="eq.mech.transmissibility", name="Force transmissibility (approx)", domain="Mechanical",
      latex=r"TR=\sqrt{\frac{1+(2\zeta r)^{2}}{(1-r^{2})^{2}+(2\zeta r)^{2}}}", blurb="Steady force transmissibility vs frequency ratio r=ω/ωn.",
      symbols=[("TR", "Transmissibility", "1"), (r"\zeta", "Damping ratio", "1"), ("r", "Frequency ratio", "1")],
      assumptions=["Forced 1-DOF base/force model as stated"],
      methodologies=["lumped-dynamics"],
      related_topics=["vibrations-intro"],
      cite="cite.wikipedia-vibration-isolation"),
    E(id="eq.mech.impulse_momentum", name="Impulse–momentum", domain="Mechanical",
      latex=r"\int F\,dt=\Delta p", blurb="Linear impulse equals change in momentum.",
      symbols=[("F", "Force", "N"), ("p", "Momentum", "kg*m/s")],
      assumptions=["Resultant external force on the system"],
      methodologies=["conservation-laws", "lumped-dynamics"],
      related_topics=["continuum-and-properties", "vehicle-dynamics-chassis", "robot-dynamics"],
      cite="cite.wikipedia-impulse"),
    # Electrical / power systems
    E(id="eq.elec.three_phase_power", name="Three-phase active power", domain="Electrical",
      latex=r"P=\sqrt{3}\,V_L I_L\cos\phi", blurb="Balanced three-phase real power from line quantities.",
      symbols=[("P", "Active power", "W"), ("V_L", "Line voltage", "V"), ("I_L", "Line current", "A"),
               (r"\phi", "Phase angle", "rad")],
      assumptions=["Balanced sinusoidal steady state"],
      methodologies=["circuit-analysis"],
      related_topics=["electrical-power", "power-grid-basics", "ac-phasors"],
      cite="cite.wikipedia-three-phase"),
    E(id="eq.elec.power_factor", name="Power factor", domain="Electrical",
      latex=r"\mathrm{pf}=\cos\phi=\frac{P}{S}", blurb="Real power over apparent power.",
      symbols=[("pf", "Power factor", "1"), (r"\phi", "Phase angle", "rad"), ("P", "Real power", "W"),
               ("S", "Apparent power", "V*A")],
      assumptions=["Sinusoidal single-frequency phasors"],
      methodologies=["circuit-analysis"],
      related_topics=["electrical-power", "ac-phasors", "power-grid-basics"],
      cite="cite.wikipedia-power-factor"),
    E(id="eq.elec.transformer_ratio", name="Ideal transformer ratio", domain="Electrical",
      latex=r"\frac{V_p}{V_s}=\frac{N_p}{N_s}", blurb="Primary/secondary voltage equals turns ratio.",
      symbols=[("V_p", "Primary voltage", "V"), ("V_s", "Secondary voltage", "V"),
               ("N_p", "Primary turns", "1"), ("N_s", "Secondary turns", "1")],
      assumptions=["Ideal transformer"],
      methodologies=["circuit-analysis", "network-analogy"],
      related_topics=["power-grid-basics", "transformers-intro", "electrical-power"],
      cite="cite.wikipedia-transformer"),
    E(id="eq.elec.skin_depth", name="Electromagnetic skin depth", domain="Electrical",
      latex=r"\delta=\sqrt{\frac{2\rho}{\omega\mu}}", blurb="1/e field penetration depth in a good conductor.",
      symbols=[(r"\delta", "Skin depth", "m"), (r"\rho", "Resistivity", "ohm*m"),
               (r"\omega", "Angular frequency", "rad/s"), (r"\mu", "Permeability", "H/m")],
      assumptions=["Good-conductor approximation"],
      methodologies=["continuum-fields", "circuit-analysis"],
      related_topics=["ac-phasors", "electromagnetics-intro"],
      cite="cite.wikipedia-skin-effect"),
    # Aerospace / propulsion extras
    E(id="eq.aerospace.isp", name="Specific impulse", domain="Aerospace",
      latex=r"I_{\mathrm{sp}}=\frac{F}{\dot{m}g_0}", blurb="Thrust per unit weight-flow of propellant.",
      symbols=[(r"I_{\mathrm{sp}}", "Specific impulse", "s"), ("F", "Thrust", "N"),
               (r"\dot{m}", "Mass flow", "kg/s"), ("g_0", "Standard gravity", "m/s^2")],
      assumptions=["Defined with standard g0"],
      methodologies=["conservation-laws", "thermodynamic-cycles"],
      related_topics=["propulsion-intro", "aerospace-overview"],
      cite="cite.wikipedia-isp"),
    E(id="eq.aerospace.range_breguet", name="Breguet range (jet form)", domain="Aerospace",
      latex=r"R=\frac{V}{c}\frac{L}{D}\ln\frac{W_i}{W_f}", blurb="Cruise range estimate for a jet with constant L/D.",
      symbols=[("R", "Range", "m"), ("V", "Speed", "m/s"), ("c", "Thrust-specific fuel consumption", "1/s"),
               ("L", "Lift", "N"), ("D", "Drag", "N"), ("W_i", "Initial weight", "N"), ("W_f", "Final weight", "N")],
      assumptions=["Constant altitude/speed cruise idealization"],
      methodologies=["lumped-dynamics", "techno-economic-analysis"],
      related_topics=["flight-mechanics-intro", "aerospace-overview", "propulsion-intro"],
      cite="cite.wikipedia-breguet"),
    E(id="eq.aerospace.stall_speed", name="Stall speed", domain="Aerospace",
      latex=r"V_s=\sqrt{\frac{2W}{\rho S C_{L,\max}}}", blurb="Minimum steady level-flight speed at CLmax.",
      symbols=[("V_s", "Stall speed", "m/s"), ("W", "Weight", "N"), (r"\rho", "Air density", "kg/m^3"),
               ("S", "Wing area", "m^2"), (r"C_{L,\max}", "Max lift coeff", "1")],
      assumptions=["Level unaccelerated flight"],
      methodologies=["lumped-dynamics", "dimensional-analysis"],
      related_topics=["flight-mechanics-intro", "aircraft-stability-control"],
      cite="cite.wikipedia-stall"),
    # Nuclear / radiation extras
    E(id="eq.nuclear.activity", name="Radioactivity (activity)", domain="Nuclear",
      latex=r"A=\lambda N", blurb="Decays per unit time equals decay constant times number of nuclei.",
      symbols=[("A", "Activity", "Bq"), (r"\lambda", "Decay constant", "1/s"), ("N", "Number of nuclei", "1")],
      assumptions=["Exponential decay law"],
      methodologies=["nuclear-methods"],
      related_topics=["radioactivity-decay", "atomic-nucleus", "decay-heat-intro"],
      cite="cite.wikipedia-activity"),
    E(id="eq.nuclear.half_life", name="Half-life", domain="Nuclear",
      latex=r"t_{1/2}=\frac{\ln 2}{\lambda}", blurb="Time for activity/number to fall by half.",
      symbols=[(r"t_{1/2}", "Half-life", "s"), (r"\lambda", "Decay constant", "1/s")],
      assumptions=["Single exponential mode"],
      methodologies=["nuclear-methods"],
      related_topics=["radioactivity-decay", "decay-heat-intro"],
      cite="cite.wikipedia-half-life"),
    E(id="eq.nuclear.buckling_bare", name="Bare-reactor geometric buckling (sphere)", domain="Nuclear",
      latex=r"B_g^{2}=\left(\frac{\pi}{R}\right)^{2}", blurb="Lowest-mode geometric buckling for a bare sphere.",
      symbols=[("B_g", "Geometric buckling", "1/m"), ("R", "Extrapolated radius", "m")],
      assumptions=["One-group diffusion bare reactor"],
      methodologies=["nuclear-methods", "continuum-fields"],
      related_topics=["criticality-intro", "neutron-moderation"],
      cite="cite.wikipedia-buckling"),
    # Controls / signal
    E(id="eq.controls.bandwidth_approx", name="Closed-loop bandwidth proxy", domain="Controls",
      latex=r"\omega_b\approx\omega_n\sqrt{1-2\zeta^{2}+\sqrt{2-4\zeta^{2}+4\zeta^{4}}}",
      blurb="Approximate −3 dB bandwidth for a second-order prototype.",
      symbols=[(r"\omega_b", "Bandwidth", "rad/s"), (r"\omega_n", "Natural frequency", "rad/s"),
               (r"\zeta", "Damping ratio", "1")],
      assumptions=["Standard second-order closed-loop form"],
      methodologies=["feedback-control"],
      related_topics=["transfer-functions", "stability-margins", "pid-control"],
      cite="cite.wikipedia-bandwidth"),
    E(id="eq.controls.sensitivity_fn", name="Sensitivity function", domain="Controls",
      latex=r"S=\frac{1}{1+L}", blurb="Output sensitivity to disturbances given loop gain L.",
      symbols=[("S", "Sensitivity", "1"), ("L", "Loop gain", "1")],
      assumptions=["Unity-feedback SISO"],
      methodologies=["feedback-control"],
      related_topics=["stability-margins", "transfer-functions", "control-systems-overview"],
      cite="cite.wikipedia-sensitivity-control"),
    # Energy storage / batteries
    E(id="eq.energy.battery_energy", name="Battery stored energy", domain="Energy",
      latex=r"E=Q\,V_{\mathrm{nom}}", blurb="Capacity times nominal voltage as energy proxy.",
      symbols=[("E", "Energy", "J"), ("Q", "Charge capacity", "C"), (r"V_{\mathrm{nom}}", "Nominal voltage", "V")],
      assumptions=["Constant nominal voltage approximation"],
      methodologies=["techno-economic-analysis", "circuit-analysis"],
      related_topics=["renewables-storage-intro", "energy-systems-overview", "automotive-powertrain-systems"],
      cite="cite.wikipedia-battery"),
    E(id="eq.energy.levelized_storage_cost", name="Simple storage LCOS idea", domain="Energy",
      latex=r"\mathrm{LCOS}=\frac{C_{\mathrm{cap}}+C_{\mathrm{om}}}{E_{\mathrm{throughput}}}",
      blurb="Cost per unit energy cycled through storage.",
      symbols=[("LCOS", "Levelized cost of storage", "1/J"), (r"C_{\mathrm{cap}}", "Capital cost", "1"),
               (r"C_{\mathrm{om}}", "O&M present cost", "1"), (r"E_{\mathrm{throughput}}", "Lifetime throughput", "J")],
      assumptions=["Costs discounted to same basis"],
      methodologies=["techno-economic-analysis"],
      related_topics=["renewables-storage-intro", "data-center-option-optimization", "data-center-techno-economic-analysis"],
      cite="cite.wikipedia-lcos"),
    # Materials failure
    E(id="eq.materials.von_mises", name="von Mises yield criterion", domain="Materials",
      latex=r"\sigma_v=\sqrt{\frac{(\sigma_1-\sigma_2)^{2}+(\sigma_2-\sigma_3)^{2}+(\sigma_3-\sigma_1)^{2}}{2}}",
      blurb="Equivalent stress for ductile yielding comparison to σy.",
      symbols=[(r"\sigma_v", "von Mises stress", "Pa"), (r"\sigma_1", "Principal stress 1", "Pa"),
               (r"\sigma_2", "Principal stress 2", "Pa"), (r"\sigma_3", "Principal stress 3", "Pa")],
      assumptions=["Isotropic ductile metal idealization"],
      methodologies=["structural-mechanics", "constitutive-relations"],
      related_topics=["stress-strain-curves", "materials-selection-intro", "strength-of-materials"],
      cite="cite.wikipedia-von-mises"),
    E(id="eq.materials.safety_factor", name="Factor of safety", domain="Materials",
      latex=r"n=\frac{\sigma_{\mathrm{allow}}}{\sigma_{\mathrm{working}}}", blurb="Allowable strength over working stress.",
      symbols=[("n", "Factor of safety", "1"), (r"\sigma_{\mathrm{allow}}", "Allowable stress", "Pa"),
               (r"\sigma_{\mathrm{working}}", "Working stress", "Pa")],
      assumptions=["Defined per code/material basis"],
      methodologies=["structural-mechanics", "risk-safety"],
      related_topics=["materials-selection-intro", "strength-of-materials", "engineering-safety-overview"],
      cite="cite.wikipedia-factor-safety"),
    # Environmental / water
    E(id="eq.env.weir_discharge", name="Rectangular weir discharge (idea)", domain="Environmental",
      latex=r"Q=C_d\frac{2}{3}b\sqrt{2g}\,H^{3/2}", blurb="Empirical weir flow vs head H.",
      symbols=[("Q", "Discharge", "m^3/s"), ("C_d", "Discharge coeff", "1"), ("b", "Crest width", "m"),
               ("g", "Gravity", "m/s^2"), ("H", "Head", "m")],
      assumptions=["Free discharge weir correlation regime"],
      methodologies=["dimensional-analysis", "transport-phenomena"],
      related_topics=["water-treatment-intro", "open-channel-flow", "environmental-engineering-overview"],
      cite="cite.wikipedia-weir"),
    # Coding / numerical
    E(id="eq.coding.newton_raphson", name="Newton–Raphson update", domain="Coding",
      latex=r"x_{k+1}=x_k-\frac{f(x_k)}{f'(x_k)}", blurb="Local root iteration using value and derivative.",
      symbols=[("x_k", "Iterate", "1"), ("f", "Residual function", "1")],
      assumptions=["f'≠0 near the root"],
      methodologies=["numerical-approximation", "computational-workflow"],
      related_topics=["numerical-methods", "testing-numerical-code", "sympy-symbolic"],
      cite="cite.wikipedia-newton"),
    E(id="eq.coding.trapezoid_rule", name="Trapezoidal rule", domain="Coding",
      latex=r"\int_a^b f\approx\frac{h}{2}\big(f(a)+2\sum f(x_i)+f(b)\big)", blurb="Composite trapezoidal quadrature.",
      symbols=[("h", "Panel width", "1"), ("a", "Lower limit", "1"), ("b", "Upper limit", "1")],
      assumptions=["Uniform panels"],
      methodologies=["numerical-approximation", "calculus-foundations"],
      related_topics=["numerical-methods", "integrals", "numpy-arrays"],
      cite="cite.wikipedia-trapezoidal"),
    # Systems / project
    E(id="eq.systems.spi", name="Schedule performance index", domain="Systems",
      latex=r"\mathrm{SPI}=\frac{\mathrm{EV}}{\mathrm{PV}}", blurb="Earned value over planned value.",
      symbols=[("SPI", "Schedule performance index", "1"), ("EV", "Earned value", "1"), ("PV", "Planned value", "1")],
      assumptions=["Consistent EVM baseline"],
      methodologies=["systems-engineering", "techno-economic-analysis"],
      related_topics=["systems-engineering-overview", "data-center-investment-case"],
      cite="cite.wikipedia-earned-value"),
    E(id="eq.systems.estimate_at_completion", name="EAC (CPI method)", domain="Systems",
      latex=r"\mathrm{EAC}=\frac{\mathrm{BAC}}{\mathrm{CPI}}", blurb="Estimate at completion using current cost performance.",
      symbols=[("EAC", "Estimate at completion", "1"), ("BAC", "Budget at completion", "1"),
               ("CPI", "Cost performance index", "1")],
      assumptions=["Future performance similar to past CPI"],
      methodologies=["systems-engineering", "techno-economic-analysis"],
      related_topics=["systems-engineering-overview", "data-center-techno-economic-analysis"],
      cite="cite.wikipedia-earned-value"),
]

CITATIONS = [
    dict(id="cite.wikipedia-cstr", title="Wikipedia — Continuous stirred-tank reactor", url="https://en.wikipedia.org/wiki/Continuous_stirred-tank_reactor", kind="encyclopedia"),
    dict(id="cite.wikipedia-pfr", title="Wikipedia — Plug flow reactor", url="https://en.wikipedia.org/wiki/Plug_flow_reactor_model", kind="encyclopedia"),
    dict(id="cite.wikipedia-arrhenius", title="Wikipedia — Arrhenius equation", url="https://en.wikipedia.org/wiki/Arrhenius_equation", kind="encyclopedia"),
    dict(id="cite.wikipedia-sherwood", title="Wikipedia — Sherwood number", url="https://en.wikipedia.org/wiki/Sherwood_number", kind="encyclopedia"),
    dict(id="cite.wikipedia-schmidt", title="Wikipedia — Schmidt number", url="https://en.wikipedia.org/wiki/Schmidt_number", kind="encyclopedia"),
    dict(id="cite.wikipedia-damkohler", title="Wikipedia — Damköhler numbers", url="https://en.wikipedia.org/wiki/Damk%C3%B6hler_numbers", kind="encyclopedia"),
    dict(id="cite.wikipedia-harmonic-oscillator", title="Wikipedia — Harmonic oscillator", url="https://en.wikipedia.org/wiki/Harmonic_oscillator", kind="encyclopedia"),
    dict(id="cite.wikipedia-damping-ratio", title="Wikipedia — Damping ratio", url="https://en.wikipedia.org/wiki/Damping_ratio", kind="encyclopedia"),
    dict(id="cite.wikipedia-vibration-isolation", title="Wikipedia — Vibration isolation", url="https://en.wikipedia.org/wiki/Vibration_isolation", kind="encyclopedia"),
    dict(id="cite.wikipedia-impulse", title="Wikipedia — Impulse (physics)", url="https://en.wikipedia.org/wiki/Impulse_(physics)", kind="encyclopedia"),
    dict(id="cite.wikipedia-three-phase", title="Wikipedia — Three-phase electric power", url="https://en.wikipedia.org/wiki/Three-phase_electric_power", kind="encyclopedia"),
    dict(id="cite.wikipedia-power-factor", title="Wikipedia — Power factor", url="https://en.wikipedia.org/wiki/Power_factor", kind="encyclopedia"),
    dict(id="cite.wikipedia-transformer", title="Wikipedia — Transformer", url="https://en.wikipedia.org/wiki/Transformer", kind="encyclopedia"),
    dict(id="cite.wikipedia-skin-effect", title="Wikipedia — Skin effect", url="https://en.wikipedia.org/wiki/Skin_effect", kind="encyclopedia"),
    dict(id="cite.wikipedia-isp", title="Wikipedia — Specific impulse", url="https://en.wikipedia.org/wiki/Specific_impulse", kind="encyclopedia"),
    dict(id="cite.wikipedia-breguet", title="Wikipedia — Breguet range equation", url="https://en.wikipedia.org/wiki/Range_(aeronautics)#Breguet_range_equation", kind="encyclopedia"),
    dict(id="cite.wikipedia-stall", title="Wikipedia — Stall (fluid dynamics)", url="https://en.wikipedia.org/wiki/Stall_(fluid_dynamics)", kind="encyclopedia"),
    dict(id="cite.wikipedia-activity", title="Wikipedia — Specific activity", url="https://en.wikipedia.org/wiki/Specific_activity", kind="encyclopedia"),
    dict(id="cite.wikipedia-half-life", title="Wikipedia — Half-life", url="https://en.wikipedia.org/wiki/Half-life", kind="encyclopedia"),
    dict(id="cite.wikipedia-buckling", title="Wikipedia — Buckling (nuclear)", url="https://en.wikipedia.org/wiki/Six_factor_formula", kind="encyclopedia"),
    dict(id="cite.wikipedia-bandwidth", title="Wikipedia — Bandwidth (signal processing)", url="https://en.wikipedia.org/wiki/Bandwidth_(signal_processing)", kind="encyclopedia"),
    dict(id="cite.wikipedia-sensitivity-control", title="Wikipedia — Sensitivity (control systems)", url="https://en.wikipedia.org/wiki/Sensitivity_(control_systems)", kind="encyclopedia"),
    dict(id="cite.wikipedia-battery", title="Wikipedia — Electric battery", url="https://en.wikipedia.org/wiki/Electric_battery", kind="encyclopedia"),
    dict(id="cite.wikipedia-lcos", title="Wikipedia — Levelized cost of energy", url="https://en.wikipedia.org/wiki/Levelized_cost_of_energy", kind="encyclopedia"),
    dict(id="cite.wikipedia-von-mises", title="Wikipedia — Von Mises yield criterion", url="https://en.wikipedia.org/wiki/Von_Mises_yield_criterion", kind="encyclopedia"),
    dict(id="cite.wikipedia-factor-safety", title="Wikipedia — Factor of safety", url="https://en.wikipedia.org/wiki/Factor_of_safety", kind="encyclopedia"),
    dict(id="cite.wikipedia-weir", title="Wikipedia — Weir", url="https://en.wikipedia.org/wiki/Weir", kind="encyclopedia"),
    dict(id="cite.wikipedia-newton", title="Wikipedia — Newton's method", url="https://en.wikipedia.org/wiki/Newton%27s_method", kind="encyclopedia"),
    dict(id="cite.wikipedia-trapezoidal", title="Wikipedia — Trapezoidal rule", url="https://en.wikipedia.org/wiki/Trapezoidal_rule", kind="encyclopedia"),
]

CONCEPTS = [
    dict(id="concept.chem.reactor_sizing", name="Ideal reactor sizing", domain="Chemical",
         blurb="CSTR/PFR design equations convert rate laws into volume for a target conversion.",
         related_equations=["eq.chem.cstr_design", "eq.chem.pfr_design", "eq.chem.arrhenius"],
         related_topics=["reactors-intro"]),
    dict(id="concept.mech.1dof_vibration", name="1-DOF vibration parameters", domain="Mechanical",
         blurb="ωn, ζ, and transmissibility characterize simple vibration isolation.",
         related_equations=["eq.mech.natural_frequency_mass_spring", "eq.mech.damping_ratio", "eq.mech.transmissibility"],
         related_topics=["vibrations-intro"]),
    dict(id="concept.elec.ac_power_quality", name="AC power and power factor", domain="Electrical",
         blurb="Three-phase power and pf connect phasor circuits to grid metrics.",
         related_equations=["eq.elec.three_phase_power", "eq.elec.power_factor", "eq.elec.transformer_ratio"],
         related_topics=["electrical-power", "power-grid-basics"]),
    dict(id="concept.materials.yield_safety", name="Yield and safety factors", domain="Materials",
         blurb="von Mises equivalent stress compared against allowable stress via n.",
         related_equations=["eq.materials.von_mises", "eq.materials.safety_factor"],
         related_topics=["materials-selection-intro", "strength-of-materials"]),
]

TOPIC_LINKS = {
    "reactors-intro": ["eq.chem.cstr_design", "eq.chem.pfr_design", "eq.chem.arrhenius", "eq.chem.damkohler"],
    "chemical-kinetics-intro": ["eq.chem.arrhenius", "eq.chem.damkohler"],
    "fick-diffusion": ["eq.chem.sherwood", "eq.chem.schmidt"],
    "dimensional-analysis": ["eq.chem.schmidt", "eq.chem.damkohler", "eq.chem.sherwood"],
    "vibrations-intro": ["eq.mech.natural_frequency_mass_spring", "eq.mech.damping_ratio", "eq.mech.transmissibility"],
    "vehicle-dynamics-chassis": ["eq.mech.natural_frequency_mass_spring", "eq.mech.impulse_momentum"],
    "robot-dynamics": ["eq.mech.natural_frequency_mass_spring", "eq.mech.impulse_momentum"],
    "electrical-power": ["eq.elec.three_phase_power", "eq.elec.power_factor", "eq.elec.transformer_ratio"],
    "power-grid-basics": ["eq.elec.three_phase_power", "eq.elec.power_factor", "eq.elec.transformer_ratio"],
    "ac-phasors": ["eq.elec.power_factor", "eq.elec.skin_depth"],
    "transformers-intro": ["eq.elec.transformer_ratio"],
    "electromagnetics-intro": ["eq.elec.skin_depth"],
    "propulsion-intro": ["eq.aerospace.isp", "eq.aerospace.range_breguet"],
    "flight-mechanics-intro": ["eq.aerospace.stall_speed", "eq.aerospace.range_breguet"],
    "aerospace-overview": ["eq.aerospace.isp", "eq.aerospace.stall_speed"],
    "radioactivity-decay": ["eq.nuclear.activity", "eq.nuclear.half_life"],
    "decay-heat-intro": ["eq.nuclear.activity", "eq.nuclear.half_life"],
    "criticality-intro": ["eq.nuclear.buckling_bare"],
    "transfer-functions": ["eq.controls.bandwidth_approx", "eq.controls.sensitivity_fn", "eq.mech.damping_ratio"],
    "stability-margins": ["eq.controls.sensitivity_fn", "eq.controls.bandwidth_approx"],
    "pid-control": ["eq.mech.damping_ratio", "eq.controls.bandwidth_approx"],
    "renewables-storage-intro": ["eq.energy.battery_energy", "eq.energy.levelized_storage_cost"],
    "energy-systems-overview": ["eq.energy.battery_energy"],
    "data-center-option-optimization": ["eq.energy.levelized_storage_cost"],
    "data-center-techno-economic-analysis": ["eq.energy.levelized_storage_cost", "eq.systems.estimate_at_completion"],
    "stress-strain-curves": ["eq.materials.von_mises"],
    "materials-selection-intro": ["eq.materials.von_mises", "eq.materials.safety_factor"],
    "strength-of-materials": ["eq.materials.von_mises", "eq.materials.safety_factor"],
    "engineering-safety-overview": ["eq.materials.safety_factor"],
    "water-treatment-intro": ["eq.env.weir_discharge"],
    "open-channel-flow": ["eq.env.weir_discharge"],
    "numerical-methods": ["eq.coding.newton_raphson", "eq.coding.trapezoid_rule"],
    "integrals": ["eq.coding.trapezoid_rule"],
    "testing-numerical-code": ["eq.coding.newton_raphson"],
    "systems-engineering-overview": ["eq.systems.spi", "eq.systems.estimate_at_completion"],
    "data-center-investment-case": ["eq.systems.spi", "eq.systems.estimate_at_completion"],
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
            "review_notes": "Bulk wave-5 seed",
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
    missing_topics = []
    for tid, eids in TOPIC_LINKS.items():
        path = CONTENT / "topics" / f"{tid}.md"
        if not path.exists():
            missing_topics.append(tid)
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
    if missing_topics:
        print("missing topics:", ", ".join(missing_topics))

    print(f"wave5 equations={n_eq} citations={n_ci} concepts={n_co} topics_updated={n_tp}")


if __name__ == "__main__":
    main()
