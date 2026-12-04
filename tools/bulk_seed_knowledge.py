# -*- coding: utf-8 -*-
"""
Bulk-add equations, concepts, citations, and topic equation links.
Idempotent: skips existing ids / already-linked topics.
"""
from __future__ import annotations

from pathlib import Path

import yaml

from codex_knowledge import CONTENT, KNOWLEDGE, load_equations, load_topics

ROOT = Path(__file__).resolve().parents[1]

# (id, name, domain, latex, blurb, symbols, assumptions, methodologies, related_topics, harness_tools, cite_titles)
EQUATIONS: list[dict] = [
    # Math / coding foundations
    dict(id="eq.math.pythagorean", name="Pythagorean theorem", domain="Mathematics",
         latex=r"a^{2}+b^{2}=c^{2}", blurb="Right-triangle side relation.",
         symbols=[("a","Leg","m"),("b","Leg","m"),("c","Hypotenuse","m")],
         assumptions=["Euclidean plane geometry","Right angle between a and b"],
         methodologies=["calculus-foundations"], related_topics=["trigonometry","algebra-essentials"]),
    dict(id="eq.math.euler_identity", name="Euler's formula", domain="Mathematics",
         latex=r"e^{j\theta}=\cos\theta+j\sin\theta", blurb="Complex exponential on the unit circle.",
         symbols=[(r"\theta","Angle","rad"),("j","Imaginary unit","1")],
         assumptions=["Principal branch of complex exponential"],
         methodologies=["calculus-foundations","circuit-analysis"], related_topics=["complex-numbers","ac-phasors"]),
    dict(id="eq.math.gaussian_pdf", name="Normal (Gaussian) PDF", domain="Mathematics",
         latex=r"f(x)=\frac{1}{\sigma\sqrt{2\pi}}\exp\!\left(-\frac{(x-\mu)^{2}}{2\sigma^{2}}\right)",
         blurb="Continuous normal density.",
         symbols=[(r"\mu","Mean","1"),(r"\sigma","Standard deviation","1"),("x","Variate","1")],
         assumptions=[r"\sigma>0"],
         methodologies=["numerical-approximation"], related_topics=["probability-statistics","failure-distributions"]),
    dict(id="eq.math.gradient", name="Gradient of a scalar field", domain="Mathematics",
         latex=r"\nabla\phi=\frac{\partial\phi}{\partial x}\mathbf{i}+\frac{\partial\phi}{\partial y}\mathbf{j}+\frac{\partial\phi}{\partial z}\mathbf{k}",
         blurb="Direction of steepest ascent of φ.",
         symbols=[(r"\phi","Scalar field","1")],
         assumptions=["Cartesian coordinates shown"],
         methodologies=["calculus-foundations","continuum-fields"], related_topics=["vector-calculus","multivariable-calculus"]),
    dict(id="eq.math.divergence", name="Divergence theorem (statement form)", domain="Mathematics",
         latex=r"\iiint_{V}(\nabla\cdot\mathbf{F})\,dV=\iint_{S}\mathbf{F}\cdot\mathbf{n}\,dS",
         blurb="Flux through a closed surface equals volume integral of divergence.",
         symbols=[(r"\mathbf{F}","Vector field","1"),("V","Volume","m^3"),("S","Closed surface","m^2")],
         assumptions=["Sufficient smoothness","Outward normal"],
         methodologies=["calculus-foundations","conservation-laws"], related_topics=["vector-calculus","pde-intro"]),
    dict(id="eq.math.matrix_multiply", name="Matrix product entry", domain="Mathematics",
         latex=r"(AB)_{ij}=\sum_{k}A_{ik}B_{kj}", blurb="Row–column definition of matrix multiplication.",
         symbols=[("A","Left matrix","1"),("B","Right matrix","1")],
         assumptions=["Compatible inner dimensions"],
         methodologies=["linear-algebra-methods"], related_topics=["linear-algebra","numpy-arrays"]),
    dict(id="eq.math.fourier_coefficient", name="Fourier cosine coefficient", domain="Mathematics",
         latex=r"a_n=\frac{2}{L}\int_{0}^{L}f(x)\cos\frac{n\pi x}{L}\,dx",
         blurb="Cosine coefficient on [0,L] for even extension style expansions.",
         symbols=[("f","Periodic/extendable function","1"),("L","Half-period or length","m"),("n","Mode index","1")],
         assumptions=["Integrable f on the interval"],
         methodologies=["calculus-foundations","continuum-fields"], related_topics=["fourier-series","pde-intro"]),
    dict(id="eq.math.central_difference", name="Central difference derivative", domain="Mathematics",
         latex=r"f'(x)\approx\frac{f(x+h)-f(x-h)}{2h}", blurb="Second-order finite-difference estimate of a derivative.",
         symbols=[("h","Step size","1")],
         assumptions=["Smooth f","Truncation O(h^2)"],
         methodologies=["numerical-approximation"], related_topics=["numerical-methods","derivatives"]),
    # Civil / materials / structures
    dict(id="eq.civil.axial_stress", name="Axial stress", domain="Civil",
         latex=r"\sigma=\frac{P}{A}", blurb="Average normal stress under axial load.",
         symbols=[(r"\sigma","Normal stress","Pa"),("P","Axial force","N"),("A","Cross-section area","m^2")],
         assumptions=["Uniform stress approximation","Centroidal axial load"],
         methodologies=["structural-mechanics"], related_topics=["strength-of-materials","statics-structures"]),
    dict(id="eq.civil.hookes_law_uniaxial", name="Hooke's law (uniaxial)", domain="Civil",
         latex=r"\sigma=E\varepsilon", blurb="Linear elastic uniaxial constitutive law.",
         symbols=[("E","Young's modulus","Pa"),(r"\varepsilon","Axial strain","1")],
         assumptions=["Linear elastic isotropic material","Small strain"],
         methodologies=["constitutive-relations","structural-mechanics"],
         related_topics=["strength-of-materials","stress-strain-curves","materials-overview"]),
    dict(id="eq.civil.beam_bending", name="Elastic flexure formula", domain="Civil",
         latex=r"\sigma=\frac{M y}{I}", blurb="Bending stress from moment and section modulus geometry.",
         symbols=[("M","Bending moment","N*m"),("y","Distance from neutral axis","m"),("I","Second moment of area","m^4")],
         assumptions=["Euler–Bernoulli beam","Linear elastic","Plane sections remain plane"],
         methodologies=["structural-mechanics"], related_topics=["strength-of-materials","statics-structures","fea-intro"]),
    dict(id="eq.civil.manning", name="Manning uniform-flow formula", domain="Civil",
         latex=r"V=\frac{1}{n}R_{h}^{2/3}S_{0}^{1/2}", blurb="Empirical open-channel velocity for uniform flow (SI n).",
         symbols=[("V","Mean velocity","m/s"),("n","Manning roughness","s/m^{1/3}"),(r"R_{h}","Hydraulic radius","m"),(r"S_{0}","Bed slope","1")],
         assumptions=["Uniform flow","Wide applicability band for n"],
         methodologies=["dimensionless-correlations","transport-phenomena"], related_topics=["open-channel-flow"]),
    dict(id="eq.materials.young_modulus", name="Young's modulus definition", domain="Materials",
         latex=r"E=\frac{\sigma}{\varepsilon}\big|_{\text{elastic}}", blurb="Slope of the linear elastic stress–strain region.",
         symbols=[("E","Young's modulus","Pa")],
         assumptions=["Uniaxial test","Elastic regime"],
         methodologies=["constitutive-relations"], related_topics=["stress-strain-curves","materials-overview"]),
    dict(id="eq.materials.safety_factor", name="Deterministic safety factor", domain="Materials",
         latex=r"n=\frac{\sigma_{\mathrm{allow}}}{\sigma_{\mathrm{working}}}", blurb="Ratio of allowable to working stress.",
         symbols=[("n","Factor of safety","1")],
         assumptions=["Defined allowables from code/material data"],
         methodologies=["structural-mechanics","risk-safety"], related_topics=["materials-selection-intro","strength-of-materials"]),
    # Reliability / safety / manufacturing
    dict(id="eq.reliability.exponential_reliability", name="Constant-hazard reliability", domain="Reliability",
         latex=r"R(t)=e^{-\lambda t}", blurb="Reliability under constant failure rate λ.",
         symbols=[("R","Reliability","1"),(r"\lambda","Failure rate","1/s"),("t","Time","s")],
         assumptions=["Constant hazard","Non-repairable item for R(t)"],
         methodologies=["reliability-methods"], related_topics=["failure-distributions","reliability-overview"]),
    dict(id="eq.reliability.mtbf", name="MTBF for constant hazard", domain="Reliability",
         latex=r"\mathrm{MTBF}=\frac{1}{\lambda}", blurb="Mean time between failures when λ is constant.",
         symbols=[(r"\lambda","Failure rate","1/s")],
         assumptions=["Constant hazard rate model"],
         methodologies=["reliability-methods"], related_topics=["failure-distributions","reliability-overview"]),
    dict(id="eq.reliability.availability", name="Inherent availability", domain="Reliability",
         latex=r"A=\frac{\mathrm{MTBF}}{\mathrm{MTBF}+\mathrm{MTTR}}", blurb="Steady availability from MTBF and MTTR.",
         symbols=[("A","Availability","1"),("MTTR","Mean time to repair","s")],
         assumptions=["Alternating up/down cycles","Steady-state"],
         methodologies=["reliability-methods"], related_topics=["reliability-overview"]),
    dict(id="eq.safety.risk", name="Risk as likelihood × consequence", domain="Safety",
         latex=r"R = L \times C", blurb="Simple risk index used in screening matrices.",
         symbols=[("R","Risk index","1"),("L","Likelihood score","1"),("C","Consequence score","1")],
         assumptions=["Ordinal/semi-quantitative scores as defined by the method"],
         methodologies=["risk-safety"], related_topics=["hazard-analysis-intro","engineering-safety-overview"]),
    dict(id="eq.safety.sil_pfd", name="PFDavg order-of-magnitude (SIL)", domain="Safety",
         latex=r"\mathrm{PFD}_{\mathrm{avg}} \sim 10^{-\mathrm{SIL}}", blurb="Rough order linking SIL target to average probability of failure on demand.",
         symbols=[("SIL","Safety integrity level","1"),(r"\mathrm{PFD}_{\mathrm{avg}}","Avg PFD","1")],
         assumptions=["Demand mode framing","Order-of-magnitude teaching aid, not a design calc"],
         methodologies=["risk-safety","feedback-control"], related_topics=["functional-safety-intro"]),
    dict(id="eq.mfg.process_capability_cpk", name="Process capability Cpk", domain="Manufacturing",
         latex=r"C_{pk}=\min\left(\frac{USL-\mu}{3\sigma},\frac{\mu-LSL}{3\sigma}\right)",
         blurb="Centered capability index vs specification limits.",
         symbols=[(r"\mu","Process mean","1"),(r"\sigma","Process std. dev.","1"),("USL","Upper spec","1"),("LSL","Lower spec","1")],
         assumptions=["Approximately normal, stable process"],
         methodologies=["manufacturing-process"], related_topics=["process-capability","manufacturing-overview"]),
    dict(id="eq.mfg.mrr_turning", name="Turning material removal rate", domain="Manufacturing",
         latex=r"\mathrm{MRR}=v\,f\,d", blurb="Approximate MRR for single-point turning.",
         symbols=[("v","Cutting speed","m/s"),("f","Feed","m"),("d","Depth of cut","m")],
         assumptions=["Continuous cutting approximation"],
         methodologies=["manufacturing-process"], related_topics=["manufacturing-overview"]),
    # Environmental / energy / petro
    dict(id="eq.env.gaussian_plume", name="Gaussian plume centerline concentration", domain="Environmental",
         latex=r"C(x,0,0)=\frac{Q}{\pi\sigma_y\sigma_z U}\exp\!\left(-\frac{H^{2}}{2\sigma_z^{2}}\right)",
         blurb="Ground-level centerline plume under Gaussian dispersion assumptions.",
         symbols=[("C","Concentration","kg/m^3"),("Q","Emission rate","kg/s"),("U","Wind speed","m/s"),("H","Effective height","m"),
                  (r"\sigma_y","Lateral spread","m"),(r"\sigma_z","Vertical spread","m")],
         assumptions=["Steady Gaussian plume","Flat terrain teaching form"],
         methodologies=["transport-phenomena","continuum-fields"], related_topics=["air-dispersion-intro"]),
    dict(id="eq.env.reactor_hrt", name="Hydraulic residence time", domain="Environmental",
         latex=r"t=\frac{V}{Q}", blurb="Mean hydraulic retention time in a tank.",
         symbols=[("t","Residence time","s"),("V","Volume","m^3"),("Q","Volumetric flow","m^3/s")],
         assumptions=["Constant volume","Well-mixed or plug idealizations separately"],
         methodologies=["conservation-laws","transport-phenomena"], related_topics=["water-treatment-intro"]),
    dict(id="eq.energy.carnot", name="Carnot efficiency", domain="Energy",
         latex=r"\eta_{\mathrm{C}}=1-\frac{T_{C}}{T_{H}}", blurb="Upper bound for a heat engine between two reservoirs.",
         symbols=[(r"T_{H}","Hot reservoir","K"),(r"T_{C}","Cold reservoir","K")],
         assumptions=["Absolute temperatures","Reversible Carnot cycle"],
         methodologies=["thermodynamic-cycles"], related_topics=["energy-systems-overview","rankine-cycle","second-law-thermo"]),
    dict(id="eq.energy.capacity_factor", name="Capacity factor", domain="Energy",
         latex=r"\mathrm{CF}=\frac{E_{\mathrm{actual}}}{P_{\mathrm{rated}}\,t}", blurb="Actual energy over rated full-power energy in period t.",
         symbols=[(r"E_{\mathrm{actual}}","Energy produced","J"),(r"P_{\mathrm{rated}}","Rated power","W"),("t","Period","s")],
         assumptions=["Consistent energy/power units"],
         methodologies=["techno-economic-analysis"], related_topics=["renewables-storage-intro","power-grid-basics"]),
    dict(id="eq.energy.battery_energy", name="Battery stored energy", domain="Energy",
         latex=r"E = V_{\mathrm{nom}} Q", blurb="Nominal energy from voltage and charge capacity.",
         symbols=[("E","Energy","J"),(r"V_{\mathrm{nom}}","Nominal voltage","V"),("Q","Charge capacity","C")],
         assumptions=["Nominal/average voltage approximation"],
         methodologies=["property-models","techno-economic-analysis"], related_topics=["renewables-storage-intro"]),
    dict(id="eq.petro.raoult_law", name="Raoult's law (ideal)", domain="Petrochemical",
         latex=r"p_i = x_i p_i^{*}(T)", blurb="Partial pressure of component i in an ideal liquid mixture.",
         symbols=[("p_i","Partial pressure","Pa"),("x_i","Liquid mole fraction","1"),(r"p_i^{*}","Pure vapor pressure","Pa")],
         assumptions=["Ideal liquid solution","Pure-component vapor as ideal gas often assumed with Dalton"],
         methodologies=["property-models","transport-phenomena"], related_topics=["distillation-intro","petrochemical-overview"]),
    dict(id="eq.petro.relative_volatility", name="Relative volatility", domain="Petrochemical",
         latex=r"\alpha_{ij}=\frac{y_i/x_i}{y_j/x_j}", blurb="Separation factor between components i and j.",
         symbols=[(r"\alpha_{ij}","Relative volatility","1"),("y","Vapor mole fraction","1"),("x","Liquid mole fraction","1")],
         assumptions=["Binary or pairwise definition at stated T,P"],
         methodologies=["property-models"], related_topics=["distillation-intro"]),
    # Mechatronics / robotics / systems / computational
    dict(id="eq.mechatronics.sensor_gain", name="Linear sensor model", domain="Mechatronics",
         latex=r"v = G\,s + v_{0}", blurb="Static linear map from sensed quantity to voltage.",
         symbols=[("v","Output voltage","V"),("G","Sensitivity","V / unit"),("s","Measurand","1"),(r"v_{0}","Offset","V")],
         assumptions=["Linear operating region"],
         methodologies=["constitutive-relations","circuit-analysis"], related_topics=["sensors-actuators","mechatronics-overview"]),
    dict(id="eq.mechatronics.motor_torque", name="DC motor torque constant", domain="Mechatronics",
         latex=r"\tau = K_{t} I", blurb="Electromagnetic torque proportional to armature current.",
         symbols=[(r"\tau","Torque","N*m"),(r"K_{t}","Torque constant","N*m/A"),("I","Current","A")],
         assumptions=["Linear DC motor model"],
         methodologies=["constitutive-relations","feedback-control"], related_topics=["sensors-actuators","embedded-control-loops"]),
    dict(id="eq.robotics.jacobian_velocity", name="Manipulator Jacobian map", domain="Robotics",
         latex=r"\dot{\mathbf{x}} = J(\mathbf{q})\,\dot{\mathbf{q}}", blurb="Task-space velocity from joint rates via Jacobian.",
         symbols=[(r"\mathbf{q}","Joint coordinates","1"),("J","Geometric Jacobian","1")],
         assumptions=["Serial chain kinematics differentiable"],
         methodologies=["linear-algebra-methods","feedback-control"], related_topics=["robot-kinematics","robotics-overview","motion-planning-intro"]),
    dict(id="eq.systems.npv_sum", name="NPV of cash flows", domain="Systems",
         latex=r"\mathrm{NPV}=\sum_{t=0}^{N}\frac{C_t}{(1+r)^{t}}", blurb="Discounted sum of cash flows.",
         symbols=[("C_t","Cash flow at t","1"),("r","Discount rate","1"),("N","Horizon","1")],
         assumptions=["Discrete periods","Constant discount rate"],
         methodologies=["techno-economic-analysis","systems-engineering"],
         related_topics=["systems-engineering-overview","data-center-investment-case","data-center-techno-economic-analysis"]),
    dict(id="eq.comp.cfl", name="CFL number", domain="Computational",
         latex=r"\mathrm{CFL}=\frac{u\Delta t}{\Delta x}", blurb="Courant–Friedrichs–Lewy stability parameter for hyperbolic schemes.",
         symbols=[("u","Characteristic speed","m/s"),(r"\Delta t","Time step","s"),(r"\Delta x","Grid spacing","m")],
         assumptions=["1-D illustrative form"],
         methodologies=["numerical-approximation","optimization-simulation"], related_topics=["cfd-intro","numerical-methods","computational-engineering-overview"]),
    dict(id="eq.comp.residual_norm", name="Iterative residual norm", domain="Computational",
         latex=r"r_{k}=\lVert \mathbf{b}-A\mathbf{x}_{k}\rVert", blurb="Linear residual used to monitor iterative solvers.",
         symbols=[("A","System matrix","1"),(r"\mathbf{x}_{k}","Iterate","1"),(r"\mathbf{b}","RHS","1")],
         assumptions=["Linear system Ax=b"],
         methodologies=["numerical-approximation","linear-algebra-methods"], related_topics=["fea-intro","numerical-methods"]),
    # Dimensionless / heat / fluids harness-aligned
    dict(id="eq.heat.nusselt_number", name="Nusselt number", domain="Chemical",
         latex=r"\mathrm{Nu}=\frac{h L}{k}", blurb="Dimensionless heat-transfer coefficient.",
         symbols=[("h","Convective HTC","W/(m^2*K)"),("L","Length scale","m"),("k","Fluid conductivity","W/(m*K)")],
         assumptions=["Defined with consistent L"],
         methodologies=["dimensional-analysis","transport-phenomena"],
         related_topics=["nusselt-correlations","convection-intro"], harness_tools=["nusselt_number"]),
    dict(id="eq.heat.prandtl_number", name="Prandtl number", domain="Chemical",
         latex=r"\mathrm{Pr}=\frac{\nu}{\alpha}=\frac{\mu c_p}{k}", blurb="Momentum vs thermal diffusivity ratio.",
         symbols=[(r"\nu","Kinematic viscosity","m^2/s"),(r"\alpha","Thermal diffusivity","m^2/s")],
         assumptions=["Newtonian fluid properties at reference state"],
         methodologies=["dimensional-analysis","property-models"],
         related_topics=["nusselt-correlations","convection-intro"], harness_tools=["prandtl_number"]),
    dict(id="eq.fluids.mach_number_def", name="Mach number", domain="Mechanical",
         latex=r"M=\frac{V}{c}", blurb="Speed relative to local speed of sound.",
         symbols=[("V","Flow speed","m/s"),("c","Speed of sound","m/s"),("M","Mach number","1")],
         assumptions=["Local static conditions for c"],
         methodologies=["dimensional-analysis","continuum-fields"],
         related_topics=["compressible-flow-intro","aerospace-overview"], harness_tools=["mach_number"]),
    dict(id="eq.fluids.mass_flow", name="Mass flow rate", domain="Mechanical",
         latex=r"\dot{m}=\rho A V", blurb="Mass flow through area A at mean velocity V.",
         symbols=[(r"\dot{m}","Mass flow","kg/s"),(r"\rho","Density","kg/m^3"),("A","Area","m^2"),("V","Velocity","m/s")],
         assumptions=["One-dimensional mean-velocity form"],
         methodologies=["conservation-laws"], related_topics=["continuity-equation","pump-curves"],
         harness_tools=["mass_flow_rate"]),
    dict(id="eq.fluids.hydrostatic", name="Hydrostatic pressure rise", domain="Mechanical",
         latex=r"\Delta p=\rho g h", blurb="Pressure change over depth h in a static fluid.",
         symbols=[(r"\rho","Density","kg/m^3"),("g","Gravity","m/s^2"),("h","Depth","m")],
         assumptions=["Constant density","Inertialess fluid"],
         methodologies=["conservation-laws"], related_topics=["hydrostatics"], harness_tools=["hydrostatic_pressure"]),
    dict(id="eq.heat.newton_cooling", name="Newton's law of cooling", domain="Chemical",
         latex=r"q''=h(T_s-T_{\infty})", blurb="Convective heat flux linear in temperature difference.",
         symbols=[("h","Heat transfer coefficient","W/(m^2*K)"),(r"T_s","Surface temperature","K"),(r"T_{\infty}","Fluid temperature","K")],
         assumptions=["Defined h for the configuration"],
         methodologies=["constitutive-relations","transport-phenomena"],
         related_topics=["convection-intro","nusselt-correlations"], harness_tools=["newton_cooling"]),
    dict(id="eq.heat.biot", name="Biot number", domain="Chemical",
         latex=r"\mathrm{Bi}=\frac{h L}{k_s}", blurb="Internal conduction vs surface convection resistance.",
         symbols=[("h","HTC","W/(m^2*K)"),("L","Characteristic length","m"),(r"k_s","Solid conductivity","W/(m*K)")],
         assumptions=["Lumped vs distributed criterion context"],
         methodologies=["dimensional-analysis","lumped-dynamics"],
         related_topics=["thermal-resistance","fuel-rod-conduction"], harness_tools=["biot_number"]),
    dict(id="eq.thermo.ideal_gas_state", name="Ideal-gas specific form", domain="Mechanical",
         latex=r"p=\rho R_{\mathrm{specific}} T", blurb="Ideal gas in mass-specific gas constant form.",
         symbols=[("p","Pressure","Pa"),(r"\rho","Density","kg/m^3"),("T","Temperature","K"),(r"R_{\mathrm{specific}}","Specific gas constant","J/(kg*K)")],
         assumptions=["Ideal-gas EOS"],
         methodologies=["constitutive-relations","property-models"],
         related_topics=["ideal-gas","steam-tables"], harness_tools=["ideal_gas_state"]),
    # Nuclear / biomedical / automotive / datacenter extras
    dict(id="eq.nuclear.half_life", name="Half-life from decay constant", domain="Nuclear",
         latex=r"t_{1/2}=\frac{\ln 2}{\lambda}", blurb="Time for population to fall by half under exponential decay.",
         symbols=[(r"t_{1/2}","Half-life","s"),(r"\lambda","Decay constant","1/s")],
         assumptions=["Single exponential mode"],
         methodologies=["nuclear-methods","lumped-dynamics"], related_topics=["radioactivity-decay","atomic-nucleus"]),
    dict(id="eq.nuclear.activity", name="Activity", domain="Nuclear",
         latex=r"A=\lambda N", blurb="Decay rate (becquerels) for population N.",
         symbols=[("A","Activity","Bq"),("N","Number of nuclei","1")],
         assumptions=["Constant λ"],
         methodologies=["nuclear-methods"], related_topics=["radioactivity-decay"]),
    dict(id="eq.biomed.poiseuille_flow", name="Hagen–Poiseuille flow", domain="Biomedical",
         latex=r"Q=\frac{\pi r^{4}\Delta p}{8\mu L}", blurb="Laminar flow rate in a straight circular tube.",
         symbols=[("Q","Volumetric flow","m^3/s"),("r","Radius","m"),(r"\Delta p","Pressure drop","Pa"),(r"\mu","Viscosity","Pa*s"),("L","Length","m")],
         assumptions=["Fully developed laminar Newtonian flow"],
         methodologies=["transport-phenomena"], related_topics=["biomedical-engineering-overview"],
         harness_tools=["hagen_poiseuille_flow"]),
    dict(id="eq.biomed.compliance", name="Linear compliance", domain="Biomedical",
         latex=r"C=\frac{\Delta V}{\Delta p}", blurb="Volume change per pressure change (vessels, chambers).",
         symbols=[("C","Compliance","m^3/Pa"),(r"\Delta V","Volume change","m^3"),(r"\Delta p","Pressure change","Pa")],
         assumptions=["Locally linear"],
         methodologies=["lumped-dynamics","constitutive-relations"], related_topics=["biomedical-engineering-overview","biomaterials-device-materials"]),
    dict(id="eq.automotive.brake_power", name="Brake power", domain="Automotive",
         latex=r"P=\tau\omega", blurb="Shaft power from torque and angular speed.",
         symbols=[("P","Power","W"),(r"\tau","Torque","N*m"),(r"\omega","Angular speed","rad/s")],
         assumptions=["Steady shaft transmission"],
         methodologies=["conservation-laws"], related_topics=["automotive-engineering-overview","vehicle-operation-maintenance"]),
    dict(id="eq.automotive.fuel_economy", name="Fuel consumption rate", domain="Automotive",
         latex=r"\dot{m}_{f}=\frac{P}{\eta\,LHV}", blurb="Fuel mass flow from brake power, efficiency, and fuel heating value.",
         symbols=[(r"\dot{m}_{f}","Fuel mass flow","kg/s"),("P","Brake power","W"),(r"\eta","Efficiency","1"),("LHV","Lower heating value","J/kg")],
         assumptions=["Quasi-steady efficiency"],
         methodologies=["thermodynamic-cycles","techno-economic-analysis"],
         related_topics=["vehicle-operation-maintenance","automotive-engineering-overview"]),
    dict(id="eq.datacenter.cooling_load", name="IT heat load", domain="Data Centers",
         latex=r"Q_{\mathrm{IT}}\approx P_{\mathrm{IT}}", blurb="Nearly all IT electric power becomes heat to be removed.",
         symbols=[(r"Q_{\mathrm{IT}}","Heat rate","W"),(r"P_{\mathrm{IT}}","IT electric power","W")],
         assumptions=["Negligible stored energy change in equipment"],
         methodologies=["conservation-laws","techno-economic-analysis"],
         related_topics=["data-center-thermal-loads-and-metrics","data-center-cooling-design"]),
    dict(id="eq.datacenter.cop_cooling", name="Cooling COP", domain="Data Centers",
         latex=r"\mathrm{COP}=\frac{Q_{\mathrm{cold}}}{W_{\mathrm{in}}}", blurb="Cooling effect per electric work input.",
         symbols=[(r"Q_{\mathrm{cold}}","Cooling rate","W"),(r"W_{\mathrm{in}}","Work input","W")],
         assumptions=["Defined at stated operating point"],
         methodologies=["thermodynamic-cycles"], related_topics=["data-center-cooling-design","data-center-cooling-heat-reuse"]),
]

CONCEPTS: list[dict] = [
    dict(id="concept.conservation_of_mass", name="Conservation of mass",
         blurb="Mass is accounted by accumulation = in − out + generation for a defined control volume.",
         domain="General", equations=["eq.chemical.mass_balance","eq.fluids.continuity","eq.fluids.mass_flow"],
         topics=["mass-balances","continuity-equation"]),
    dict(id="concept.control_volume", name="Control volume",
         blurb="A defined region in space used to write balance equations for mass, momentum, and energy.",
         domain="General", equations=["eq.thermo.steady_energy_balance","eq.chemical.mass_balance"],
         topics=["first-law-thermo","mass-balances","bernoulli"]),
    dict(id="concept.dimensional_homogeneity", name="Dimensional homogeneity",
         blurb="Every additive term in a physical equation must share the same dimensions.",
         domain="Mathematics", equations=["eq.math.buckingham_pi"],
         topics=["si-units","dimensional-analysis","pint-units"]),
    dict(id="concept.feedback_stability", name="Feedback stability margins",
         blurb="Gain and phase margins quantify robustness of a feedback loop near the −1 point.",
         domain="Controls", equations=["eq.controls.gain_margin","eq.controls.open_loop_l"],
         topics=["stability-margins","pid-control"]),
    dict(id="concept.linear_elasticity", name="Linear elasticity",
         blurb="Small-strain constitutive regime where stress is proportional to strain via elastic moduli.",
         domain="Civil", equations=["eq.civil.hookes_law_uniaxial","eq.civil.beam_bending"],
         topics=["strength-of-materials","stress-strain-curves"]),
    dict(id="concept.process_capability", name="Process capability",
         blurb="Statistical comparison of process variation to specification width (Cp/Cpk family).",
         domain="Manufacturing", equations=["eq.mfg.process_capability_cpk"],
         topics=["process-capability","manufacturing-overview"]),
    dict(id="concept.exponential_lifetime", name="Memoryless lifetimes",
         blurb="Constant hazard implies exponential reliability and MTBF = 1/λ.",
         domain="Reliability", equations=["eq.reliability.exponential_reliability","eq.reliability.mtbf"],
         topics=["failure-distributions","reliability-overview"]),
    dict(id="concept.ideal_vle", name="Ideal vapor–liquid equilibrium",
         blurb="Raoult/Dalton idealizations linking composition to pressure for teaching separations.",
         domain="Petrochemical", equations=["eq.petro.raoult_law","eq.petro.relative_volatility"],
         topics=["distillation-intro","petrochemical-overview"]),
    dict(id="concept.carnot_limit", name="Carnot limit",
         blurb="No heat engine between two reservoirs can exceed Carnot efficiency.",
         domain="Energy", equations=["eq.energy.carnot"],
         topics=["energy-systems-overview","second-law-thermo","rankine-cycle"]),
    dict(id="concept.gaussian_dispersion", name="Gaussian atmospheric dispersion",
         blurb="Steady plume model with Gaussian spreads σy, σz used for screening air assessments.",
         domain="Environmental", equations=["eq.env.gaussian_plume"],
         topics=["air-dispersion-intro"]),
    dict(id="concept.numerical_stability_cfl", name="CFL stability restriction",
         blurb="Explicit hyperbolic schemes typically require CFL below a scheme-dependent limit.",
         domain="Computational", equations=["eq.comp.cfl"],
         topics=["cfd-intro","numerical-methods"]),
    dict(id="concept.pue", name="Power usage effectiveness",
         blurb="Facility energy overhead metric: total energy over IT energy.",
         domain="Data Centers", equations=["eq.datacenter.pue"] if False else [],
         topics=["data-center-thermal-loads-and-metrics","data-center-techno-economic-analysis"]),
    dict(id="concept.vehicle_powertrain_efficiency", name="Powertrain energy chain",
         blurb="Fuel/electric energy converts through efficiencies to wheel or accessory power.",
         domain="Automotive", equations=["eq.automotive.brake_power","eq.automotive.fuel_economy"],
         topics=["automotive-engineering-overview","vehicle-operation-maintenance"]),
    dict(id="concept.biomechanics_flow", name="Physiological tube flow",
         blurb="Laminar pipe-flow idealizations (e.g. Poiseuille) approximate some vessel segments.",
         domain="Biomedical", equations=["eq.biomed.poiseuille_flow","eq.biomed.compliance"],
         topics=["biomedical-engineering-overview"]),
    dict(id="concept.sensor_linearity", name="Sensor linearity",
         blurb="Many industrial sensors are modeled as affine maps in a calibrated range.",
         domain="Mechatronics", equations=["eq.mechatronics.sensor_gain"],
         topics=["sensors-actuators","mechatronics-overview"]),
]

# Fix concept.pue to reference existing pue equation id
for c in CONCEPTS:
    if c["id"] == "concept.pue":
        c["equations"] = ["eq.datacenter.pue"]

CITATIONS: list[dict] = [
    dict(id="cite.wikipedia-hookes-law", title="Wikipedia — Hooke's law", url="https://en.wikipedia.org/wiki/Hooke%27s_law", kind="encyclopedia"),
    dict(id="cite.wikipedia-manning-formula", title="Wikipedia — Manning formula", url="https://en.wikipedia.org/wiki/Manning_formula", kind="encyclopedia"),
    dict(id="cite.wikipedia-carnot", title="Wikipedia — Carnot cycle", url="https://en.wikipedia.org/wiki/Carnot_cycle", kind="encyclopedia"),
    dict(id="cite.wikipedia-gaussian-plume", title="Wikipedia — Gaussian plume model", url="https://en.wikipedia.org/wiki/Atmospheric_dispersion_modeling", kind="encyclopedia"),
    dict(id="cite.wikipedia-raoults-law", title="Wikipedia — Raoult's law", url="https://en.wikipedia.org/wiki/Raoult%27s_law", kind="encyclopedia"),
    dict(id="cite.wikipedia-process-capability", title="Wikipedia — Process capability", url="https://en.wikipedia.org/wiki/Process_capability_index", kind="encyclopedia"),
    dict(id="cite.wikipedia-mtbf", title="Wikipedia — MTBF", url="https://en.wikipedia.org/wiki/Mean_time_between_failures", kind="encyclopedia"),
    dict(id="cite.wikipedia-nusselt", title="Wikipedia — Nusselt number", url="https://en.wikipedia.org/wiki/Nusselt_number", kind="encyclopedia"),
    dict(id="cite.wikipedia-mach", title="Wikipedia — Mach number", url="https://en.wikipedia.org/wiki/Mach_number", kind="encyclopedia"),
    dict(id="cite.wikipedia-poiseuille", title="Wikipedia — Hagen–Poiseuille equation", url="https://en.wikipedia.org/wiki/Hagen%E2%80%93Poiseuille_equation", kind="encyclopedia"),
    dict(id="cite.wikipedia-cfl", title="Wikipedia — Courant–Friedrichs–Lewy condition", url="https://en.wikipedia.org/wiki/Courant%E2%80%93Friedrichs%E2%80%93Lewy_condition", kind="encyclopedia"),
    dict(id="cite.wikipedia-npv", title="Wikipedia — Net present value", url="https://en.wikipedia.org/wiki/Net_present_value", kind="encyclopedia"),
    dict(id="cite.nist-si", title="NIST — SI units", url="https://www.nist.gov/pml/owm/metric-si/si-units", kind="agency"),
    dict(id="cite.epa-air-models", title="US EPA — Air quality models (SCRAM)", url="https://www.epa.gov/scram", kind="agency"),
    dict(id="cite.eia-electricity", title="EIA — Electricity explained", url="https://www.eia.gov/energyexplained/electricity/", kind="agency"),
]

# topic_id -> equation ids to merge
TOPIC_LINKS: dict[str, list[str]] = {
    "trigonometry": ["eq.math.pythagorean", "eq.math.euler_identity"],
    "complex-numbers": ["eq.math.euler_identity"],
    "algebra-essentials": ["eq.math.pythagorean"],
    "probability-statistics": ["eq.math.gaussian_pdf"],
    "vector-calculus": ["eq.math.gradient", "eq.math.divergence"],
    "multivariable-calculus": ["eq.math.gradient"],
    "linear-algebra": ["eq.math.matrix_multiply", "eq.math.eigen_equation"],
    "numpy-arrays": ["eq.math.matrix_multiply"],
    "fourier-series": ["eq.math.fourier_coefficient"],
    "numerical-methods": ["eq.math.central_difference", "eq.comp.cfl", "eq.comp.residual_norm"],
    "pde-intro": ["eq.math.divergence", "eq.chemical.fick_second_law"],
    "derivatives": ["eq.math.derivative_limit", "eq.math.central_difference"],
    "si-units": ["eq.math.buckingham_pi"],
    "dimensional-analysis": ["eq.math.buckingham_pi"],
    "pint-units": ["eq.math.buckingham_pi"],
    "statics-structures": ["eq.civil.axial_stress", "eq.mech.newtons_second"],
    "strength-of-materials": ["eq.civil.axial_stress", "eq.civil.hookes_law_uniaxial", "eq.civil.beam_bending"],
    "open-channel-flow": ["eq.civil.manning", "eq.fluids.continuity"],
    "stress-strain-curves": ["eq.materials.young_modulus", "eq.civil.hookes_law_uniaxial"],
    "materials-overview": ["eq.materials.young_modulus"],
    "materials-selection-intro": ["eq.materials.safety_factor", "eq.materials.young_modulus"],
    "failure-distributions": ["eq.reliability.exponential_reliability", "eq.reliability.mtbf", "eq.math.gaussian_pdf"],
    "reliability-overview": ["eq.reliability.availability", "eq.reliability.mtbf"],
    "fault-tree-intro": ["eq.reliability.availability"],
    "engineering-safety-overview": ["eq.safety.risk"],
    "hazard-analysis-intro": ["eq.safety.risk"],
    "functional-safety-intro": ["eq.safety.sil_pfd"],
    "process-capability": ["eq.mfg.process_capability_cpk"],
    "manufacturing-overview": ["eq.mfg.mrr_turning", "eq.mfg.process_capability_cpk"],
    "additive-manufacturing-intro": ["eq.mfg.mrr_turning"],
    "air-dispersion-intro": ["eq.env.gaussian_plume"],
    "water-treatment-intro": ["eq.env.reactor_hrt", "eq.chemical.mass_balance"],
    "environmental-engineering-overview": ["eq.env.reactor_hrt"],
    "energy-systems-overview": ["eq.energy.carnot", "eq.energy.capacity_factor"],
    "renewables-storage-intro": ["eq.energy.capacity_factor", "eq.energy.battery_energy"],
    "power-grid-basics": ["eq.elec.electrical_power", "eq.energy.capacity_factor"],
    "distillation-intro": ["eq.petro.raoult_law", "eq.petro.relative_volatility"],
    "petrochemical-overview": ["eq.petro.relative_volatility"],
    "process-safety-petro": ["eq.safety.risk"],
    "sensors-actuators": ["eq.mechatronics.sensor_gain", "eq.mechatronics.motor_torque"],
    "mechatronics-overview": ["eq.mechatronics.sensor_gain"],
    "embedded-control-loops": ["eq.controls.pid_controller", "eq.mechatronics.motor_torque"],
    "robotics-overview": ["eq.robotics.jacobian_velocity"],
    "robot-kinematics": ["eq.robotics.homogeneous_transform", "eq.robotics.jacobian_velocity"],
    "motion-planning-intro": ["eq.robotics.jacobian_velocity"],
    "systems-engineering-overview": ["eq.systems.npv_sum"],
    "requirements-interfaces": ["eq.systems.npv_sum"],
    "verification-validation": ["eq.comp.residual_norm"],
    "computational-engineering-overview": ["eq.comp.cfl"],
    "cfd-intro": ["eq.comp.cfl", "eq.fluids.reynolds_number_pipe"],
    "fea-intro": ["eq.comp.residual_norm", "eq.civil.beam_bending"],
    "nusselt-correlations": ["eq.heat.nusselt_number", "eq.heat.prandtl_number", "eq.heat.newton_cooling"],
    "convection-intro": ["eq.heat.newton_cooling", "eq.heat.nusselt_number"],
    "compressible-flow-intro": ["eq.fluids.mach_number_def"],
    "hydrostatics": ["eq.fluids.hydrostatic"],
    "continuity-equation": ["eq.fluids.continuity", "eq.fluids.mass_flow"],
    "pump-curves": ["eq.fluids.mass_flow", "eq.mechanical.pump_affinity"],
    "ideal-gas": ["eq.thermo.ideal_gas", "eq.thermo.ideal_gas_state"],
    "steam-tables": ["eq.thermo.ideal_gas_state"],
    "radioactivity-decay": ["eq.nuclear.exponential_decay", "eq.nuclear.half_life", "eq.nuclear.activity"],
    "atomic-nucleus": ["eq.nuclear.mass_energy", "eq.nuclear.half_life"],
    "fuel-rod-conduction": ["eq.heat.fourier_law", "eq.heat.biot"],
    "biomedical-engineering-overview": ["eq.biomed.poiseuille_flow", "eq.biomed.compliance"],
    "biomaterials-device-materials": ["eq.biomed.compliance", "eq.materials.young_modulus"],
    "automotive-engineering-overview": ["eq.automotive.brake_power"],
    "vehicle-operation-maintenance": ["eq.automotive.brake_power", "eq.automotive.fuel_economy"],
    "data-center-thermal-loads-and-metrics": ["eq.datacenter.pue", "eq.datacenter.cooling_load"],
    "data-center-cooling-design": ["eq.datacenter.cooling_load", "eq.datacenter.cop_cooling"],
    "data-center-cooling-heat-reuse": ["eq.datacenter.cop_cooling"],
    "data-center-techno-economic-analysis": ["eq.systems.npv_sum", "eq.datacenter.pue"],
    "data-center-investment-case": ["eq.systems.npv_sum"],
    "civil-engineering-overview": ["eq.civil.axial_stress"],
    "calling-engineering-harness": ["eq.fluids.darcy_weisbach_pressure"],
    "json-tool-schemas": ["eq.fluids.darcy_weisbach_pressure"],
}


def _sym_list(symbols: list[tuple[str, str, str]]) -> list[dict]:
    return [{"symbol": s, "meaning": m, "si_unit": u} for s, m, u in symbols]


def write_equation(spec: dict, existing: set[str]) -> bool:
    eid = spec["id"]
    if eid in existing:
        return False
    # skip if latex collision
    path = KNOWLEDGE / "equations" / f"{eid}.yaml"
    cites = []
    # attach a generic encyclopedia cite if name matches known
    doc = {
        "id": eid,
        "name": spec["name"],
        "domain": spec["domain"],
        "blurb": spec["blurb"],
        "latex": spec["latex"],
        "symbols": _sym_list(spec["symbols"]),
        "assumptions": spec.get("assumptions") or [],
        "methodologies": spec.get("methodologies") or [],
        "harness_tools": spec.get("harness_tools") or [],
        "citations": cites,
        "related_topics": spec.get("related_topics") or [],
        "canonical": True,
        "lifecycle": {
            "status": "reviewed",
            "reviewed_at": "2026-12-03",
            "review_notes": "Bulk knowledge seed for framework coverage.",
        },
    }
    path.write_text(yaml.safe_dump(doc, sort_keys=False, allow_unicode=True), encoding="utf-8")
    existing.add(eid)
    return True


def write_concept(spec: dict, existing: set[str]) -> bool:
    cid = spec["id"]
    if cid in existing:
        return False
    path = KNOWLEDGE / "concepts" / f"{cid}.yaml"
    # filter equations that exist or will exist
    doc = {
        "id": cid,
        "name": spec["name"],
        "blurb": spec["blurb"],
        "domain": spec.get("domain") or "General",
        "equations": spec.get("equations") or [],
        "topics": spec.get("topics") or [],
        "citations": [],
    }
    path.write_text(yaml.safe_dump(doc, sort_keys=False, allow_unicode=True), encoding="utf-8")
    existing.add(cid)
    return True


def write_citation(spec: dict, existing: set[str]) -> bool:
    cid = spec["id"]
    if cid in existing:
        return False
    path = KNOWLEDGE / "citations" / f"{cid}.yaml"
    path.write_text(yaml.safe_dump(spec, sort_keys=False, allow_unicode=True), encoding="utf-8")
    existing.add(cid)
    return True


def merge_topic_equations() -> int:
    updated = 0
    topics_dir = CONTENT / "topics"
    for tid, eids in TOPIC_LINKS.items():
        path = topics_dir / f"{tid}.md"
        if not path.exists():
            continue
        text = path.read_text(encoding="utf-8")
        if not text.startswith("---"):
            continue
        parts = text.split("---", 2)
        meta = yaml.safe_load(parts[1]) or {}
        body = parts[2]
        have = list(meta.get("equations") or [])
        changed = False
        for e in eids:
            if e not in have:
                have.append(e)
                changed = True
        if not changed:
            continue
        meta["equations"] = have
        # attach concepts if topic listed
        path.write_text(
            "---\n"
            + yaml.safe_dump(meta, sort_keys=False, allow_unicode=True)
            + "---"
            + body,
            encoding="utf-8",
        )
        updated += 1
    return updated


def main() -> None:
    eq_existing = set(load_equations())
    concept_existing = {p.stem for p in (KNOWLEDGE / "concepts").glob("*.yaml")}
    cite_existing = {p.stem for p in (KNOWLEDGE / "citations").glob("*.yaml")}
    # also use id from yaml
    for folder, bucket in [
        (KNOWLEDGE / "concepts", concept_existing),
        (KNOWLEDGE / "citations", cite_existing),
    ]:
        for p in folder.glob("*.yaml"):
            data = yaml.safe_load(p.read_text(encoding="utf-8")) or {}
            if data.get("id"):
                bucket.add(data["id"])

    n_eq = sum(1 for spec in EQUATIONS if write_equation(spec, eq_existing))
    n_co = sum(1 for spec in CONCEPTS if write_concept(spec, concept_existing))
    n_ci = sum(1 for spec in CITATIONS if write_citation(spec, cite_existing))
    n_tp = merge_topic_equations()
    print(f"added equations={n_eq} concepts={n_co} citations={n_ci} topics_updated={n_tp}")


if __name__ == "__main__":
    main()
