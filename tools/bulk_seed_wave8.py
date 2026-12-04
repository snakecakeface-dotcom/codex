# -*- coding: utf-8 -*-
"""Eighth bulk knowledge wave — optics-free depth across remaining gaps."""
from __future__ import annotations

from pathlib import Path

import yaml

from codex_knowledge import CONTENT, KNOWLEDGE, load_equations


def E(**kw):
    return kw


EQUATIONS = [
    E(id="eq.mech.angular_momentum", name="Angular momentum (particle)", domain="Mechanical",
      latex=r"\mathbf{H}=\mathbf{r}\times m\mathbf{v}", blurb="Moment of linear momentum about a point.",
      symbols=[(r"\mathbf{H}", "Angular momentum", "kg*m^2/s"), (r"\mathbf{r}", "Position", "m"),
               ("m", "Mass", "kg"), (r"\mathbf{v}", "Velocity", "m/s")],
      assumptions=["Particle model"],
      methodologies=["conservation-laws", "lumped-dynamics"],
      related_topics=["robot-dynamics", "flight-mechanics-intro", "statics-structures"],
      cite="cite.wikipedia-angular-momentum"),
    E(id="eq.mech.rigid_euler", name="Euler rotational equation (principal)", domain="Mechanical",
      latex=r"M_1=I_1\dot{\omega}_1-(I_2-I_3)\omega_2\omega_3", blurb="Principal-axis Euler equation component.",
      symbols=[("M_1", "Moment component", "N*m"), ("I_1", "Principal inertia", "kg*m^2"),
               (r"\omega", "Angular velocity", "rad/s")],
      assumptions=["Principal body axes", "Rigid body"],
      methodologies=["lumped-dynamics", "conservation-laws"],
      related_topics=["robot-dynamics", "aircraft-stability-control", "flight-mechanics-intro"],
      cite="cite.wikipedia-euler-equations"),
    E(id="eq.fluids.orifice_flow", name="Orifice discharge", domain="Mechanical",
      latex=r"Q=C_d A\sqrt{2\Delta p/\rho}", blurb="Incompressible orifice volume flow.",
      symbols=[("Q", "Flow", "m^3/s"), ("C_d", "Discharge coeff", "1"), ("A", "Area", "m^2"),
               (r"\Delta p", "Pressure drop", "Pa"), (r"\rho", "Density", "kg/m^3")],
      assumptions=["Incompressible", "Empirical Cd"],
      methodologies=["dimensional-analysis", "transport-phenomena"],
      related_topics=["bernoulli", "minor-losses", "pump-curves"],
      cite="cite.wikipedia-orifice"),
    E(id="eq.fluids.stokes_drag", name="Stokes drag", domain="Mechanical",
      latex=r"F_d=6\pi\mu R V", blurb="Low-Re drag on a sphere.",
      symbols=[("F_d", "Drag", "N"), (r"\mu", "Viscosity", "Pa*s"), ("R", "Radius", "m"), ("V", "Speed", "m/s")],
      assumptions=["Re≪1", "Rigid sphere", "Infinite fluid"],
      methodologies=["transport-phenomena", "dimensional-analysis"],
      related_topics=["reynolds-number", "dimensional-analysis", "physiological-fluid-mechanics"],
      cite="cite.wikipedia-stokes"),
    E(id="eq.heat.view_factor_reciprocity", name="View-factor reciprocity", domain="Chemical",
      latex=r"A_i F_{ij}=A_j F_{ji}", blurb="Area-weighted radiation view-factor reciprocity.",
      symbols=[("A_i", "Area i", "m^2"), ("F_{ij}", "View factor i→j", "1")],
      assumptions=["Diffuse surfaces"],
      methodologies=["transport-phenomena"],
      related_topics=["radiation-intro"],
      cite="cite.wikipedia-view-factor"),
    E(id="eq.chem.equilibrium_const", name="Concentration equilibrium constant", domain="Chemical",
      latex=r"K_c=\prod_i C_i^{\nu_i}", blurb="Equilibrium constant from stoichiometric powers of concentrations.",
      symbols=[("K_c", "Equilibrium constant", "1"), ("C_i", "Concentration", "mol/m^3"),
               (r"\nu_i", "Stoich coeff", "1")],
      assumptions=["Ideal constant-density mixture form"],
      methodologies=["property-models", "thermodynamic-cycles"],
      related_topics=["chemical-kinetics-intro", "reaction-stoichiometry", "reactors-intro"],
      cite="cite.wikipedia-equilibrium-constant"),
    E(id="eq.elec.rlc_impedance", name="Series RLC impedance", domain="Electrical",
      latex=r"Z=R+j\omega L+\frac{1}{j\omega C}", blurb="Complex impedance of series R, L, and C.",
      symbols=[("Z", "Impedance", "ohm"), ("R", "Resistance", "ohm"), ("L", "Inductance", "H"),
               ("C", "Capacitance", "F"), (r"\omega", "Angular frequency", "rad/s")],
      assumptions=["Sinusoidal steady state"],
      methodologies=["circuit-analysis"],
      related_topics=["impedance", "ac-phasors", "capacitors-inductors"],
      cite="cite.wikipedia-rlc"),
    E(id="eq.elec.decibel_power", name="Power decibel", domain="Electrical",
      latex=r"G_{\mathrm{dB}}=10\log_{10}\frac{P}{P_0}", blurb="Power gain/level in decibels.",
      symbols=[(r"G_{\mathrm{dB}}", "Level", "1"), ("P", "Power", "W"), ("P_0", "Reference power", "W")],
      assumptions=["P,P0>0"],
      methodologies=["circuit-analysis", "feedback-control"],
      related_topics=["stability-margins", "electrical-power", "biomedical-instrumentation"],
      cite="cite.wikipedia-decibel"),
    E(id="eq.controls.state_space", name="Linear state-space model", domain="Controls",
      latex=r"\dot{x}=Ax+Bu,\quad y=Cx+Du", blurb="LTI state, input, and output equations.",
      symbols=[("x", "State", "1"), ("u", "Input", "1"), ("y", "Output", "1"),
               ("A", "Dynamics matrix", "1"), ("B", "Input matrix", "1"), ("C", "Output matrix", "1"),
               ("D", "Feedthrough", "1")],
      assumptions=["Linear time-invariant"],
      methodologies=["feedback-control", "linear-algebra-methods", "lumped-dynamics"],
      related_topics=["control-systems-overview", "transfer-functions", "pid-control"],
      cite="cite.wikipedia-state-space"),
    E(id="eq.controls.lyapunov_idea", name="Quadratic Lyapunov candidate", domain="Controls",
      latex=r"V(x)=x^{T}Px,\quad P=P^{T}>0", blurb="Common positive-definite Lyapunov function candidate.",
      symbols=[("V", "Lyapunov function", "1"), ("x", "State", "1"), ("P", "Weighting matrix", "1")],
      assumptions=["Continuous-time state-space setting"],
      methodologies=["feedback-control", "linear-algebra-methods"],
      related_topics=["stability-margins", "control-systems-overview"],
      cite="cite.wikipedia-lyapunov"),
    E(id="eq.aerospace.ceiling_roc", name="Rate of climb", domain="Aerospace",
      latex=r"\mathrm{ROC}=\frac{P_{\mathrm{avail}}-P_{\mathrm{req}}}{W}", blurb="Excess power over weight.",
      symbols=[("ROC", "Rate of climb", "m/s"), (r"P_{\mathrm{avail}}", "Available power", "W"),
               (r"P_{\mathrm{req}}", "Required power", "W"), ("W", "Weight", "N")],
      assumptions=["Quasi-steady climb performance model"],
      methodologies=["lumped-dynamics", "techno-economic-analysis"],
      related_topics=["flight-mechanics-intro", "propulsion-intro", "aerospace-overview"],
      cite="cite.wikipedia-rate-of-climb"),
    E(id="eq.nuclear.four_factor", name="Four-factor k∞", domain="Nuclear",
      latex=r"k_{\infty}=\eta\varepsilon pf", blurb="Four-factor infinite-medium multiplication (same grouping as condensed six-factor).",
      symbols=[(r"k_{\infty}", "Infinite k", "1"), (r"\eta", "Eta", "1"), (r"\varepsilon", "Fast fission", "1"),
               ("p", "Resonance escape", "1"), ("f", "Thermal utilization", "1")],
      assumptions=["Homogeneous lattice"],
      methodologies=["nuclear-methods"],
      related_topics=["criticality-intro", "fission-basics", "neutron-moderation"],
      cite="cite.wikipedia-six-factor"),
    E(id="eq.civil.mohr_circle_tau", name="Max shear (plane stress)", domain="Civil",
      latex=r"\tau_{\max}=\sqrt{\left(\frac{\sigma_x-\sigma_y}{2}\right)^{2}+\tau_{xy}^{2}}",
      blurb="In-plane maximum shear from Mohr's circle.",
      symbols=[(r"\tau_{\max}", "Max shear", "Pa"), (r"\sigma_x", "Normal x", "Pa"),
               (r"\sigma_y", "Normal y", "Pa"), (r"\tau_{xy}", "Shear", "Pa")],
      assumptions=["Plane stress element"],
      methodologies=["structural-mechanics"],
      related_topics=["strength-of-materials", "stress-strain-curves"],
      cite="cite.wikipedia-mohr"),
    E(id="eq.materials.fatigue_basquin", name="Basquin fatigue relation", domain="Materials",
      latex=r"\sigma_a=\sigma_f'(2N_f)^{b}", blurb="High-cycle stress–life power law.",
      symbols=[(r"\sigma_a", "Stress amplitude", "Pa"), (r"\sigma_f'", "Fatigue strength coeff", "Pa"),
               ("N_f", "Cycles to failure", "1"), ("b", "Fatigue exponent", "1")],
      assumptions=["High-cycle regime", "Constant amplitude"],
      methodologies=["structural-mechanics", "reliability-methods"],
      related_topics=["materials-selection-intro", "reliability-overview", "strength-of-materials"],
      cite="cite.wikipedia-fatigue"),
    E(id="eq.mfg.taylor_tool_life", name="Taylor tool-life equation", domain="Manufacturing",
      latex=r"VT^{n}=C", blurb="Cutting speed–tool life power law.",
      symbols=[("V", "Cutting speed", "m/s"), ("T", "Tool life", "s"), ("n", "Exponent", "1"), ("C", "Constant", "1")],
      assumptions=["Defined wear endpoint"],
      methodologies=["manufacturing-process"],
      related_topics=["manufacturing-overview", "process-capability"],
      cite="cite.wikipedia-taylor-tool"),
    E(id="eq.robotics.dh_transform", name="Homogeneous transform idea", domain="Robotics",
      latex=r"T=\begin{bmatrix}R&p\\0&1\end{bmatrix}", blurb="SE(3) pose as rotation plus translation.",
      symbols=[("T", "Homogeneous transform", "1"), ("R", "Rotation", "1"), ("p", "Translation", "m")],
      assumptions=["Rigid frames"],
      methodologies=["linear-algebra-methods", "systems-engineering"],
      related_topics=["robot-kinematics", "robotics-overview", "motion-planning-intro"],
      cite="cite.wikipedia-forward-kinematics"),
    E(id="eq.mechatronics.encoder_resolution", name="Encoder angular resolution", domain="Mechatronics",
      latex=r"\Delta\theta=\frac{2\pi}{N_{\mathrm{cpr}}}", blurb="Angle per count for an N-cpr encoder.",
      symbols=[(r"\Delta\theta", "Angle step", "rad"), (r"N_{\mathrm{cpr}}", "Counts per rev", "1")],
      assumptions=["Ideal quadrature counting as defined"],
      methodologies=["circuit-analysis", "systems-engineering"],
      related_topics=["sensors-actuators", "embedded-control-loops", "mechatronics-overview"],
      cite="cite.wikipedia-encoder"),
    E(id="eq.energy.exergy_heat", name="Heat exergy (Carnot factor)", domain="Energy",
      latex=r"Ex_Q=Q\left(1-\frac{T_0}{T}\right)", blurb="Work potential of heat Q at temperature T vs ambient T0.",
      symbols=[("Ex_Q", "Heat exergy", "J"), ("Q", "Heat", "J"), ("T", "Source temperature", "K"),
               ("T_0", "Ambient", "K")],
      assumptions=["Heat transfer at uniform T"],
      methodologies=["thermodynamic-cycles", "techno-economic-analysis"],
      related_topics=["second-law-thermo", "renewables-storage-intro", "data-center-waste-heat-power-generation"],
      cite="cite.wikipedia-exergy"),
    E(id="eq.datacenter.cuf", name="Capacity utilization factor", domain="Data Centers",
      latex=r"\mathrm{CUF}=\frac{P_{\mathrm{avg}}}{P_{\mathrm{rated}}}", blurb="Average IT/facility load over rated capacity.",
      symbols=[("CUF", "Capacity utilization", "1"), (r"P_{\mathrm{avg}}", "Average power", "W"),
               (r"P_{\mathrm{rated}}", "Rated power", "W")],
      assumptions=["Consistent rating period"],
      methodologies=["techno-economic-analysis"],
      related_topics=["data-center-thermal-loads-and-metrics", "data-center-investment-case", "energy-systems-overview"],
      cite="cite.wikipedia-capacity-factor"),
    E(id="eq.coding.floating_ulp", name="Unit in the last place idea", domain="Coding",
      latex=r"\mathrm{ulp}(x)=2^{e-p+1}", blurb="Spacing of floating values around x with exponent e and precision p.",
      symbols=[("e", "Exponent", "1"), ("p", "Precision bits", "1"), ("x", "Floating value", "1")],
      assumptions=["Binary floating format"],
      methodologies=["numerical-approximation", "computational-workflow"],
      related_topics=["testing-numerical-code", "numpy-arrays", "machine-precision"],
      cite="cite.wikipedia-ulp"),
    E(id="eq.math.green_identity_idea", name="Divergence theorem", domain="Mathematics",
      latex=r"\int_V(\nabla\cdot\mathbf{F})\,dV=\oint_S\mathbf{F}\cdot\mathbf{n}\,dS",
      blurb="Volume divergence equals flux through the closed surface.",
      symbols=[(r"\mathbf{F}", "Vector field", "1"), ("V", "Volume", "m^3"), ("S", "Boundary", "m^2")],
      assumptions=["Sufficient smoothness"],
      methodologies=["calculus-foundations", "continuum-fields", "conservation-laws"],
      related_topics=["vector-calculus", "pde-intro", "continuity-equation"],
      cite="cite.wikipedia-divergence-theorem"),
    E(id="eq.math.fft_complexity", name="FFT complexity class", domain="Mathematics",
      latex=r"T_{\mathrm{FFT}}(n)=O(n\log n)", blurb="Fast Fourier transform operation count class.",
      symbols=[("n", "Length", "1")],
      assumptions=["Power-of-two friendly lengths typical"],
      methodologies=["numerical-approximation", "linear-algebra-methods"],
      related_topics=["fourier-series", "numpy-arrays", "python-functions-modules"],
      cite="cite.wikipedia-fft"),
    E(id="eq.petro.antoine", name="Antoine vapor pressure", domain="Petrochemical",
      latex=r"\log_{10}P^{\mathrm{sat}}=A-\frac{B}{T+C}", blurb="Empirical saturation pressure correlation.",
      symbols=[(r"P^{\mathrm{sat}}", "Vapor pressure", "Pa"), ("T", "Temperature", "K"),
               ("A", "Antoine A", "1"), ("B", "Antoine B", "1"), ("C", "Antoine C", "1")],
      assumptions=["Correlation valid in fitted T range"],
      methodologies=["property-models"],
      related_topics=["distillation-intro", "petrochemical-overview", "steam-tables"],
      cite="cite.wikipedia-antoine"),
    E(id="eq.safety.event_tree_freq", name="Event-tree outcome frequency", domain="Safety",
      latex=r"f_{\mathrm{out}}=f_{\mathrm{init}}\prod_i p_i", blurb="Initiating frequency times path probabilities.",
      symbols=[(r"f_{\mathrm{out}}", "Outcome frequency", "1/s"), (r"f_{\mathrm{init}}", "Initiating frequency", "1/s"),
               ("p_i", "Branch probability", "1")],
      assumptions=["Independent successive branches"],
      methodologies=["risk-safety"],
      related_topics=["hazard-analysis-intro", "process-safety-petro", "fault-tree-intro"],
      cite="cite.wikipedia-event-tree"),
    E(id="eq.enviro.adc_load", name="Oxygen demand mass rate", domain="Environmental",
      latex=r"\dot{m}_{\mathrm{O_2}}=Q\,L", blurb="Mass rate of oxygen demand from flow and concentration load.",
      symbols=[(r"\dot{m}_{\mathrm{O_2}}", "O2 mass rate", "kg/s"), ("Q", "Flow", "m^3/s"),
               ("L", "Demand concentration", "kg/m^3")],
      assumptions=["Defined BOD/COD test basis for L"],
      methodologies=["conservation-laws", "transport-phenomena"],
      related_topics=["water-treatment-intro", "environmental-engineering-overview"],
      cite="cite.wikipedia-bod"),
    E(id="eq.auto.cornering_stiffness", name="Cornering force linear tire", domain="Automotive",
      latex=r"F_y=-C_{\alpha}\alpha", blurb="Lateral force proportional to slip angle in the linear tire regime.",
      symbols=[("F_y", "Lateral force", "N"), (r"C_{\alpha}", "Cornering stiffness", "N/rad"),
               (r"\alpha", "Slip angle", "rad")],
      assumptions=["Small slip angle", "Linear tire"],
      methodologies=["lumped-dynamics"],
      related_topics=["vehicle-dynamics-chassis", "automotive-engineering-overview"],
      cite="cite.wikipedia-cornering"),
    E(id="eq.biomed.ohm_hemodynamic", name="Hemodynamic resistance", domain="Biomedical",
      latex=r"R=\frac{\Delta P}{Q}", blurb="Vascular resistance as pressure drop over flow.",
      symbols=[("R", "Resistance", "Pa*s/m^3"), (r"\Delta P", "Pressure drop", "Pa"), ("Q", "Flow", "m^3/s")],
      assumptions=["Linear resistance idealization"],
      methodologies=["network-analogy", "lumped-dynamics"],
      related_topics=["physiological-fluid-mechanics", "biomedical-engineering-overview"],
      cite="cite.wikipedia-poiseuille"),
    E(id="eq.comp.condition_number", name="Matrix condition number", domain="Computational",
      latex=r"\kappa(A)=\|A\|\|A^{-1}\|$", blurb="Sensitivity of linear solves to perturbations.",
      symbols=[(r"\kappa", "Condition number", "1"), ("A", "Matrix", "1")],
      assumptions=["Invertible A", "Consistent matrix norm"],
      methodologies=["linear-algebra-methods", "numerical-approximation"],
      related_topics=["fea-intro", "linear-algebra", "testing-numerical-code"],
      cite="cite.wikipedia-condition"),
]

# Fix latex typo in condition number - trailing $ 
EQUATIONS[-1]["latex"] = r"\kappa(A)=\|A\|\|A^{-1}\|"

CITATIONS = [
    dict(id="cite.wikipedia-angular-momentum", title="Wikipedia — Angular momentum", url="https://en.wikipedia.org/wiki/Angular_momentum", kind="encyclopedia"),
    dict(id="cite.wikipedia-euler-equations", title="Wikipedia — Euler's equations (rigid body dynamics)", url="https://en.wikipedia.org/wiki/Euler%27s_equations_(rigid_body_dynamics)", kind="encyclopedia"),
    dict(id="cite.wikipedia-orifice", title="Wikipedia — Orifice plate", url="https://en.wikipedia.org/wiki/Orifice_plate", kind="encyclopedia"),
    dict(id="cite.wikipedia-stokes", title="Wikipedia — Stokes's law", url="https://en.wikipedia.org/wiki/Stokes%27_law", kind="encyclopedia"),
    dict(id="cite.wikipedia-view-factor", title="Wikipedia — View factor", url="https://en.wikipedia.org/wiki/View_factor", kind="encyclopedia"),
    dict(id="cite.wikipedia-equilibrium-constant", title="Wikipedia — Equilibrium constant", url="https://en.wikipedia.org/wiki/Equilibrium_constant", kind="encyclopedia"),
    dict(id="cite.wikipedia-rlc", title="Wikipedia — RLC circuit", url="https://en.wikipedia.org/wiki/RLC_circuit", kind="encyclopedia"),
    dict(id="cite.wikipedia-decibel", title="Wikipedia — Decibel", url="https://en.wikipedia.org/wiki/Decibel", kind="encyclopedia"),
    dict(id="cite.wikipedia-state-space", title="Wikipedia — State-space representation", url="https://en.wikipedia.org/wiki/State-space_representation", kind="encyclopedia"),
    dict(id="cite.wikipedia-lyapunov", title="Wikipedia — Lyapunov function", url="https://en.wikipedia.org/wiki/Lyapunov_function", kind="encyclopedia"),
    dict(id="cite.wikipedia-rate-of-climb", title="Wikipedia — Rate of climb", url="https://en.wikipedia.org/wiki/Rate_of_climb", kind="encyclopedia"),
    dict(id="cite.wikipedia-mohr", title="Wikipedia — Mohr's circle", url="https://en.wikipedia.org/wiki/Mohr%27s_circle", kind="encyclopedia"),
    dict(id="cite.wikipedia-fatigue", title="Wikipedia — Fatigue (material)", url="https://en.wikipedia.org/wiki/Fatigue_(material)", kind="encyclopedia"),
    dict(id="cite.wikipedia-taylor-tool", title="Wikipedia — Taylor's equation", url="https://en.wikipedia.org/wiki/Taylor_tool_life_equation", kind="encyclopedia"),
    dict(id="cite.wikipedia-encoder", title="Wikipedia — Rotary encoder", url="https://en.wikipedia.org/wiki/Rotary_encoder", kind="encyclopedia"),
    dict(id="cite.wikipedia-ulp", title="Wikipedia — Unit in the last place", url="https://en.wikipedia.org/wiki/Unit_in_the_last_place", kind="encyclopedia"),
    dict(id="cite.wikipedia-divergence-theorem", title="Wikipedia — Divergence theorem", url="https://en.wikipedia.org/wiki/Divergence_theorem", kind="encyclopedia"),
    dict(id="cite.wikipedia-fft", title="Wikipedia — Fast Fourier transform", url="https://en.wikipedia.org/wiki/Fast_Fourier_transform", kind="encyclopedia"),
    dict(id="cite.wikipedia-antoine", title="Wikipedia — Antoine equation", url="https://en.wikipedia.org/wiki/Antoine_equation", kind="encyclopedia"),
    dict(id="cite.wikipedia-event-tree", title="Wikipedia — Event tree analysis", url="https://en.wikipedia.org/wiki/Event_tree_analysis", kind="encyclopedia"),
    dict(id="cite.wikipedia-cornering", title="Wikipedia — Cornering force", url="https://en.wikipedia.org/wiki/Cornering_force", kind="encyclopedia"),
    dict(id="cite.wikipedia-condition", title="Wikipedia — Condition number", url="https://en.wikipedia.org/wiki/Condition_number", kind="encyclopedia"),
]

CONCEPTS = [
    dict(id="concept.controls.state_space_lyapunov", name="State-space stability tools", domain="Controls",
         blurb="Linear state-space models and Lyapunov candidates support MIMO stability arguments.",
         related_equations=["eq.controls.state_space", "eq.controls.lyapunov_idea"],
         related_topics=["control-systems-overview", "stability-margins"]),
    dict(id="concept.fluids.low_re_drag", name="Low-Re drag", domain="Mechanical",
         blurb="Stokes drag and orifice formulas bookend viscous vs inertial discharge models.",
         related_equations=["eq.fluids.stokes_drag", "eq.fluids.orifice_flow"],
         related_topics=["reynolds-number", "bernoulli"]),
]

TOPIC_LINKS = {
    "robot-dynamics": ["eq.mech.angular_momentum", "eq.mech.rigid_euler"],
    "aircraft-stability-control": ["eq.mech.rigid_euler"],
    "bernoulli": ["eq.fluids.orifice_flow"],
    "minor-losses": ["eq.fluids.orifice_flow"],
    "reynolds-number": ["eq.fluids.stokes_drag"],
    "dimensional-analysis": ["eq.fluids.stokes_drag"],
    "radiation-intro": ["eq.heat.view_factor_reciprocity"],
    "chemical-kinetics-intro": ["eq.chem.equilibrium_const"],
    "impedance": ["eq.elec.rlc_impedance"],
    "ac-phasors": ["eq.elec.rlc_impedance", "eq.elec.decibel_power"],
    "stability-margins": ["eq.elec.decibel_power", "eq.controls.lyapunov_idea"],
    "control-systems-overview": ["eq.controls.state_space", "eq.controls.lyapunov_idea"],
    "transfer-functions": ["eq.controls.state_space"],
    "flight-mechanics-intro": ["eq.aerospace.ceiling_roc", "eq.mech.angular_momentum"],
    "propulsion-intro": ["eq.aerospace.ceiling_roc"],
    "criticality-intro": ["eq.nuclear.four_factor"],
    "strength-of-materials": ["eq.civil.mohr_circle_tau"],
    "materials-selection-intro": ["eq.materials.fatigue_basquin"],
    "manufacturing-overview": ["eq.mfg.taylor_tool_life"],
    "robot-kinematics": ["eq.robotics.dh_transform"],
    "sensors-actuators": ["eq.mechatronics.encoder_resolution"],
    "embedded-control-loops": ["eq.mechatronics.encoder_resolution"],
    "second-law-thermo": ["eq.energy.exergy_heat"],
    "data-center-waste-heat-power-generation": ["eq.energy.exergy_heat"],
    "data-center-thermal-loads-and-metrics": ["eq.datacenter.cuf"],
    "data-center-investment-case": ["eq.datacenter.cuf"],
    "testing-numerical-code": ["eq.coding.floating_ulp", "eq.comp.condition_number"],
    "vector-calculus": ["eq.math.green_identity_idea"],
    "fourier-series": ["eq.math.fft_complexity"],
    "distillation-intro": ["eq.petro.antoine"],
    "hazard-analysis-intro": ["eq.safety.event_tree_freq"],
    "process-safety-petro": ["eq.safety.event_tree_freq"],
    "water-treatment-intro": ["eq.enviro.adc_load"],
    "vehicle-dynamics-chassis": ["eq.auto.cornering_stiffness"],
    "physiological-fluid-mechanics": ["eq.biomed.ohm_hemodynamic", "eq.fluids.stokes_drag"],
    "fea-intro": ["eq.comp.condition_number"],
    "linear-algebra": ["eq.comp.condition_number"],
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
    # drop unknown related topics that don't exist yet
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
        "lifecycle": {
            "status": "reviewed",
            "reviewed_at": "2026-12-03",
            "review_notes": "Bulk wave-8 seed",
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

    print(f"wave8 equations={n_eq} citations={n_ci} concepts={n_co} topics_updated={n_tp}")


if __name__ == "__main__":
    main()
