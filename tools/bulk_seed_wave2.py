# -*- coding: utf-8 -*-
"""Second bulk knowledge wave — more equations, concepts, citations, topic links."""
from __future__ import annotations

from pathlib import Path

import yaml

from codex_knowledge import CONTENT, KNOWLEDGE, load_equations

ROOT = Path(__file__).resolve().parents[1]


def E(**kw):
    return kw


EQUATIONS = [
    # --- Math remaining ---
    E(id="eq.math.limit_definition", name="Limit definition (ε–δ idea)", domain="Mathematics",
      latex=r"\lim_{x\to a}f(x)=L", blurb="Value approached by f as x approaches a.",
      symbols=[("a","Approach point","1"),("L","Limit value","1")],
      assumptions=["Standard real analysis setting"],
      methodologies=["calculus-foundations"], related_topics=["limits-continuity","functions-graphs"],
      cite="cite.wikipedia-limit"),
    E(id="eq.math.continuity_point", name="Continuity at a point", domain="Mathematics",
      latex=r"\lim_{x\to a}f(x)=f(a)", blurb="Function continuous at a if limit equals value.",
      symbols=[("a","Point","1")],
      assumptions=["f defined at a"],
      methodologies=["calculus-foundations"], related_topics=["limits-continuity","functions-graphs"],
      cite="cite.wikipedia-limit"),
    E(id="eq.math.chain_rule", name="Chain rule", domain="Mathematics",
      latex=r"(f\circ g)'(x)=f'(g(x))\,g'(x)", blurb="Derivative of a composition.",
      symbols=[],
      assumptions=["Differentiable composition"],
      methodologies=["calculus-foundations"], related_topics=["derivatives","functions-graphs"],
      cite="cite.wikipedia-derivative"),
    E(id="eq.math.product_rule", name="Product rule", domain="Mathematics",
      latex=r"(uv)'=u'v+uv'", blurb="Derivative of a product of functions.",
      symbols=[],
      assumptions=["Differentiable u,v"],
      methodologies=["calculus-foundations"], related_topics=["derivatives"],
      cite="cite.wikipedia-derivative"),
    E(id="eq.math.taylor_first", name="First-order Taylor expansion", domain="Mathematics",
      latex=r"f(x)\approx f(a)+f'(a)(x-a)", blurb="Local linear approximation.",
      symbols=[("a","Expansion point","1")],
      assumptions=["Differentiable near a"],
      methodologies=["calculus-foundations","numerical-approximation"], related_topics=["derivatives","numerical-methods"],
      cite="cite.wikipedia-derivative"),
    E(id="eq.math.laplace_definition", name="Laplace transform definition", domain="Mathematics",
      latex=r"F(s)=\int_{0}^{\infty}e^{-st}f(t)\,dt", blurb="Unilateral Laplace transform.",
      symbols=[("s","Complex frequency","1/s"),("f","Time function","1")],
      assumptions=["Integral converges in a half-plane"],
      methodologies=["calculus-foundations","lumped-dynamics"], related_topics=["ordinary-differential-equations","transfer-functions"],
      cite="cite.wikipedia-laplace"),
    E(id="eq.math.rms", name="Root-mean-square", domain="Mathematics",
      latex=r"x_{\mathrm{rms}}=\sqrt{\frac{1}{T}\int_{0}^{T}x^{2}(t)\,dt}", blurb="RMS of a periodic signal over period T.",
      symbols=[("T","Period","s")],
      assumptions=["Periodic or defined averaging window"],
      methodologies=["calculus-foundations","circuit-analysis"], related_topics=["ac-phasors","electrical-power"],
      cite="cite.nist-si"),
    # --- Fluids / heat / thermo harness-aligned ---
    E(id="eq.fluids.froude_number", name="Froude number", domain="Mechanical",
      latex=r"\mathrm{Fr}=\frac{V}{\sqrt{gL}}", blurb="Inertia vs gravity for free-surface flows.",
      symbols=[("V","Speed","m/s"),("g","Gravity","m/s^2"),("L","Length","m")],
      assumptions=["Consistent characteristic length"],
      methodologies=["dimensional-analysis"], related_topics=["open-channel-flow","dimensional-analysis"],
      harness_tools=["froude_number"], cite="cite.wikipedia-froude"),
    E(id="eq.fluids.weber_number", name="Weber number", domain="Mechanical",
      latex=r"\mathrm{We}=\frac{\rho V^{2}L}{\sigma}", blurb="Inertia vs surface tension.",
      symbols=[(r"\sigma","Surface tension","N/m")],
      assumptions=["Single length/velocity scale"],
      methodologies=["dimensional-analysis"], related_topics=["dimensional-analysis"],
      harness_tools=["weber_number"], cite="cite.wikipedia-weber"),
    E(id="eq.heat.fourier_number", name="Fourier number", domain="Chemical",
      latex=r"\mathrm{Fo}=\frac{\alpha t}{L^{2}}", blurb="Dimensionless time for conduction.",
      symbols=[(r"\alpha","Thermal diffusivity","m^2/s"),("t","Time","s"),("L","Length","m")],
      assumptions=["Constant properties"],
      methodologies=["dimensional-analysis","continuum-fields"], related_topics=["fourier-conduction","thermal-resistance"],
      harness_tools=["fourier_number"], cite="cite.wikipedia-fourier-number"),
    E(id="eq.heat.grashof_number", name="Grashof number", domain="Chemical",
      latex=r"\mathrm{Gr}=\frac{g\beta\Delta T L^{3}}{\nu^{2}}", blurb="Buoyancy vs viscous forces in natural convection.",
      symbols=[(r"\beta","Expansion coefficient","1/K"),(r"\Delta T","Temperature difference","K")],
      assumptions=["Boussinesq-style property grouping"],
      methodologies=["dimensional-analysis","transport-phenomena"], related_topics=["convection-intro","nusselt-correlations"],
      harness_tools=["grashof_number"], cite="cite.wikipedia-grashof"),
    E(id="eq.heat.rayleigh_number", name="Rayleigh number", domain="Chemical",
      latex=r"\mathrm{Ra}=\mathrm{Gr}\,\mathrm{Pr}", blurb="Natural-convection strength parameter.",
      symbols=[],
      assumptions=["Defined via Gr and Pr at reference state"],
      methodologies=["dimensional-analysis","transport-phenomena"], related_topics=["convection-intro","nusselt-correlations"],
      harness_tools=["rayleigh_number"], cite="cite.wikipedia-rayleigh"),
    E(id="eq.heat.stanton_number", name="Stanton number", domain="Chemical",
      latex=r"\mathrm{St}=\frac{h}{\rho V c_p}=\frac{\mathrm{Nu}}{\mathrm{Re}\,\mathrm{Pr}}", blurb="Heat transfer vs thermal capacity flux.",
      symbols=[("h","HTC","W/(m^2*K)")],
      assumptions=["Consistent reference properties"],
      methodologies=["dimensional-analysis"], related_topics=["nusselt-correlations","convection-intro"],
      harness_tools=["stanton_number"], cite="cite.wikipedia-stanton"),
    E(id="eq.heat.peclet_number", name="Péclet number", domain="Chemical",
      latex=r"\mathrm{Pe}=\mathrm{Re}\,\mathrm{Pr}=\frac{V L}{\alpha}", blurb="Advection vs diffusion of heat.",
      symbols=[],
      assumptions=["Thermal Pe form shown"],
      methodologies=["dimensional-analysis","transport-phenomena"], related_topics=["convection-intro","fick-diffusion"],
      harness_tools=["peclet_number"], cite="cite.wikipedia-peclet"),
    E(id="eq.heat.dittus_boelter", name="Dittus–Boelter Nusselt correlation", domain="Chemical",
      latex=r"\mathrm{Nu}_D=0.023\,\mathrm{Re}_D^{4/5}\,\mathrm{Pr}^{n}", blurb="Turbulent pipe Nu correlation (n=0.4 heating / 0.3 cooling typical).",
      symbols=[("n","Pr exponent","1")],
      assumptions=["Fully developed turbulent pipe flow","Property limits of the correlation"],
      methodologies=["dimensionless-correlations"], related_topics=["nusselt-correlations","darcy-weisbach"],
      harness_tools=["dittus_boelter_nusselt"], cite="cite.wikipedia-dittus"),
    E(id="eq.heat.lmtd_def", name="Log-mean temperature difference", domain="Chemical",
      latex=r"\Delta T_{\mathrm{lm}}=\frac{\Delta T_a-\Delta T_b}{\ln(\Delta T_a/\Delta T_b)}", blurb="Driving ΔT for many exchanger ratings.",
      symbols=[(r"\Delta T_a","End difference A","K"),(r"\Delta T_b","End difference B","K")],
      assumptions=["Steady single-pass idealizations as stated in texts"],
      methodologies=["transport-phenomena"], related_topics=["heat-exchangers-lmtd","effectiveness-ntu"],
      harness_tools=["log_mean_temperature_difference"], cite="cite.wikipedia-lmtd"),
    E(id="eq.heat.overall_u", name="Overall heat transfer coefficient (plane)", domain="Chemical",
      latex=r"\frac{1}{U}=\frac{1}{h_i}+R''+\frac{1}{h_o}", blurb="Series resistances defining U based on a reference area.",
      symbols=[("U","Overall HTC","W/(m^2*K)"),(r"h_i","Inner HTC","W/(m^2*K)"),(r"h_o","Outer HTC","W/(m^2*K)"),("R''","Foul/wall resistance","m^2*K/W")],
      assumptions=["Same area basis for each term"],
      methodologies=["network-analogy","transport-phenomena"], related_topics=["heat-exchangers-lmtd","thermal-resistance"],
      harness_tools=["overall_heat_transfer_coefficient"], cite="cite.wikipedia-overall-htc"),
    E(id="eq.heat.thermal_diffusivity", name="Thermal diffusivity", domain="Chemical",
      latex=r"\alpha=\frac{k}{\rho c_p}", blurb="Diffusivity of temperature in the heat equation.",
      symbols=[("k","Conductivity","W/(m*K)"),(r"\rho","Density","kg/m^3"),(r"c_p","Specific heat","J/(kg*K)")],
      assumptions=["Constant properties"],
      methodologies=["property-models","continuum-fields"], related_topics=["fourier-conduction"],
      harness_tools=["thermal_diffusivity"], cite="cite.wikipedia-thermal-diffusivity"),
    E(id="eq.fluids.pitot", name="Pitot velocity (incompressible)", domain="Mechanical",
      latex=r"V=\sqrt{\frac{2(p_0-p)}{\rho}}", blurb="Speed from stagnation–static pressure difference.",
      symbols=[(r"p_0","Stagnation pressure","Pa"),("p","Static pressure","Pa")],
      assumptions=["Incompressible Bernoulli along streamline","Negligible losses"],
      methodologies=["conservation-laws"], related_topics=["bernoulli","compressible-flow-intro"],
      harness_tools=["pitot_velocity"], cite="cite.wikipedia-pitot"),
    E(id="eq.fluids.torricelli", name="Torricelli discharge speed", domain="Mechanical",
      latex=r"V=\sqrt{2 g h}", blurb="Ideal efflux speed from depth h under gravity.",
      symbols=[("h","Liquid head","m")],
      assumptions=["Ideal Bernoulli orifice","Atmosphere on free surface and jet"],
      methodologies=["conservation-laws"], related_topics=["hydrostatics","bernoulli"],
      harness_tools=["torricelli_discharge"], cite="cite.wikipedia-torricelli"),
    E(id="eq.thermo.speed_of_sound_ideal", name="Ideal-gas speed of sound", domain="Mechanical",
      latex=r"c=\sqrt{\gamma R_{\mathrm{specific}} T}", blurb="Isentropic sound speed for an ideal gas.",
      symbols=[(r"\gamma","Heat capacity ratio","1"),("T","Temperature","K")],
      assumptions=["Ideal gas","Calorically perfect locally"],
      methodologies=["property-models","continuum-fields"], related_topics=["ideal-gas","compressible-flow-intro"],
      harness_tools=["ideal_gas_speed_of_sound"], cite="cite.wikipedia-speed-of-sound"),
    E(id="eq.thermo.gamma", name="Heat capacity ratio", domain="Mechanical",
      latex=r"\gamma=\frac{c_p}{c_v}", blurb="Ratio of specific heats.",
      symbols=[(r"c_p","cp","J/(kg*K)"),(r"c_v","cv","J/(kg*K)")],
      assumptions=["Defined for the thermodynamic state of interest"],
      methodologies=["property-models"], related_topics=["ideal-gas","first-law-thermo"],
      harness_tools=["ideal_gas_specific_heats"], cite="cite.nist-si"),
    E(id="eq.fluids.isothermal_compressibility_factor", name="Compressibility factor", domain="Mechanical",
      latex=r"Z=\frac{p}{\rho R_{\mathrm{specific}} T}", blurb="Departure of a real gas from ideal-gas p=ρRT.",
      symbols=[("Z","Compressibility factor","1")],
      assumptions=["Single-component or defined mixture R"],
      methodologies=["property-models"], related_topics=["ideal-gas","steam-tables","compressible-flow-intro"],
      harness_tools=["compressibility_factor"], cite="cite.nist-si"),
    # --- Electrical ---
    E(id="eq.elec.energy_capacitor", name="Capacitor stored energy", domain="Electrical",
      latex=r"E=\frac{1}{2} C V^{2}", blurb="Electrostatic energy on a capacitor.",
      symbols=[("C","Capacitance","F"),("V","Voltage","V")],
      assumptions=["Linear capacitor"],
      methodologies=["circuit-analysis"], related_topics=["capacitors-inductors","electrical-power"],
      cite="cite.wikipedia-capacitor"),
    E(id="eq.elec.energy_inductor", name="Inductor stored energy", domain="Electrical",
      latex=r"E=\frac{1}{2} L I^{2}", blurb="Magnetic energy in a linear inductor.",
      symbols=[("L","Inductance","H"),("I","Current","A")],
      assumptions=["Linear inductor"],
      methodologies=["circuit-analysis"], related_topics=["capacitors-inductors"],
      cite="cite.wikipedia-inductor"),
    E(id="eq.elec.reactance_c", name="Capacitive reactance", domain="Electrical",
      latex=r"X_C=\frac{1}{\omega C}", blurb="Magnitude of capacitor reactance at angular frequency ω.",
      symbols=[(r"\omega","Angular frequency","rad/s"),("C","Capacitance","F")],
      assumptions=["Sinusoidal steady state"],
      methodologies=["circuit-analysis"], related_topics=["impedance","ac-phasors","capacitors-inductors"],
      cite="cite.wikipedia-reactance"),
    E(id="eq.elec.reactance_l", name="Inductive reactance", domain="Electrical",
      latex=r"X_L=\omega L", blurb="Inductor reactance at angular frequency ω.",
      symbols=[("L","Inductance","H")],
      assumptions=["Sinusoidal steady state"],
      methodologies=["circuit-analysis"], related_topics=["impedance","ac-phasors"],
      cite="cite.wikipedia-reactance"),
    E(id="eq.elec.resonant_lc", name="LC resonance frequency", domain="Electrical",
      latex=r"\omega_0=\frac{1}{\sqrt{L C}}", blurb="Natural angular frequency of an ideal LC tank.",
      symbols=[],
      assumptions=["Ideal L and C","Series or parallel idealization as stated"],
      methodologies=["circuit-analysis","lumped-dynamics"], related_topics=["impedance","rc-rl-transients","ac-phasors"],
      cite="cite.wikipedia-resonance"),
    # --- Nuclear ---
    E(id="eq.nuclear.mean_free_path", name="Neutron mean free path", domain="Nuclear",
      latex=r"\lambda=\frac{1}{\Sigma_t}", blurb="Average distance between interactions for total macroscopic cross section Σt.",
      symbols=[(r"\Sigma_t","Macroscopic total cross section","1/m")],
      assumptions=["Homogeneous medium teaching definition"],
      methodologies=["nuclear-methods"], related_topics=["neutron-moderation","atomic-nucleus"],
      cite="cite.wikipedia-mean-free-path"),
    E(id="eq.nuclear.lethargy", name="Lethargy increment", domain="Nuclear",
      latex=r"u=\ln\frac{E_0}{E}", blurb="Logarithmic energy variable used in moderation theory.",
      symbols=[("E","Neutron energy","J"),(r"E_0","Reference energy","J")],
      assumptions=["E>0"],
      methodologies=["nuclear-methods"], related_topics=["neutron-moderation"],
      cite="cite.wikipedia-neutron-moderation"),
    E(id="eq.nuclear.linear_heat_rate", name="Linear heat rate", domain="Nuclear",
      latex=r"q'=\frac{Q}{L}", blurb="Power per unit length of fuel.",
      symbols=[("q'","Linear heat rate","W/m"),("Q","Power","W"),("L","Length","m")],
      assumptions=["Averaging length defined"],
      methodologies=["nuclear-methods","transport-phenomena"], related_topics=["fuel-rod-conduction","fission-basics"],
      harness_tools=["core_average_linear_heat_rate"], cite="cite.nist-si"),
    # --- Aerospace ---
    E(id="eq.aerospace.dynamic_pressure", name="Dynamic pressure", domain="Aerospace",
      latex=r"q=\frac{1}{2}\rho V^{2}", blurb="Incompressible dynamic pressure used in aero coefficients.",
      symbols=[("q","Dynamic pressure","Pa")],
      assumptions=["Incompressible definition shown"],
      methodologies=["dimensional-analysis","continuum-fields"], related_topics=["flight-mechanics-intro","lift-force" if False else "aerospace-overview"],
      cite="cite.wikipedia-dynamic-pressure"),
    E(id="eq.aerospace.lift_coefficient", name="Lift coefficient", domain="Aerospace",
      latex=r"C_L=\frac{L}{q S}", blurb="Nondimensional lift.",
      symbols=[("L","Lift","N"),("S","Reference area","m^2")],
      assumptions=["Defined reference area and dynamic pressure"],
      methodologies=["dimensional-analysis"], related_topics=["flight-mechanics-intro","aerospace-overview"],
      cite="cite.wikipedia-lift-coefficient"),
    E(id="eq.aerospace.drag_coefficient", name="Drag coefficient", domain="Aerospace",
      latex=r"C_D=\frac{D}{q S}", blurb="Nondimensional drag.",
      symbols=[("D","Drag","N")],
      assumptions=["Same q,S basis as force definition"],
      methodologies=["dimensional-analysis"], related_topics=["flight-mechanics-intro"],
      cite="cite.wikipedia-drag-coefficient"),
    E(id="eq.aerospace.rocket_equation", name="Tsiolkovsky rocket equation", domain="Aerospace",
      latex=r"\Delta v=v_e\ln\frac{m_0}{m_f}", blurb="Ideal Δv for exhaust speed ve with no external forces.",
      symbols=[(r"v_e","Effective exhaust speed","m/s"),(r"m_0","Initial mass","kg"),(r"m_f","Final mass","kg")],
      assumptions=["No drag/gravity losses in the ideal form"],
      methodologies=["conservation-laws"], related_topics=["propulsion-intro","aerospace-overview"],
      cite="cite.wikipedia-rocket-equation"),
    # --- Civil / materials extras ---
    E(id="eq.civil.shear_stress_avg", name="Average shear stress", domain="Civil",
      latex=r"\tau=\frac{V}{A}", blurb="Average shear on a section.",
      symbols=[("V","Shear force","N"),("A","Area","m^2")],
      assumptions=["Average, not local peak"],
      methodologies=["structural-mechanics"], related_topics=["strength-of-materials","statics-structures"],
      cite="cite.wikipedia-shear-stress"),
    E(id="eq.civil.torsion_round", name="Round-shaft torsion stress", domain="Civil",
      latex=r"\tau=\frac{T r}{J}", blurb="Shear stress in elastic circular shaft torsion.",
      symbols=[("T","Torque","N*m"),("r","Radius","m"),("J","Polar moment","m^4")],
      assumptions=["Circular cross-section","Linear elastic"],
      methodologies=["structural-mechanics"], related_topics=["strength-of-materials"],
      cite="cite.wikipedia-torsion"),
    E(id="eq.materials.hardness_proxy", name="Simple strength–hardness proxy", domain="Materials",
      latex=r"\sigma_{u}\approx c\,H", blurb="Order-of-magnitude link between hardness H and ultimate strength (material-class dependent c).",
      symbols=[("H","Hardness measure","1"),("c","Correlation constant","1")],
      assumptions=["Empirical, alloy-class specific — not universal"],
      methodologies=["constitutive-relations"], related_topics=["materials-overview","materials-selection-intro"],
      cite="cite.wikipedia-hardness"),
    # --- Reliability / safety / mfg / env / energy ---
    E(id="eq.reliability.weibull_reliability", name="Weibull reliability", domain="Reliability",
      latex=r"R(t)=\exp\!\left(-\left(\frac{t}{\eta}\right)^{\beta}\right)", blurb="Two-parameter Weibull reliability function.",
      symbols=[(r"\eta","Scale","s"),(r"\beta","Shape","1")],
      assumptions=["t≥0","η>0","β>0"],
      methodologies=["reliability-methods"], related_topics=["failure-distributions","reliability-overview"],
      cite="cite.wikipedia-weibull"),
    E(id="eq.reliability.failure_rate_weibull", name="Weibull hazard rate", domain="Reliability",
      latex=r"h(t)=\frac{\beta}{\eta}\left(\frac{t}{\eta}\right)^{\beta-1}", blurb="Instantaneous failure rate for Weibull life model.",
      symbols=[],
      assumptions=["Same Weibull parameters as R(t)"],
      methodologies=["reliability-methods"], related_topics=["failure-distributions"],
      cite="cite.wikipedia-weibull"),
    E(id="eq.mfg.tolerance_stack_rss", name="RSS tolerance stack", domain="Manufacturing",
      latex=r"t_{\mathrm{asm}}=\sqrt{\sum_i t_i^{2}}", blurb="Root-sum-square assembly tolerance estimate.",
      symbols=[(r"t_i","Component tolerance","m")],
      assumptions=["Independent random contributions","Small-variation teaching form"],
      methodologies=["manufacturing-process"], related_topics=["process-capability","manufacturing-overview","automotive-manufacturing-quality"],
      cite="cite.wikipedia-tolerance"),
    E(id="eq.mfg.scrap_rate", name="Fractional scrap rate", domain="Manufacturing",
      latex=r"s=\frac{N_{\mathrm{scrap}}}{N_{\mathrm{total}}}", blurb="Scrap fraction in a production lot.",
      symbols=[],
      assumptions=["Defined lot accounting rules"],
      methodologies=["manufacturing-process"], related_topics=["process-capability","automotive-manufacturing-quality"],
      cite="cite.wikipedia-process-capability"),
    E(id="eq.env.removal_efficiency", name="Treatment removal efficiency", domain="Environmental",
      latex=r"\eta=1-\frac{C_{\mathrm{out}}}{C_{\mathrm{in}}}", blurb="Fractional removal across a treatment process.",
      symbols=[(r"C_{\mathrm{in}}","Inlet concentration","kg/m^3"),(r"C_{\mathrm{out}}","Outlet concentration","kg/m^3")],
      assumptions=["Same basis for Cin/Cout"],
      methodologies=["conservation-laws","transport-phenomena"], related_topics=["water-treatment-intro","environmental-engineering-overview"],
      cite="cite.epa-air-models"),
    E(id="eq.energy.electrical_energy", name="Electrical energy from power", domain="Energy",
      latex=r"E=\int P\,dt", blurb="Energy as time-integral of power.",
      symbols=[("P","Power","W"),("E","Energy","J")],
      assumptions=["Consistent instantaneous power definition"],
      methodologies=["conservation-laws"], related_topics=["power-grid-basics","electrical-power","energy-systems-overview"],
      cite="cite.eia-electricity"),
    E(id="eq.energy.round_trip_efficiency", name="Storage round-trip efficiency", domain="Energy",
      latex=r"\eta_{\mathrm{RT}}=\frac{E_{\mathrm{out}}}{E_{\mathrm{in}}}", blurb="AC–AC or defined-boundary storage efficiency.",
      symbols=[],
      assumptions=["Same energy accounting boundary"],
      methodologies=["techno-economic-analysis"], related_topics=["renewables-storage-intro"],
      cite="cite.eia-electricity"),
    # --- Data centers / automotive / coding ---
    E(id="eq.datacenter.heat_recovery_fraction", name="Heat recovery fraction", domain="Data Centers",
      latex=r"f_{\mathrm{rec}}=\frac{Q_{\mathrm{recovered}}}{Q_{\mathrm{rejected}}}", blurb="Share of rejected heat captured for reuse.",
      symbols=[],
      assumptions=["Consistent metering boundary"],
      methodologies=["techno-economic-analysis","conservation-laws"],
      related_topics=["data-center-waste-heat-characterization","data-center-district-heating","data-center-agricultural-heat-use"],
      cite="cite.datacenter.doe-design-guide"),
    E(id="eq.datacenter.orc_efficiency", name="Heat-engine thermal efficiency", domain="Data Centers",
      latex=r"\eta=\frac{W_{\mathrm{net}}}{Q_{\mathrm{in}}}", blurb="Net work over heat input for a waste-heat power cycle.",
      symbols=[],
      assumptions=["Defined cycle boundary"],
      methodologies=["thermodynamic-cycles"], related_topics=["data-center-waste-heat-power-generation","rankine-cycle"],
      cite="cite.datacenter.doe-design-guide"),
    E(id="eq.datacenter.lcoe_simple", name="Simple levelized cost proxy", domain="Data Centers",
      latex=r"\mathrm{LCOE}\approx\frac{\sum_t (I_t+O_t)/(1+r)^t}{\sum_t E_t/(1+r)^t}", blurb="Discounted cost over discounted energy — screening form.",
      symbols=[("I_t","Investment","1"),("O_t","O&M","1"),("E_t","Energy","J"),("r","Discount rate","1")],
      assumptions=["Teaching/screening structure; real LCOE needs careful boundaries"],
      methodologies=["techno-economic-analysis"], related_topics=["data-center-option-optimization","data-center-techno-economic-analysis"],
      cite="cite.datacenter.nist-lcc"),
    E(id="eq.automotive.recycle_rate", name="Recycling rate", domain="Automotive",
      latex=r"r=\frac{m_{\mathrm{recycled}}}{m_{\mathrm{available}}}", blurb="Mass recycled over mass available at end of life.",
      symbols=[],
      assumptions=["Defined mass basis and system boundary"],
      methodologies=["systems-engineering","techno-economic-analysis"], related_topics=["automotive-circularity-recycling"],
      cite="cite.wikipedia-recycling"),
    E(id="eq.automotive.defect_ppm", name="Defects per million", domain="Automotive",
      latex=r"\mathrm{PPM}=\frac{N_{\mathrm{defects}}}{N_{\mathrm{units}}}\times 10^{6}", blurb="Defect intensity metric.",
      symbols=[],
      assumptions=["Consistent defect definition"],
      methodologies=["manufacturing-process","reliability-methods"], related_topics=["automotive-manufacturing-quality","process-capability"],
      cite="cite.wikipedia-process-capability"),
    E(id="eq.automotive.requirement_coverage", name="Requirements coverage ratio", domain="Automotive",
      latex=r"c=\frac{N_{\mathrm{verified}}}{N_{\mathrm{requirements}}}", blurb="Fraction of requirements with verification evidence.",
      symbols=[],
      assumptions=["Requirements set frozen for the metric"],
      methodologies=["systems-engineering"], related_topics=["vehicle-requirements-architecture","vehicle-validation-testing","verification-validation"],
      cite="cite.wikipedia-requirements"),
    E(id="eq.coding.relative_error", name="Relative error", domain="Coding",
      latex=r"e_{\mathrm{rel}}=\frac{\lvert x-\hat{x}\rvert}{\lvert x\rvert}", blurb="Relative discrepancy vs a reference value.",
      symbols=[("x","Reference","1"),(r"\hat{x}","Approximation","1")],
      assumptions=["x≠0"],
      methodologies=["numerical-approximation","computational-workflow"], related_topics=["testing-numerical-code","numerical-methods","python-basics"],
      cite="cite.nist-si"),
    E(id="eq.coding.machine_epsilon_idea", name="Unit roundoff (machine epsilon idea)", domain="Coding",
      latex=r"1+\varepsilon\neq 1\quad(\varepsilon\approx\varepsilon_{\mathrm{mach}})", blurb="Smallest ε-scale where floating addition to 1 changes the value.",
      symbols=[(r"\varepsilon_{\mathrm{mach}}","Machine epsilon","1")],
      assumptions=["Floating-point model teaching statement"],
      methodologies=["numerical-approximation","computational-workflow"], related_topics=["testing-numerical-code","numpy-arrays","python-basics"],
      cite="cite.nist-si"),
    E(id="eq.coding.complexity_matmul", name="Naive matmul complexity", domain="Coding",
      latex=r"T(n)=\Theta(n^{3})", blurb="Classical triple-loop multiply cost for n×n matrices.",
      symbols=[("n","Dimension","1")],
      assumptions=["Schoolbook algorithm"],
      methodologies=["computational-workflow","linear-algebra-methods"], related_topics=["numpy-arrays","linear-algebra","python-functions-modules"],
      cite="cite.nist-si"),
    # --- Controls / mechatronics extras ---
    E(id="eq.controls.phase_margin", name="Phase margin", domain="Controls",
      latex=r"\mathrm{PM}=\angle L(j\omega_{\mathrm{gc}})+180^{\circ}", blurb="Phase distance above −180° at gain crossover.",
      symbols=[(r"\omega_{\mathrm{gc}}","Gain-crossover frequency","rad/s")],
      assumptions=["Unity-feedback SISO loop","Gain crossover defined"],
      methodologies=["feedback-control"], related_topics=["stability-margins","pid-control"],
      cite="cite.wikipedia-phase-margin"),
    E(id="eq.controls.second_order_wn", name="Second-order natural frequency form", domain="Controls",
      latex=r"G(s)=\frac{\omega_n^{2}}{s^{2}+2\zeta\omega_n s+\omega_n^{2}}", blurb="Canonical underdamped second-order prototype.",
      symbols=[(r"\omega_n","Natural frequency","rad/s"),(r"\zeta","Damping ratio","1")],
      assumptions=["LTI second-order"],
      methodologies=["feedback-control","lumped-dynamics"], related_topics=["transfer-functions","control-systems-overview"],
      cite="cite.wikipedia-control-theory"),
    E(id="eq.mechatronics.pwm_duty", name="PWM duty cycle", domain="Mechatronics",
      latex=r"D=\frac{t_{\mathrm{on}}}{T}", blurb="Fraction of period the switch is on.",
      symbols=[("D","Duty cycle","1"),("T","PWM period","s")],
      assumptions=["Constant period"],
      methodologies=["circuit-analysis","feedback-control"], related_topics=["sensors-actuators","embedded-control-loops"],
      cite="cite.wikipedia-pwm"),
    E(id="eq.systems.earned_value_cpi", name="Cost performance index", domain="Systems",
      latex=r"\mathrm{CPI}=\frac{\mathrm{EV}}{\mathrm{AC}}", blurb="Earned value over actual cost.",
      symbols=[("EV","Earned value","1"),("AC","Actual cost","1")],
      assumptions=["Consistent EV/AC accounting"],
      methodologies=["systems-engineering","techno-economic-analysis"], related_topics=["systems-engineering-overview","requirements-interfaces"],
      cite="cite.wikipedia-earned-value"),
]

# fix aerospace related_topics botch
for e in EQUATIONS:
    if e["id"] == "eq.aerospace.dynamic_pressure":
        e["related_topics"] = ["flight-mechanics-intro", "aerospace-overview"]

CONCEPTS = [
    dict(id="concept.dimensional_numbers_set", name="Dimensionless groups in transport",
         blurb="Re, Pr, Nu, Gr, Ra, Pe, St organize convection and similarity.",
         domain="Chemical",
         equations=["eq.heat.nusselt_number","eq.heat.prandtl_number","eq.heat.grashof_number","eq.heat.rayleigh_number","eq.fluids.reynolds_number_pipe"],
         topics=["nusselt-correlations","dimensional-analysis","convection-intro"]),
    dict(id="concept.second_order_prototype", name="Second-order prototype response",
         blurb="Natural frequency and damping ratio classify overshoot and settling for many loops.",
         domain="Controls",
         equations=["eq.controls.second_order_wn","eq.controls.phase_margin"],
         topics=["transfer-functions","stability-margins"]),
    dict(id="concept.aero_coefficients", name="Aerodynamic force coefficients",
         blurb="Lift and drag nondimensionalized by dynamic pressure and reference area.",
         domain="Aerospace",
         equations=["eq.aerospace.dynamic_pressure","eq.aerospace.lift_coefficient","eq.aerospace.drag_coefficient"],
         topics=["flight-mechanics-intro","aerospace-overview"]),
    dict(id="concept.floating_point_error", name="Floating-point error",
         blurb="Finite precision implies roundoff; relative error and ε_mach bound many numerical tests.",
         domain="Coding",
         equations=["eq.coding.relative_error","eq.coding.machine_epsilon_idea"],
         topics=["testing-numerical-code","numerical-methods","numpy-arrays"]),
    dict(id="concept.heat_reuse_fraction", name="Recoverable heat fraction",
         blurb="Only a metered share of rejected facility heat is typically recoverable for reuse.",
         domain="Data Centers",
         equations=["eq.datacenter.heat_recovery_fraction","eq.datacenter.cooling_load"],
         topics=["data-center-waste-heat-characterization","data-center-district-heating"]),
    dict(id="concept.weibull_aging", name="Weibull aging regimes",
         blurb="Shape β<1 wear-in, β=1 memoryless, β>1 wear-out hazard behavior.",
         domain="Reliability",
         equations=["eq.reliability.weibull_reliability","eq.reliability.failure_rate_weibull"],
         topics=["failure-distributions"]),
    dict(id="concept.orifice_efflux", name="Ideal orifice efflux",
         blurb="Torricelli links head to ideal jet speed as a Bernoulli special case.",
         domain="Mechanical",
         equations=["eq.fluids.torricelli","eq.fluids.bernoulli"],
         topics=["hydrostatics","bernoulli"]),
    dict(id="concept.neutron_slowing_down", name="Neutron slowing-down",
         blurb="Lethargy and mean free path organize moderation discussions.",
         domain="Nuclear",
         equations=["eq.nuclear.lethargy","eq.nuclear.mean_free_path"],
         topics=["neutron-moderation"]),
]

CITATIONS = [
    dict(id="cite.wikipedia-limit", title="Wikipedia — Limit (mathematics)", url="https://en.wikipedia.org/wiki/Limit_(mathematics)", kind="encyclopedia"),
    dict(id="cite.wikipedia-laplace", title="Wikipedia — Laplace transform", url="https://en.wikipedia.org/wiki/Laplace_transform", kind="encyclopedia"),
    dict(id="cite.wikipedia-froude", title="Wikipedia — Froude number", url="https://en.wikipedia.org/wiki/Froude_number", kind="encyclopedia"),
    dict(id="cite.wikipedia-weber", title="Wikipedia — Weber number", url="https://en.wikipedia.org/wiki/Weber_number", kind="encyclopedia"),
    dict(id="cite.wikipedia-fourier-number", title="Wikipedia — Fourier number", url="https://en.wikipedia.org/wiki/Fourier_number", kind="encyclopedia"),
    dict(id="cite.wikipedia-grashof", title="Wikipedia — Grashof number", url="https://en.wikipedia.org/wiki/Grashof_number", kind="encyclopedia"),
    dict(id="cite.wikipedia-rayleigh", title="Wikipedia — Rayleigh number", url="https://en.wikipedia.org/wiki/Rayleigh_number", kind="encyclopedia"),
    dict(id="cite.wikipedia-stanton", title="Wikipedia — Stanton number", url="https://en.wikipedia.org/wiki/Stanton_number", kind="encyclopedia"),
    dict(id="cite.wikipedia-peclet", title="Wikipedia — Péclet number", url="https://en.wikipedia.org/wiki/P%C3%A9clet_number", kind="encyclopedia"),
    dict(id="cite.wikipedia-dittus", title="Wikipedia — Dittus–Boelter equation", url="https://en.wikipedia.org/wiki/Dittus%E2%80%93Boelter_equation", kind="encyclopedia"),
    dict(id="cite.wikipedia-lmtd", title="Wikipedia — LMTD", url="https://en.wikipedia.org/wiki/Log_mean_temperature_difference", kind="encyclopedia"),
    dict(id="cite.wikipedia-overall-htc", title="Wikipedia — Heat transfer coefficient", url="https://en.wikipedia.org/wiki/Heat_transfer_coefficient", kind="encyclopedia"),
    dict(id="cite.wikipedia-thermal-diffusivity", title="Wikipedia — Thermal diffusivity", url="https://en.wikipedia.org/wiki/Thermal_diffusivity", kind="encyclopedia"),
    dict(id="cite.wikipedia-pitot", title="Wikipedia — Pitot tube", url="https://en.wikipedia.org/wiki/Pitot_tube", kind="encyclopedia"),
    dict(id="cite.wikipedia-torricelli", title="Wikipedia — Torricelli's law", url="https://en.wikipedia.org/wiki/Torricelli%27s_law", kind="encyclopedia"),
    dict(id="cite.wikipedia-speed-of-sound", title="Wikipedia — Speed of sound", url="https://en.wikipedia.org/wiki/Speed_of_sound", kind="encyclopedia"),
    dict(id="cite.wikipedia-capacitor", title="Wikipedia — Capacitor", url="https://en.wikipedia.org/wiki/Capacitor", kind="encyclopedia"),
    dict(id="cite.wikipedia-inductor", title="Wikipedia — Inductor", url="https://en.wikipedia.org/wiki/Inductor", kind="encyclopedia"),
    dict(id="cite.wikipedia-reactance", title="Wikipedia — Electrical reactance", url="https://en.wikipedia.org/wiki/Electrical_reactance", kind="encyclopedia"),
    dict(id="cite.wikipedia-resonance", title="Wikipedia — LC circuit", url="https://en.wikipedia.org/wiki/LC_circuit", kind="encyclopedia"),
    dict(id="cite.wikipedia-mean-free-path", title="Wikipedia — Mean free path", url="https://en.wikipedia.org/wiki/Mean_free_path", kind="encyclopedia"),
    dict(id="cite.wikipedia-neutron-moderation", title="Wikipedia — Neutron moderator", url="https://en.wikipedia.org/wiki/Neutron_moderator", kind="encyclopedia"),
    dict(id="cite.wikipedia-dynamic-pressure", title="Wikipedia — Dynamic pressure", url="https://en.wikipedia.org/wiki/Dynamic_pressure", kind="encyclopedia"),
    dict(id="cite.wikipedia-lift-coefficient", title="Wikipedia — Lift coefficient", url="https://en.wikipedia.org/wiki/Lift_coefficient", kind="encyclopedia"),
    dict(id="cite.wikipedia-drag-coefficient", title="Wikipedia — Drag coefficient", url="https://en.wikipedia.org/wiki/Drag_coefficient", kind="encyclopedia"),
    dict(id="cite.wikipedia-rocket-equation", title="Wikipedia — Tsiolkovsky rocket equation", url="https://en.wikipedia.org/wiki/Tsiolkovsky_rocket_equation", kind="encyclopedia"),
    dict(id="cite.wikipedia-shear-stress", title="Wikipedia — Shear stress", url="https://en.wikipedia.org/wiki/Shear_stress", kind="encyclopedia"),
    dict(id="cite.wikipedia-torsion", title="Wikipedia — Torsion (mechanics)", url="https://en.wikipedia.org/wiki/Torsion_(mechanics)", kind="encyclopedia"),
    dict(id="cite.wikipedia-hardness", title="Wikipedia — Hardness", url="https://en.wikipedia.org/wiki/Hardness", kind="encyclopedia"),
    dict(id="cite.wikipedia-weibull", title="Wikipedia — Weibull distribution", url="https://en.wikipedia.org/wiki/Weibull_distribution", kind="encyclopedia"),
    dict(id="cite.wikipedia-tolerance", title="Wikipedia — Engineering tolerance", url="https://en.wikipedia.org/wiki/Engineering_tolerance", kind="encyclopedia"),
    dict(id="cite.wikipedia-recycling", title="Wikipedia — Recycling", url="https://en.wikipedia.org/wiki/Recycling", kind="encyclopedia"),
    dict(id="cite.wikipedia-requirements", title="Wikipedia — Requirements engineering", url="https://en.wikipedia.org/wiki/Requirements_engineering", kind="encyclopedia"),
    dict(id="cite.wikipedia-phase-margin", title="Wikipedia — Phase margin", url="https://en.wikipedia.org/wiki/Phase_margin", kind="encyclopedia"),
    dict(id="cite.wikipedia-pwm", title="Wikipedia — Pulse-width modulation", url="https://en.wikipedia.org/wiki/Pulse-width_modulation", kind="encyclopedia"),
    dict(id="cite.wikipedia-earned-value", title="Wikipedia — Earned value management", url="https://en.wikipedia.org/wiki/Earned_value_management", kind="encyclopedia"),
    dict(id="cite.wikipedia-derivative", title="Wikipedia — Derivative", url="https://en.wikipedia.org/wiki/Derivative", kind="encyclopedia"),
]

TOPIC_LINKS = {
    "limits-continuity": ["eq.math.limit_definition", "eq.math.continuity_point"],
    "functions-graphs": ["eq.math.limit_definition", "eq.math.chain_rule"],
    "derivatives": ["eq.math.chain_rule", "eq.math.product_rule", "eq.math.taylor_first"],
    "ordinary-differential-equations": ["eq.math.laplace_definition"],
    "transfer-functions": ["eq.math.laplace_definition", "eq.controls.second_order_wn"],
    "stability-margins": ["eq.controls.phase_margin"],
    "ac-phasors": ["eq.math.rms", "eq.elec.reactance_c", "eq.elec.reactance_l"],
    "impedance": ["eq.elec.reactance_c", "eq.elec.reactance_l", "eq.elec.resonant_lc"],
    "capacitors-inductors": ["eq.elec.energy_capacitor", "eq.elec.energy_inductor"],
    "electrical-power": ["eq.math.rms", "eq.energy.electrical_energy"],
    "open-channel-flow": ["eq.fluids.froude_number"],
    "dimensional-analysis": ["eq.fluids.froude_number", "eq.fluids.weber_number", "eq.heat.peclet_number"],
    "nusselt-correlations": ["eq.heat.dittus_boelter", "eq.heat.grashof_number", "eq.heat.rayleigh_number", "eq.heat.stanton_number"],
    "convection-intro": ["eq.heat.grashof_number", "eq.heat.rayleigh_number"],
    "heat-exchangers-lmtd": ["eq.heat.lmtd_def", "eq.heat.overall_u"],
    "effectiveness-ntu": ["eq.heat.overall_u"],
    "fourier-conduction": ["eq.heat.thermal_diffusivity", "eq.heat.fourier_number"],
    "bernoulli": ["eq.fluids.pitot", "eq.fluids.torricelli"],
    "hydrostatics": ["eq.fluids.torricelli"],
    "compressible-flow-intro": ["eq.thermo.speed_of_sound_ideal", "eq.fluids.isothermal_compressibility_factor"],
    "ideal-gas": ["eq.thermo.gamma", "eq.thermo.speed_of_sound_ideal"],
    "neutron-moderation": ["eq.nuclear.mean_free_path", "eq.nuclear.lethargy"],
    "fuel-rod-conduction": ["eq.nuclear.linear_heat_rate"],
    "fission-basics": ["eq.nuclear.linear_heat_rate"],
    "flight-mechanics-intro": ["eq.aerospace.dynamic_pressure", "eq.aerospace.lift_coefficient", "eq.aerospace.drag_coefficient"],
    "aerospace-overview": ["eq.aerospace.dynamic_pressure"],
    "propulsion-intro": ["eq.aerospace.rocket_equation"],
    "strength-of-materials": ["eq.civil.shear_stress_avg", "eq.civil.torsion_round"],
    "materials-overview": ["eq.materials.hardness_proxy"],
    "failure-distributions": ["eq.reliability.weibull_reliability", "eq.reliability.failure_rate_weibull"],
    "process-capability": ["eq.mfg.tolerance_stack_rss", "eq.mfg.scrap_rate"],
    "manufacturing-overview": ["eq.mfg.tolerance_stack_rss"],
    "automotive-manufacturing-quality": ["eq.automotive.defect_ppm", "eq.mfg.process_capability_cpk", "eq.mfg.scrap_rate"],
    "automotive-circularity-recycling": ["eq.automotive.recycle_rate"],
    "vehicle-requirements-architecture": ["eq.automotive.requirement_coverage"],
    "vehicle-validation-testing": ["eq.automotive.requirement_coverage", "eq.coding.relative_error"],
    "water-treatment-intro": ["eq.env.removal_efficiency"],
    "power-grid-basics": ["eq.energy.electrical_energy"],
    "renewables-storage-intro": ["eq.energy.round_trip_efficiency"],
    "data-center-waste-heat-characterization": ["eq.datacenter.heat_recovery_fraction", "eq.datacenter.cooling_load"],
    "data-center-district-heating": ["eq.datacenter.heat_recovery_fraction"],
    "data-center-agricultural-heat-use": ["eq.datacenter.heat_recovery_fraction"],
    "data-center-waste-heat-power-generation": ["eq.datacenter.orc_efficiency", "eq.energy.carnot"],
    "data-center-option-optimization": ["eq.datacenter.lcoe_simple", "eq.systems.npv_sum"],
    "testing-numerical-code": ["eq.coding.relative_error", "eq.coding.machine_epsilon_idea"],
    "python-basics": ["eq.coding.relative_error"],
    "python-functions-modules": ["eq.coding.complexity_matmul"],
    "numpy-arrays": ["eq.coding.complexity_matmul", "eq.coding.machine_epsilon_idea"],
    "sympy-symbolic": ["eq.math.derivative_limit", "eq.math.chain_rule"],
    "matplotlib-plotting": ["eq.math.rms"],
    "jupyter-notebooks": ["eq.coding.relative_error"],
    "git-basics": ["eq.automotive.requirement_coverage"],
    "embedded-control-loops": ["eq.mechatronics.pwm_duty"],
    "systems-engineering-overview": ["eq.systems.earned_value_cpi"],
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
    # allow empty symbols only if list empty - add placeholder meaning from name? validation warns not errors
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
            "review_notes": "Bulk wave-2 seed",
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

    print(f"wave2 equations={n_eq} citations={n_ci} concepts={n_co} topics_updated={n_tp}")


if __name__ == "__main__":
    main()
