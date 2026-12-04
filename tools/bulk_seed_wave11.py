# -*- coding: utf-8 -*-
"""Wave 11 — deepen 3-eq topics + thin domains."""
from __future__ import annotations

from pathlib import Path
import re
import yaml
from codex_knowledge import CONTENT, KNOWLEDGE, load_equations


def E(**kw):
    return kw


EQUATIONS = [
    # Computational
    E(id="eq.comp.upwind_idea", name="First-order upwind flux", domain="Computational",
      latex=r"F_{i+1/2}=u^{+}phi_i+u^{-}phi_{i+1}", blurb="Upwind face flux using flow-direction switching.",
      symbols=[("F", "Face flux", "1"), ("u", "Velocity", "m/s"), (r"\phi", "Transported scalar", "1")],
      assumptions=["1D advection schematic"],
      methodologies=["numerical-approximation", "computational-workflow"],
      related_topics=["cfd-intro", "computational-engineering-overview"],
      cite="cite.wikipedia-upwind"),
    E(id="eq.comp.y_plus", name="Wall y+", domain="Computational",
      latex=r"y^{+}=\frac{u_{\tau}y}{\nu}", blurb="Dimensionless wall distance for turbulence near-wall resolution.",
      symbols=[(r"y^{+}", "Wall units", "1"), (r"u_{\tau}", "Friction velocity", "m/s"), ("y", "Wall distance", "m"),
               (r"\nu", "Kinematic viscosity", "m^2/s")],
      assumptions=["Local equilibrium wall scaling"],
      methodologies=["numerical-approximation", "dimensional-analysis"],
      related_topics=["cfd-intro", "computational-engineering-overview", "reynolds-number"],
      cite="cite.wikipedia-law-wall"),
    E(id="eq.comp.element_stiffness", name="Linear spring FEA analogy", domain="Computational",
      latex=r"\{f\}=[k]\{u\}", blurb="Element force–displacement relation in discrete structural FEA.",
      symbols=[("f", "Nodal forces", "N"), ("k", "Stiffness matrix", "N/m"), ("u", "Nodal displacements", "m")],
      assumptions=["Linear elastic element"],
      methodologies=["numerical-approximation", "structural-mechanics"],
      related_topics=["fea-intro", "computational-engineering-overview", "strength-of-materials"],
      cite="cite.wikipedia-fea"),
    # Mechatronics
    E(id="eq.mechatronics.gear_ratio", name="Gear ratio", domain="Mechatronics",
      latex=r"i=\frac{\omega_{\mathrm{in}}}{\omega_{\mathrm{out}}}=\frac{T_{\mathrm{out}}}{T_{\mathrm{in}}}",
      blurb="Speed ratio equals inverse torque ratio (ideal gears).",
      symbols=[("i", "Gear ratio", "1"), (r"\omega", "Angular speed", "rad/s"), ("T", "Torque", "N*m")],
      assumptions=["Ideal meshing", "No losses"],
      methodologies=["lumped-dynamics", "systems-engineering"],
      related_topics=["mechatronics-overview", "sensors-actuators", "embedded-control-loops"],
      cite="cite.wikipedia-gear"),
    E(id="eq.mechatronics.servo_error", name="Servo tracking error", domain="Mechatronics",
      latex=r"e=r-y", blurb="Command minus measured output.",
      symbols=[("e", "Error", "1"), ("r", "Reference", "1"), ("y", "Output", "1")],
      assumptions=["Unity feedback measurement"],
      methodologies=["feedback-control"],
      related_topics=["embedded-control-loops", "mechatronics-overview", "pid-control"],
      cite="cite.wikipedia-pid"),
    E(id="eq.mechatronics.stepper_angle", name="Stepper step angle", domain="Mechatronics",
      latex=r"\theta_{\mathrm{step}}=\frac{360^{\circ}}{N_{\mathrm{steps}}}", blurb="Full-step angle from steps per revolution.",
      symbols=[(r"\theta_{\mathrm{step}}", "Step angle", "deg"), (r"N_{\mathrm{steps}}", "Steps per rev", "1")],
      assumptions=["Full-step mode"],
      methodologies=["circuit-analysis", "systems-engineering"],
      related_topics=["sensors-actuators", "mechatronics-overview"],
      cite="cite.wikipedia-stepper"),
    # Petrochemical
    E(id="eq.petro.rachford_rice", name="Rachford–Rice flash", domain="Petrochemical",
      latex=r"\sum_i\frac{z_i(K_i-1)}{1+\psi(K_i-1)}=0", blurb="Solve vapor fraction ψ in an isothermal flash.",
      symbols=[("z_i", "Feed mole fraction", "1"), ("K_i", "K-value", "1"), (r"\psi", "Vapor fraction", "1")],
      assumptions=["Isothermal flash", "Known K-values"],
      methodologies=["property-models", "conservation-laws"],
      related_topics=["distillation-intro", "petrochemical-overview"],
      cite="cite.wikipedia-flash"),
    E(id="eq.petro.heat_of_vaporization_balance", name="Simple vaporizer duty", domain="Petrochemical",
      latex=r"Q=\dot{m}\,\Delta h_{\mathrm{vap}}", blurb="Heat rate to vaporize mass flow at latent enthalpy.",
      symbols=[("Q", "Heat rate", "W"), (r"\dot{m}", "Mass flow", "kg/s"), (r"\Delta h_{\mathrm{vap}}", "Latent heat", "J/kg")],
      assumptions=["Complete vaporization", "Neglected sensible heat"],
      methodologies=["conservation-laws", "thermodynamic-cycles"],
      related_topics=["distillation-intro", "petrochemical-overview", "steam-tables"],
      cite="cite.wikipedia-enthalpy"),
    # Reliability
    E(id="eq.reliability.weibull_cdf", name="Weibull CDF", domain="Reliability",
      latex=r"F(t)=1-e^{-(t/\eta)^{\beta}}", blurb="Failure probability for Weibull lifetime.",
      symbols=[("F", "CDF", "1"), ("t", "Time", "s"), (r"\eta", "Scale", "s"), (r"\beta", "Shape", "1")],
      assumptions=["Two-parameter Weibull"],
      methodologies=["reliability-methods"],
      related_topics=["failure-distributions", "reliability-overview"],
      cite="cite.wikipedia-weibull"),
    E(id="eq.reliability.mttf_exponential", name="MTTF exponential", domain="Reliability",
      latex=r"\mathrm{MTTF}=\frac{1}{\lambda}", blurb="Mean time to failure for constant hazard.",
      symbols=[("MTTF", "Mean time to failure", "s"), (r"\lambda", "Failure rate", "1/s")],
      assumptions=["Non-repairable exponential item"],
      methodologies=["reliability-methods"],
      related_topics=["reliability-overview", "failure-distributions"],
      cite="cite.wikipedia-mtbf"),
    # Biomedical
    E(id="eq.biomed.young_laplace", name="Young–Laplace pressure", domain="Biomedical",
      latex=r"\Delta P=\sigma\left(\frac{1}{R_1}+\frac{1}{R_2}\right)", blurb="Pressure jump across a curved interface.",
      symbols=[(r"\Delta P", "Pressure jump", "Pa"), (r"\sigma", "Surface tension", "N/m"),
               ("R_1", "Radius 1", "m"), ("R_2", "Radius 2", "m")],
      assumptions=["Static interface"],
      methodologies=["continuum-fields", "constitutive-relations"],
      related_topics=["biomechanics", "physiological-fluid-mechanics", "biomedical-engineering-overview"],
      cite="cite.wikipedia-young-laplace"),
    E(id="eq.biomed.strain_gauge", name="Strain-gauge factor", domain="Biomedical",
      latex=r"GF=\frac{\Delta R/R}{\varepsilon}", blurb="Fractional resistance change per strain.",
      symbols=[("GF", "Gauge factor", "1"), ("R", "Resistance", "ohm"), (r"\varepsilon", "Strain", "1")],
      assumptions=["Linear gauge response"],
      methodologies=["circuit-analysis", "constitutive-relations"],
      related_topics=["biomedical-instrumentation", "biomechanics", "sensors-actuators"],
      cite="cite.wikipedia-strain-gauge"),
    E(id="eq.biomed.allometric_idea", name="Allometric scaling", domain="Biomedical",
      latex=r"Y=a M^{b}", blurb="Power-law scaling of physiologic quantity Y with body mass.",
      symbols=[("Y", "Quantity", "1"), ("a", "Prefactor", "1"), ("M", "Body mass", "kg"), ("b", "Exponent", "1")],
      assumptions=["Empirical species/cohort fit"],
      methodologies=["dimensional-analysis"],
      related_topics=["biomedical-engineering-overview", "biomechanics"],
      cite="cite.wikipedia-allometry"),
    # Safety
    E(id="eq.safety.far_field_overpressure_idea", name="Blast scaled distance", domain="Safety",
      latex=r"Z=\frac{R}{W^{1/3}}", blurb="Hopkinson–Cranz scaled distance for blast charts.",
      symbols=[("Z", "Scaled distance", "m/kg^{1/3}"), ("R", "Range", "m"), ("W", "TNT-equivalent mass", "kg")],
      assumptions=["Free-field hemispherical charts"],
      methodologies=["risk-safety", "dimensional-analysis"],
      related_topics=["hazard-analysis-intro", "engineering-safety-overview", "process-safety-petro"],
      cite="cite.wikipedia-blast"),
    E(id="eq.safety.hazop_risk_score", name="HAZOP risk score", domain="Safety",
      latex=r"RS=L\times C", blurb="Likelihood times consequence score for a deviation.",
      symbols=[("RS", "Risk score", "1"), ("L", "Likelihood", "1"), ("C", "Consequence", "1")],
      assumptions=["Defined ordinal scales"],
      methodologies=["risk-safety"],
      related_topics=["hazard-analysis-intro", "process-safety-petro", "engineering-safety-overview"],
      cite="cite.wikipedia-hazop"),
    # Robotics
    E(id="eq.robotics.trajectory_lerp", name="Linear pose interpolation", domain="Robotics",
      latex=r"p(s)=(1-s)p_0+s p_1", blurb="Straight-line interpolation between waypoints.",
      symbols=[("p", "Position", "m"), ("s", "Path parameter", "1")],
      assumptions=["Euclidean task space"],
      methodologies=["optimization-simulation", "systems-engineering"],
      related_topics=["motion-planning-intro", "robot-kinematics", "robotics-overview"],
      cite="cite.wikipedia-motion-planning"),
    E(id="eq.robotics.joint_limit", name="Joint limit inequality", domain="Robotics",
      latex=r"q_{\min}\le q\le q_{\max}", blurb="Configuration must stay inside joint limits.",
      symbols=[("q", "Joint angle", "rad")],
      assumptions=["Independent joint bounds"],
      methodologies=["systems-engineering", "optimization-simulation"],
      related_topics=["robot-kinematics", "motion-planning-intro", "robotics-overview"],
      cite="cite.wikipedia-forward-kinematics"),
    # Manufacturing
    E(id="eq.mfg.layer_time_am", name="AM layer time", domain="Manufacturing",
      latex=r"t_{\mathrm{layer}}=\frac{A_{\mathrm{slice}}}{v\,w}", blurb="Approximate hatch time for a slice area.",
      symbols=[(r"t_{\mathrm{layer}}", "Layer time", "s"), (r"A_{\mathrm{slice}}", "Slice area", "m^2"),
               ("v", "Scan speed", "m/s"), ("w", "Hatch width", "m")],
      assumptions=["Continuous hatch coverage"],
      methodologies=["manufacturing-process"],
      related_topics=["additive-manufacturing-intro", "manufacturing-overview"],
      cite="cite.wikipedia-additive"),
    E(id="eq.mfg.cpk_def", name="Process capability Cpk", domain="Manufacturing",
      latex=r"C_{pk}=\min\!\left(\frac{USL-\mu}{3\sigma},\frac{\mu-LSL}{3\sigma}\right)",
      blurb="Capability index relative to nearest specification limit.",
      symbols=[(r"C_{pk}", "Capability index", "1"), ("USL", "Upper spec", "1"), ("LSL", "Lower spec", "1"),
               (r"\mu", "Mean", "1"), (r"\sigma", "Std-dev", "1")],
      assumptions=["Approximately normal, stable process"],
      methodologies=["manufacturing-process", "reliability-methods"],
      related_topics=["process-capability", "automotive-manufacturing-quality", "manufacturing-overview"],
      cite="cite.wikipedia-process-capability"),
    # Systems / coding thin
    E(id="eq.systems.test_escape_rate", name="Defect escape rate", domain="Systems",
      latex=r"E=\frac{N_{\mathrm{field}}}{N_{\mathrm{field}}+N_{\mathrm{found}}}", blurb="Field defects over field+test-found defects.",
      symbols=[("E", "Escape rate", "1"), (r"N_{\mathrm{field}}", "Field defects", "1"),
               (r"N_{\mathrm{found}}", "Test-found defects", "1")],
      assumptions=["Consistent defect taxonomy"],
      methodologies=["systems-engineering", "reliability-methods"],
      related_topics=["verification-validation", "vehicle-validation-testing", "vehicle-requirements-architecture"],
      cite="cite.wikipedia-vv"),
    E(id="eq.coding.complexity_loop", name="Nested loop complexity", domain="Coding",
      latex=r"T(n)=\Theta(n^{2})", blurb="Two nested linear loops over n.",
      symbols=[("T", "Time", "1"), ("n", "Input size", "1")],
      assumptions=["Constant work per inner iteration"],
      methodologies=["computational-workflow"],
      related_topics=["python-functions-modules", "numpy-arrays", "calling-engineering-harness"],
      cite="cite.wikipedia-big-o"),
    E(id="eq.coding.unit_test_pass_rate", name="Unit-test pass rate", domain="Coding",
      latex=r"P=\frac{N_{\mathrm{pass}}}{N_{\mathrm{tests}}}", blurb="Passed tests over total tests.",
      symbols=[("P", "Pass rate", "1"), (r"N_{\mathrm{pass}}", "Passed", "1"), (r"N_{\mathrm{tests}}", "Total", "1")],
      assumptions=["Defined suite"],
      methodologies=["computational-workflow", "systems-engineering"],
      related_topics=["testing-numerical-code", "git-basics", "jupyter-notebooks", "calling-engineering-harness"],
      cite="cite.wikipedia-unit-test"),
    # Mechanical thin topics
    E(id="eq.thermo.first_law_closed", name="Closed-system first law", domain="Mechanical",
      latex=r"\Delta U=Q-W", blurb="Internal energy change equals heat minus work (sign convention as stated).",
      symbols=[(r"\Delta U", "Internal energy change", "J"), ("Q", "Heat", "J"), ("W", "Work", "J")],
      assumptions=["Closed system", "Chosen work/heat sign convention"],
      methodologies=["conservation-laws", "thermodynamic-cycles"],
      related_topics=["first-law-thermo", "energy-balances-process", "second-law-thermo"],
      cite="cite.wikipedia-first-law"),
    E(id="eq.fluids.colebrook_idea", name="Colebrook–White implicit f", domain="Mechanical",
      latex=r"\frac{1}{\sqrt{f}}=-2\log_{10}\!\left(\frac{\varepsilon/D}{3.7}+\frac{2.51}{\mathrm{Re}\sqrt{f}}\right)",
      blurb="Implicit turbulent friction-factor relation.",
      symbols=[("f", "Darcy friction factor", "1"), (r"\varepsilon", "Roughness", "m"), ("D", "Diameter", "m"),
               (r"\mathrm{Re}", "Reynolds number", "1")],
      assumptions=["Fully developed turbulent pipe flow"],
      methodologies=["dimensionless-correlations", "transport-phenomena"],
      related_topics=["friction-factor", "darcy-weisbach", "reynolds-number"],
      cite="cite.wikipedia-colebrook"),
    E(id="eq.fluids.manometer", name="Manometer height", domain="Mechanical",
      latex=r"\Delta p=\rho g h", blurb="Pressure difference from manometer column height.",
      symbols=[(r"\Delta p", "Pressure difference", "Pa"), (r"\rho", "Fluid density", "kg/m^3"),
               ("g", "Gravity", "m/s^2"), ("h", "Height", "m")],
      assumptions=["Hydrostatic column", "Same fluid"],
      methodologies=["conservation-laws", "continuum-fields"],
      related_topics=["hydrostatics", "continuum-and-properties"],
      cite="cite.wikipedia-manometer"),
    # Electrical thin
    E(id="eq.elec.rc_step_voltage", name="RC charging voltage", domain="Electrical",
      latex=r"v(t)=V(1-e^{-t/(RC)})", blurb="Series RC capacitor voltage toward step V.",
      symbols=[("v", "Voltage", "V"), ("V", "Step amplitude", "V"), ("R", "Resistance", "ohm"),
               ("C", "Capacitance", "F"), ("t", "Time", "s")],
      assumptions=["Zero initial capacitor voltage", "Ideal step"],
      methodologies=["circuit-analysis", "lumped-dynamics"],
      related_topics=["rc-rl-transients", "capacitors-inductors", "charge-current-voltage"],
      cite="cite.wikipedia-rc"),
    E(id="eq.elec.current_density", name="Current density", domain="Electrical",
      latex=r"J=\frac{I}{A}", blurb="Current per unit cross-sectional area.",
      symbols=[("J", "Current density", "A/m^2"), ("I", "Current", "A"), ("A", "Area", "m^2")],
      assumptions=["Uniform current over A"],
      methodologies=["continuum-fields", "circuit-analysis"],
      related_topics=["charge-current-voltage", "electromagnetics-intro", "ohms-law"],
      cite="cite.wikipedia-current-density"),
    # Nuclear thin
    E(id="eq.nuclear.mass_defect", name="Mass defect", domain="Nuclear",
      latex=r"\Delta m=Z m_p+(A-Z)m_n-m_{\mathrm{nucleus}}", blurb="Nucleon mass sum minus nuclear mass.",
      symbols=[(r"\Delta m", "Mass defect", "kg"), ("Z", "Proton number", "1"), ("A", "Mass number", "1")],
      assumptions=["Rest masses in consistent units"],
      methodologies=["nuclear-methods"],
      related_topics=["atomic-nucleus", "fission-basics"],
      cite="cite.wikipedia-binding-energy"),
    E(id="eq.nuclear.decay_chain_bateman_idea", name="Parent–daughter activity idea", domain="Nuclear",
      latex=r"A_2(t)=\lambda_2 N_2(t)", blurb="Daughter activity from its inventory in a decay chain.",
      symbols=[("A_2", "Daughter activity", "Bq"), (r"\lambda_2", "Daughter decay constant", "1/s"),
               ("N_2", "Daughter nuclei", "1")],
      assumptions=["Defined chain inventories"],
      methodologies=["nuclear-methods"],
      related_topics=["radioactivity-decay", "decay-heat-intro"],
      cite="cite.wikipedia-activity"),
    E(id="eq.nuclear.conduction_cylinder", name="Radial conduction (cylinder)", domain="Nuclear",
      latex=r"q_r=-k\,2\pi r L\frac{dT}{dr}", blurb="Radial heat flow through a cylindrical shell.",
      symbols=[("q_r", "Heat flow", "W"), ("k", "Conductivity", "W/(m*K)"), ("r", "Radius", "m"),
               ("L", "Length", "m"), ("T", "Temperature", "K")],
      assumptions=["1D radial steady conduction"],
      methodologies=["transport-phenomena", "nuclear-methods"],
      related_topics=["fuel-rod-conduction", "fourier-conduction"],
      cite="cite.wikipedia-heat-conduction"),
    # Math / coding / env / auto / DC / energy / materials / civil
    E(id="eq.math.complex_modulus", name="Complex modulus", domain="Mathematics",
      latex=r"|z|=\sqrt{x^{2}+y^{2}}", blurb="Magnitude of z=x+iy.",
      symbols=[("z", "Complex number", "1"), ("x", "Real part", "1"), ("y", "Imag part", "1")],
      assumptions=["Cartesian form"],
      methodologies=["calculus-foundations", "linear-algebra-methods"],
      related_topics=["complex-numbers", "ac-phasors"],
      cite="cite.wikipedia-complex"),
    E(id="eq.math.quadratic_mean_root", name="Discriminant", domain="Mathematics",
      latex=r"\Delta=b^{2}-4ac", blurb="Discriminant of ax²+bx+c.",
      symbols=[(r"\Delta", "Discriminant", "1"), ("a", "Quad coeff", "1"), ("b", "Linear", "1"), ("c", "Const", "1")],
      assumptions=["Real coefficients"],
      methodologies=["calculus-foundations"],
      related_topics=["algebra-essentials", "complex-numbers"],
      cite="cite.wikipedia-quadratic"),
    E(id="eq.heat.fourier_plane", name="Plane Fourier conduction", domain="Chemical",
      latex=r"q=-kA\frac{\Delta T}{L}", blurb="Steady 1D conduction through a plane wall.",
      symbols=[("q", "Heat rate", "W"), ("k", "Conductivity", "W/(m*K)"), ("A", "Area", "m^2"),
               (r"\Delta T", "Temperature drop", "K"), ("L", "Thickness", "m")],
      assumptions=["1D steady", "Constant k"],
      methodologies=["transport-phenomena", "constitutive-relations"],
      related_topics=["fourier-conduction", "thermal-resistance"],
      cite="cite.wikipedia-heat-conduction"),
    E(id="eq.env.gaussian_ground_max", name="Gaussian plume ground max idea", domain="Environmental",
      latex=r"C_{\max}\propto\frac{Q}{u\sigma_y\sigma_z}", blurb="Ground-level concentration scales with emission and dispersion.",
      symbols=[(r"C_{\max}", "Peak concentration", "kg/m^3"), ("Q", "Emission", "kg/s"), ("u", "Wind", "m/s")],
      assumptions=["Gaussian plume framework"],
      methodologies=["transport-phenomena"],
      related_topics=["air-dispersion-intro", "environmental-engineering-overview"],
      cite="cite.wikipedia-gaussian-plume"),
    E(id="eq.automotive.ppm_def", name="Defects per million", domain="Automotive",
      latex=r"\mathrm{PPM}=10^{6}\frac{D}{N}", blurb="Defect count per million opportunities/units.",
      symbols=[("PPM", "Defects per million", "1"), ("D", "Defects", "1"), ("N", "Units", "1")],
      assumptions=["Defined opportunity basis"],
      methodologies=["manufacturing-process", "reliability-methods"],
      related_topics=["automotive-manufacturing-quality", "process-capability"],
      cite="cite.wikipedia-process-capability"),
    E(id="eq.datacenter.reuse_temp", name="Waste-heat supply temperature", domain="Data Centers",
      latex=r"T_{\mathrm{supply}}=T_{\mathrm{reject}}-\Delta T_{\mathrm{hx}}",
      blurb="Us-user supply temperature after heat-exchanger approach drop.",
      symbols=[(r"T_{\mathrm{supply}}", "Supply temperature", "K"), (r"T_{\mathrm{reject}}", "Reject temperature", "K"),
               (r"\Delta T_{\mathrm{hx}}", "HX approach", "K")],
      assumptions=["Single approach ΔT model"],
      methodologies=["transport-phenomena", "techno-economic-analysis"],
      related_topics=["data-center-cooling-heat-reuse", "data-center-agricultural-heat-use",
                     "data-center-district-heating"],
      cite="cite.wikipedia-sensible-heat"),
    E(id="eq.coding.plot_dpi", name="Pixel count from DPI", domain="Coding",
      latex=r"N_x=w_{\mathrm{in}}\cdot\mathrm{DPI}", blurb="Horizontal pixels from width in inches and DPI.",
      symbols=[("N_x", "Pixels", "1"), (r"w_{\mathrm{in}}", "Width", "in"), ("DPI", "Dots per inch", "1/in")],
      assumptions=["Raster output"],
      methodologies=["computational-workflow"],
      related_topics=["matplotlib-plotting", "jupyter-notebooks"],
      cite="cite.wikipedia-dpi"),
    E(id="eq.energy.isothermal_compress_work", name="Isothermal ideal-gas work", domain="Energy",
      latex=r"W=nRT\ln\frac{V_2}{V_1}", blurb="Reversible isothermal compression/expansion work.",
      symbols=[("W", "Work", "J"), ("n", "Moles", "mol"), ("R", "Gas constant", "J/(mol*K)"),
               ("T", "Temperature", "K"), ("V", "Volume", "m^3")],
      assumptions=["Ideal gas", "Reversible isothermal"],
      methodologies=["thermodynamic-cycles"],
      related_topics=["first-law-thermo", "ideal-gas", "renewables-storage-intro"],
      cite="cite.wikipedia-isothermal"),
    E(id="eq.materials.conductivity_wiedemann", name="Wiedemann–Franz idea", domain="Materials",
      latex=r"\frac{k}{\sigma}=LT", blurb="Thermal to electrical conductivity ratio proportional to T.",
      symbols=[("k", "Thermal conductivity", "W/(m*K)"), (r"\sigma", "Electrical conductivity", "S/m"),
               ("L", "Lorenz number", "W*ohm/K^2"), ("T", "Temperature", "K")],
      assumptions=["Metals in the WF regime"],
      methodologies=["constitutive-relations", "property-models"],
      related_topics=["materials-overview", "materials-selection-intro"],
      cite="cite.wikipedia-wiedemann"),
    E(id="eq.civil.hydrostatic_force_plane", name="Hydrostatic force on plane area", domain="Civil",
      latex=r"F=p_c A=\rho g h_c A", blurb="Resultant force through the center-of-pressure path on a plane surface.",
      symbols=[("F", "Force", "N"), ("p_c", "Pressure at centroid", "Pa"), ("A", "Area", "m^2"),
               ("h_c", "Centroid depth", "m")],
      assumptions=["Incompressible free-surface hydrostatic"],
      methodologies=["structural-mechanics", "conservation-laws"],
      related_topics=["hydrostatics", "open-channel-flow", "civil-engineering-overview"],
      cite="cite.wikipedia-hydrostatics"),
]

# Fix ids with spaces accidentally
for e in EQUATIONS:
    e["id"] = e["id"].replace(" ", "_")

CITATIONS = [
    dict(id="cite.wikipedia-upwind", title="Wikipedia — Upwind scheme", url="https://en.wikipedia.org/wiki/Upwind_scheme", kind="encyclopedia"),
    dict(id="cite.wikipedia-law-wall", title="Wikipedia — Law of the wall", url="https://en.wikipedia.org/wiki/Law_of_the_wall", kind="encyclopedia"),
    dict(id="cite.wikipedia-gear", title="Wikipedia — Gear", url="https://en.wikipedia.org/wiki/Gear", kind="encyclopedia"),
    dict(id="cite.wikipedia-stepper", title="Wikipedia — Stepper motor", url="https://en.wikipedia.org/wiki/Stepper_motor", kind="encyclopedia"),
    dict(id="cite.wikipedia-flash", title="Wikipedia — Flash evaporation", url="https://en.wikipedia.org/wiki/Flash_evaporation", kind="encyclopedia"),
    dict(id="cite.wikipedia-young-laplace", title="Wikipedia — Young–Laplace equation", url="https://en.wikipedia.org/wiki/Young%E2%80%93Laplace_equation", kind="encyclopedia"),
    dict(id="cite.wikipedia-strain-gauge", title="Wikipedia — Strain gauge", url="https://en.wikipedia.org/wiki/Strain_gauge", kind="encyclopedia"),
    dict(id="cite.wikipedia-allometry", title="Wikipedia — Allometry", url="https://en.wikipedia.org/wiki/Allometry", kind="encyclopedia"),
    dict(id="cite.wikipedia-blast", title="Wikipedia — Blast wave", url="https://en.wikipedia.org/wiki/Blast_wave", kind="encyclopedia"),
    dict(id="cite.wikipedia-hazop", title="Wikipedia — HAZOP", url="https://en.wikipedia.org/wiki/Hazard_and_operability_study", kind="encyclopedia"),
    dict(id="cite.wikipedia-unit-test", title="Wikipedia — Unit testing", url="https://en.wikipedia.org/wiki/Unit_testing", kind="encyclopedia"),
    dict(id="cite.wikipedia-colebrook", title="Wikipedia — Darcy friction factor formulae", url="https://en.wikipedia.org/wiki/Darcy_friction_factor_formulae", kind="encyclopedia"),
    dict(id="cite.wikipedia-manometer", title="Wikipedia — Pressure measurement", url="https://en.wikipedia.org/wiki/Pressure_measurement", kind="encyclopedia"),
    dict(id="cite.wikipedia-rc", title="Wikipedia — RC circuit", url="https://en.wikipedia.org/wiki/RC_circuit", kind="encyclopedia"),
    dict(id="cite.wikipedia-current-density", title="Wikipedia — Current density", url="https://en.wikipedia.org/wiki/Current_density", kind="encyclopedia"),
    dict(id="cite.wikipedia-heat-conduction", title="Wikipedia — Thermal conduction", url="https://en.wikipedia.org/wiki/Thermal_conduction", kind="encyclopedia"),
    dict(id="cite.wikipedia-complex", title="Wikipedia — Complex number", url="https://en.wikipedia.org/wiki/Complex_number", kind="encyclopedia"),
    dict(id="cite.wikipedia-process-capability", title="Wikipedia — Process capability index", url="https://en.wikipedia.org/wiki/Process_capability_index", kind="encyclopedia"),
    dict(id="cite.wikipedia-dpi", title="Wikipedia — Dots per inch", url="https://en.wikipedia.org/wiki/Dots_per_inch", kind="encyclopedia"),
    dict(id="cite.wikipedia-isothermal", title="Wikipedia — Isothermal process", url="https://en.wikipedia.org/wiki/Isothermal_process", kind="encyclopedia"),
    dict(id="cite.wikipedia-wiedemann", title="Wikipedia — Wiedemann–Franz law", url="https://en.wikipedia.org/wiki/Wiedemann%E2%80%93Franz_law", kind="encyclopedia"),
    dict(id="cite.wikipedia-hydrostatics", title="Wikipedia — Hydrostatics", url="https://en.wikipedia.org/wiki/Hydrostatics", kind="encyclopedia"),
]

CONCEPTS = [
    dict(id="concept.comp.near_wall", name="Near-wall CFD scaling", domain="Computational",
         blurb="y+ and upwinding choices dominate practical mesh/numerics quality.",
         related_equations=["eq.comp.y_plus", "eq.comp.upwind_idea"],
         related_topics=["cfd-intro"]),
    dict(id="concept.mfg.capability", name="Process capability", domain="Manufacturing",
         blurb="Cpk and PPM translate process spread into quality metrics.",
         related_equations=["eq.mfg.cpk_def", "eq.automotive.ppm_def"],
         related_topics=["process-capability", "automotive-manufacturing-quality"]),
]

TOPIC_LINKS = {
    "cfd-intro": ["eq.comp.upwind_idea", "eq.comp.y_plus"],
    "computational-engineering-overview": ["eq.comp.element_stiffness", "eq.comp.y_plus", "eq.comp.upwind_idea"],
    "fea-intro": ["eq.comp.element_stiffness"],
    "mechatronics-overview": ["eq.mechatronics.gear_ratio", "eq.mechatronics.servo_error", "eq.mechatronics.stepper_angle"],
    "sensors-actuators": ["eq.mechatronics.gear_ratio", "eq.mechatronics.stepper_angle"],
    "embedded-control-loops": ["eq.mechatronics.servo_error"],
    "distillation-intro": ["eq.petro.rachford_rice", "eq.petro.heat_of_vaporization_balance"],
    "petrochemical-overview": ["eq.petro.rachford_rice", "eq.petro.heat_of_vaporization_balance"],
    "failure-distributions": ["eq.reliability.weibull_cdf", "eq.reliability.mttf_exponential"],
    "reliability-overview": ["eq.reliability.weibull_cdf", "eq.reliability.mttf_exponential"],
    "biomechanics": ["eq.biomed.young_laplace", "eq.biomed.strain_gauge", "eq.biomed.allometric_idea"],
    "physiological-fluid-mechanics": ["eq.biomed.young_laplace"],
    "biomedical-instrumentation": ["eq.biomed.strain_gauge"],
    "biomedical-engineering-overview": ["eq.biomed.allometric_idea", "eq.biomed.young_laplace"],
    "hazard-analysis-intro": ["eq.safety.far_field_overpressure_idea", "eq.safety.hazop_risk_score"],
    "process-safety-petro": ["eq.safety.hazop_risk_score", "eq.safety.far_field_overpressure_idea"],
    "motion-planning-intro": ["eq.robotics.trajectory_lerp", "eq.robotics.joint_limit"],
    "robot-kinematics": ["eq.robotics.joint_limit"],
    "robotics-overview": ["eq.robotics.trajectory_lerp"],
    "additive-manufacturing-intro": ["eq.mfg.layer_time_am", "eq.mfg.cpk_def"],
    "process-capability": ["eq.mfg.cpk_def", "eq.automotive.ppm_def"],
    "automotive-manufacturing-quality": ["eq.mfg.cpk_def", "eq.automotive.ppm_def"],
    "verification-validation": ["eq.systems.test_escape_rate"],
    "vehicle-validation-testing": ["eq.systems.test_escape_rate"],
    "vehicle-requirements-architecture": ["eq.systems.test_escape_rate"],
    "python-functions-modules": ["eq.coding.complexity_loop"],
    "calling-engineering-harness": ["eq.coding.complexity_loop", "eq.coding.unit_test_pass_rate"],
    "testing-numerical-code": ["eq.coding.unit_test_pass_rate"],
    "git-basics": ["eq.coding.unit_test_pass_rate"],
    "first-law-thermo": ["eq.thermo.first_law_closed", "eq.energy.isothermal_compress_work"],
    "friction-factor": ["eq.fluids.colebrook_idea"],
    "darcy-weisbach": ["eq.fluids.colebrook_idea"],
    "hydrostatics": ["eq.fluids.manometer", "eq.civil.hydrostatic_force_plane"],
    "rc-rl-transients": ["eq.elec.rc_step_voltage"],
    "charge-current-voltage": ["eq.elec.current_density", "eq.elec.rc_step_voltage"],
    "atomic-nucleus": ["eq.nuclear.mass_defect"],
    "radioactivity-decay": ["eq.nuclear.decay_chain_bateman_idea"],
    "fuel-rod-conduction": ["eq.nuclear.conduction_cylinder"],
    "fourier-conduction": ["eq.heat.fourier_plane", "eq.nuclear.conduction_cylinder"],
    "complex-numbers": ["eq.math.complex_modulus", "eq.math.quadratic_mean_root"],
    "algebra-essentials": ["eq.math.quadratic_mean_root"],
    "air-dispersion-intro": ["eq.env.gaussian_ground_max"],
    "data-center-cooling-heat-reuse": ["eq.datacenter.reuse_temp"],
    "data-center-agricultural-heat-use": ["eq.datacenter.reuse_temp"],
    "matplotlib-plotting": ["eq.coding.plot_dpi"],
    "jupyter-notebooks": ["eq.coding.plot_dpi", "eq.coding.unit_test_pass_rate"],
    "materials-overview": ["eq.materials.conductivity_wiedemann"],
    "materials-selection-intro": ["eq.materials.conductivity_wiedemann"],
    "civil-engineering-overview": ["eq.civil.hydrostatic_force_plane"],
    "ideal-gas": ["eq.energy.isothermal_compress_work"],
    "numpy-arrays": ["eq.coding.complexity_loop"],
    "json-tool-schemas": ["eq.coding.unit_test_pass_rate"],
    "pint-units": ["eq.coding.unit_test_pass_rate"],
    "sympy-symbolic": ["eq.math.quadratic_mean_root"],
    "automotive-circularity-recycling": ["eq.automotive.ppm_def"],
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
    key = re.sub(r"\s+", "", spec["latex"].lower())
    if key in latex_owners:
        print("skip latex dup", eid, "vs", latex_owners[key])
        return False
    topics_ok = {p.stem for p in (CONTENT / "topics").glob("*.md")}
    related = [t for t in (spec.get("related_topics") or []) if t in topics_ok]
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
        "related_topics": related,
        "canonical": True,
        "lifecycle": {"status": "reviewed", "reviewed_at": "2026-12-03", "review_notes": "Bulk wave-11 seed"},
    }
    (KNOWLEDGE / "equations" / f"{eid}.yaml").write_text(
        yaml.safe_dump(doc, sort_keys=False, allow_unicode=True), encoding="utf-8"
    )
    existing.add(eid)
    latex_owners[key] = eid
    return True


def main() -> None:
    existing_eq = set(load_equations())
    latex_owners = {}
    for eid, eq in load_equations().items():
        key = re.sub(r"\s+", "", (eq.get("latex") or "").lower())
        latex_owners[key] = eid

    # fix accidental bad id
    for s in EQUATIONS:
        if "Rachford" in s["id"]:
            s["id"] = "eq.petro.rachford_rice"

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

    # retarget rachford id in topic links
    links = {k: [("eq.petro.rachford_rice" if "Rachford" in e or "flash_R" in e else e) for e in v]
             for k, v in TOPIC_LINKS.items()}

    n_tp = 0
    for tid, eids in links.items():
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

    print(f"wave11 equations={n_eq} citations={n_ci} concepts={n_co} topics_updated={n_tp}")


if __name__ == "__main__":
    main()
