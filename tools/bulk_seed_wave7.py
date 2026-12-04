# -*- coding: utf-8 -*-
"""Seventh bulk knowledge wave — more depth across mech/chem/elec/aero/controls."""
from __future__ import annotations

from pathlib import Path

import yaml

from codex_knowledge import CONTENT, KNOWLEDGE, load_equations


def E(**kw):
    return kw


EQUATIONS = [
    E(id="eq.mech.work_energy", name="Work–kinetic energy", domain="Mechanical",
      latex=r"W=\Delta K=\tfrac{1}{2}m(v^{2}-v_0^{2})", blurb="Net work equals change in kinetic energy.",
      symbols=[("W", "Net work", "J"), ("m", "Mass", "kg"), ("v", "Final speed", "m/s"), ("v_0", "Initial speed", "m/s")],
      assumptions=["Particle / rigid translation", "Inertial frame"],
      methodologies=["conservation-laws", "lumped-dynamics"],
      related_topics=["continuum-and-properties", "vehicle-dynamics-chassis", "robot-dynamics"],
      cite="cite.wikipedia-work-energy"),
    E(id="eq.mech.power_force_velocity", name="Mechanical power", domain="Mechanical",
      latex=r"P=\mathbf{F}\cdot\mathbf{v}", blurb="Instantaneous power of a force.",
      symbols=[("P", "Power", "W"), (r"\mathbf{F}", "Force", "N"), (r"\mathbf{v}", "Velocity", "m/s")],
      assumptions=["Point of application velocity"],
      methodologies=["conservation-laws", "lumped-dynamics"],
      related_topics=["vehicle-dynamics-chassis", "sensors-actuators", "mechatronics-overview"],
      cite="cite.wikipedia-power"),
    E(id="eq.mech.centripetal_accel", name="Centripetal acceleration", domain="Mechanical",
      latex=r"a_n=\frac{v^{2}}{\rho}", blurb="Normal acceleration for path curvature radius ρ.",
      symbols=[("a_n", "Normal acceleration", "m/s^2"), ("v", "Speed", "m/s"), (r"\rho", "Radius of curvature", "m")],
      assumptions=["Planar path kinematics"],
      methodologies=["lumped-dynamics"],
      related_topics=["vehicle-dynamics-chassis", "flight-mechanics-intro", "robot-kinematics"],
      cite="cite.wikipedia-centripetal"),
    E(id="eq.fluids.continuity_incomp", name="Incompressible continuity (1D)", domain="Mechanical",
      latex=r"A_1 V_1=A_2 V_2", blurb="Volume flow conservation for incompressible 1D ducts.",
      symbols=[("A", "Area", "m^2"), ("V", "Speed", "m/s")],
      assumptions=["Steady incompressible flow", "Uniform section averages"],
      methodologies=["conservation-laws", "transport-phenomena"],
      related_topics=["continuity-equation", "bernoulli", "darcy-weisbach"],
      cite="cite.wikipedia-continuity"),
    E(id="eq.heat.ntu_effectiveness_counter", name="ε–NTU counterflow (Cmin/Cmax)", domain="Chemical",
      latex=r"\varepsilon=\frac{1-\exp[-NTU(1-C_r)]}{1-C_r\exp[-NTU(1-C_r)]}",
      blurb="Counterflow effectiveness for Cr<1.",
      symbols=[(r"\varepsilon", "Effectiveness", "1"), ("NTU", "Number of transfer units", "1"),
               ("C_r", "Capacity ratio", "1")],
      assumptions=["Counterflow", "Cr≠1 form shown"],
      methodologies=["transport-phenomena", "dimensionless-correlations"],
      related_topics=["effectiveness-ntu", "heat-exchangers-lmtd"],
      cite="cite.wikipedia-ntu"),
    E(id="eq.heat.fourier_number_transient", name="Lumped Bi≪1 cooling", domain="Chemical",
      latex=r"\frac{T-T_{\infty}}{T_i-T_{\infty}}=e^{-(hA/(\rho V c))t}", blurb="Lumped capacitance exponential cooling.",
      symbols=[("T", "Temperature", "K"), (r"T_{\infty}", "Fluid temperature", "K"), ("T_i", "Initial temperature", "K"),
               ("h", "HTC", "W/(m^2*K)"), ("A", "Area", "m^2"), (r"\rho", "Density", "kg/m^3"),
               ("V", "Volume", "m^3"), ("c", "Specific heat", "J/(kg*K)"), ("t", "Time", "s")],
      assumptions=["Spatially uniform solid temperature (Bi≪1)"],
      methodologies=["lumped-dynamics", "transport-phenomena"],
      related_topics=["thermal-resistance", "convection-intro", "fourier-conduction"],
      cite="cite.wikipedia-lumped-capacitance"),
    E(id="eq.elec.maxwell_faraday_diff", name="Faraday–Maxwell (differential)", domain="Electrical",
      latex=r"\nabla\times\mathbf{E}=-\frac{\partial\mathbf{B}}{\partial t}", blurb="Differential form of Faraday's law.",
      symbols=[(r"\mathbf{E}", "Electric field", "V/m"), (r"\mathbf{B}", "Magnetic field", "T")],
      assumptions=["SI Maxwell equations"],
      methodologies=["continuum-fields"],
      related_topics=["electromagnetics-intro", "transformers-intro"],
      cite="cite.wikipedia-maxwell"),
    E(id="eq.elec.capacitance_def", name="Capacitance definition", domain="Electrical",
      latex=r"C=\frac{Q}{V}", blurb="Charge stored per volt.",
      symbols=[("C", "Capacitance", "F"), ("Q", "Charge", "C"), ("V", "Voltage", "V")],
      assumptions=["Linear capacitor"],
      methodologies=["constitutive-relations", "circuit-analysis"],
      related_topics=["capacitors-inductors", "rc-rl-transients", "ohms-law"],
      cite="cite.wikipedia-capacitance"),
    E(id="eq.controls.ziegler_nichols_ku", name="Ziegler–Nichols Ku idea", domain="Controls",
      latex=r"K_u=\text{ultimate gain at }P_u", blurb="Ultimate gain at sustained oscillation period Pu for Z–N tuning.",
      symbols=[("K_u", "Ultimate gain", "1"), ("P_u", "Ultimate period", "s")],
      assumptions=["Plant can be driven to marginal stability safely"],
      methodologies=["feedback-control"],
      related_topics=["pid-control", "stability-margins", "control-systems-overview"],
      cite="cite.wikipedia-zn"),
    E(id="eq.controls.complementary_sensitivity", name="Complementary sensitivity", domain="Controls",
      latex=r"T=\frac{L}{1+L}", blurb="Complementary sensitivity; T+S=1 for unity feedback.",
      symbols=[("T", "Complementary sensitivity", "1"), ("L", "Loop gain", "1")],
      assumptions=["Unity-feedback SISO"],
      methodologies=["feedback-control"],
      related_topics=["stability-margins", "transfer-functions", "control-systems-overview"],
      cite="cite.wikipedia-sensitivity-control"),
    E(id="eq.aerospace.glide_ratio", name="Glide ratio", domain="Aerospace",
      latex=r"\frac{L}{D}=\frac{1}{\tan\gamma}", blurb="Steady glide L/D from flight-path angle γ.",
      symbols=[("L", "Lift", "N"), ("D", "Drag", "N"), (r"\gamma", "Glide angle", "rad")],
      assumptions=["Unpowered steady glide"],
      methodologies=["lumped-dynamics"],
      related_topics=["flight-mechanics-intro", "aerospace-overview"],
      cite="cite.wikipedia-glide-ratio"),
    E(id="eq.aerospace.mach_number_aero", name="Mach number", domain="Aerospace",
      latex=r"M=\frac{V}{a}", blurb="Speed relative to local speed of sound.",
      symbols=[("M", "Mach number", "1"), ("V", "Speed", "m/s"), ("a", "Speed of sound", "m/s")],
      assumptions=["Defined with local a"],
      methodologies=["dimensional-analysis", "thermodynamic-cycles"],
      related_topics=["compressible-flow-intro", "flight-mechanics-intro", "aerospace-overview"],
      cite="cite.wikipedia-mach"),
    E(id="eq.nuclear.diffusion_length", name="Neutron diffusion length", domain="Nuclear",
      latex=r"L=\sqrt{D/\Sigma_a}", blurb="Characteristic diffusion length from D and absorption.",
      symbols=[("L", "Diffusion length", "m"), ("D", "Diffusion coeff", "m"), (r"\Sigma_a", "Absorption XS", "1/m")],
      assumptions=["One-group diffusion theory"],
      methodologies=["nuclear-methods", "continuum-fields"],
      related_topics=["neutron-moderation", "criticality-intro"],
      cite="cite.wikipedia-neutron-diffusion"),
    E(id="eq.civil.hooke_axial", name="Axial deformation", domain="Civil",
      latex=r"\delta=\frac{PL}{AE}", blurb="Axial elongation of a prismatic bar.",
      symbols=[(r"\delta", "Elongation", "m"), ("P", "Axial load", "N"), ("L", "Length", "m"),
               ("A", "Area", "m^2"), ("E", "Modulus", "Pa")],
      assumptions=["Linear elastic", "Uniform axial stress"],
      methodologies=["structural-mechanics", "constitutive-relations"],
      related_topics=["strength-of-materials", "statics-structures"],
      cite="cite.wikipedia-hooke"),
    E(id="eq.reliability.availability_mttr", name="Availability (MTBF/MTTR)", domain="Reliability",
      latex=r"A=\frac{\mathrm{MTBF}}{\mathrm{MTBF}+\mathrm{MTTR}}", blurb="Steady availability from MTBF and MTTR.",
      symbols=[("A", "Availability", "1"), ("MTBF", "Mean time between failures", "h"),
               ("MTTR", "Mean time to repair", "h")],
      assumptions=["Alternating up/down exponential-style model"],
      methodologies=["reliability-methods"],
      related_topics=["reliability-overview", "fault-tree-intro", "functional-safety-intro"],
      cite="cite.wikipedia-availability"),
    E(id="eq.mfg.cycle_time", name="Process cycle time", domain="Manufacturing",
      latex=r"t_c=t_{\mathrm{setup}}+n\,t_{\mathrm{unit}}", blurb="Batch cycle time from setup plus unit times.",
      symbols=[("t_c", "Cycle time", "s"), (r"t_{\mathrm{setup}}", "Setup time", "s"),
               ("n", "Batch size", "1"), (r"t_{\mathrm{unit}}", "Unit time", "s")],
      assumptions=["Single-machine serial processing"],
      methodologies=["manufacturing-process"],
      related_topics=["manufacturing-overview", "process-capability", "additive-manufacturing-intro"],
      cite="cite.wikipedia-cycle-time"),
    E(id="eq.biomed.compliance", name="Vascular compliance", domain="Biomedical",
      latex=r"C=\frac{dV}{dP}", blurb="Volume change per pressure change.",
      symbols=[("C", "Compliance", "m^3/Pa"), ("V", "Volume", "m^3"), ("P", "Pressure", "Pa")],
      assumptions=["Local linearized definition"],
      methodologies=["lumped-dynamics", "constitutive-relations"],
      related_topics=["physiological-fluid-mechanics", "biomechanics", "biomedical-engineering-overview"],
      cite="cite.wikipedia-compliance"),
    E(id="eq.robotics.inverse_kin_idea", name="Inverse kinematics idea", domain="Robotics",
      latex=r"q=f^{-1}(x)", blurb="Joint configuration solving for a desired task pose.",
      symbols=[("q", "Joints", "1"), ("x", "Task pose", "1")],
      assumptions=["Solution existence; possibly multiple IK solutions"],
      methodologies=["systems-engineering", "linear-algebra-methods"],
      related_topics=["robot-kinematics", "motion-planning-intro", "robotics-overview"],
      cite="cite.wikipedia-inverse-kinematics"),
    E(id="eq.systems.npv", name="Net present value", domain="Systems",
      latex=r"\mathrm{NPV}=\sum_{t=0}^{N}\frac{C_t}{(1+r)^{t}}", blurb="Discounted sum of cash flows.",
      symbols=[("NPV", "Net present value", "1"), ("C_t", "Cash flow at t", "1"), ("r", "Discount rate", "1"),
               ("N", "Horizon", "1")],
      assumptions=["Constant discount rate"],
      methodologies=["techno-economic-analysis", "systems-engineering"],
      related_topics=["data-center-investment-case", "data-center-techno-economic-analysis", "systems-engineering-overview"],
      cite="cite.wikipedia-npv"),
    E(id="eq.energy.betz_limit", name="Betz wind limit", domain="Energy",
      latex=r"C_{P,\max}=\frac{16}{27}", blurb="Ideal maximum power coefficient for a wind actuator disk.",
      symbols=[(r"C_{P,\max}", "Max power coefficient", "1")],
      assumptions=["Inviscid actuator-disk idealization"],
      methodologies=["thermodynamic-cycles", "conservation-laws"],
      related_topics=["renewables-storage-intro", "energy-systems-overview"],
      cite="cite.wikipedia-betz"),
    E(id="eq.math.bayes", name="Bayes' theorem", domain="Mathematics",
      latex=r"P(A\mid B)=\frac{P(B\mid A)P(A)}{P(B)}", blurb="Update beliefs given evidence.",
      symbols=[("A", "Hypothesis", "1"), ("B", "Evidence", "1")],
      assumptions=["P(B)>0"],
      methodologies=["numerical-approximation", "reliability-methods"],
      related_topics=["probability-statistics", "fault-tree-intro", "vehicle-validation-testing"],
      cite="cite.wikipedia-bayes"),
    E(id="eq.math.binomial_pmf", name="Binomial PMF", domain="Mathematics",
      latex=r"P(K=k)=\binom{n}{k}p^{k}(1-p)^{n-k}", blurb="Probability of k successes in n Bernoulli trials.",
      symbols=[("n", "Trials", "1"), ("k", "Successes", "1"), ("p", "Success probability", "1")],
      assumptions=["Independent identical trials"],
      methodologies=["numerical-approximation", "reliability-methods"],
      related_topics=["probability-statistics", "process-capability", "automotive-manufacturing-quality"],
      cite="cite.wikipedia-binomial"),
    E(id="eq.comp.explicit_euler", name="Explicit Euler step", domain="Computational",
      latex=r"y_{n+1}=y_n+h f(t_n,y_n)", blurb="Forward Euler ODE integrator.",
      symbols=[("h", "Step size", "s"), ("y", "State", "1"), ("f", "Derivative function", "1")],
      assumptions=["Lipschitz f; stability limits on h"],
      methodologies=["numerical-approximation", "computational-workflow"],
      related_topics=["numerical-methods", "ordinary-differential-equations", "cfd-intro"],
      cite="cite.wikipedia-euler-method"),
    E(id="eq.safety.sil_risk_graph_idea", name="Risk graph reduction idea", domain="Safety",
      latex=r"\mathrm{SIL}=g(C,F,P,W)", blurb="SIL selection from consequence/frequency/possibility/demand parameters.",
      symbols=[("C", "Consequence class", "1"), ("F", "Frequency class", "1"),
               ("P", "Possibility class", "1"), ("W", "Demand rate class", "1")],
      assumptions=["Standard risk-graph calibration as adopted by the project"],
      methodologies=["risk-safety"],
      related_topics=["functional-safety-intro", "hazard-analysis-intro", "engineering-safety-overview"],
      cite="cite.wikipedia-sil"),
    E(id="eq.materials.hardness_brinell", name="Brinell hardness number", domain="Materials",
      latex=r"\mathrm{HB}=\frac{2F}{\pi D(D-\sqrt{D^{2}-d^{2}})}", blurb="Brinell hardness from load and indentation diameters.",
      symbols=[("HB", "Brinell hardness", "1"), ("F", "Load", "N"), ("D", "Indenter diameter", "m"),
               ("d", "Indentation diameter", "m")],
      assumptions=["Standard Brinell test geometry"],
      methodologies=["constitutive-relations", "manufacturing-process"],
      related_topics=["materials-overview", "materials-selection-intro", "stress-strain-curves"],
      cite="cite.wikipedia-brinell"),
    E(id="eq.enviro.thod_removal", name="First-order removal", domain="Environmental",
      latex=r"C=C_0 e^{-kt}", blurb="Exponential concentration decay for first-order removal.",
      symbols=[("C", "Concentration", "kg/m^3"), ("C_0", "Initial concentration", "kg/m^3"),
               ("k", "Rate constant", "1/s"), ("t", "Time", "s")],
      assumptions=["First-order kinetics", "Batch / batch-like"],
      methodologies=["transport-phenomena", "conservation-laws"],
      related_topics=["water-treatment-intro", "environmental-engineering-overview", "chemical-kinetics-intro"],
      cite="cite.wikipedia-first-order"),
    E(id="eq.auto.brake_distance", name="Braking distance (const decel)", domain="Automotive",
      latex=r"s=\frac{v^{2}}{2a}", blurb="Stopping distance from speed with constant deceleration.",
      symbols=[("s", "Distance", "m"), ("v", "Initial speed", "m/s"), ("a", "Deceleration", "m/s^2")],
      assumptions=["Constant deceleration", "No reaction-time distance"],
      methodologies=["lumped-dynamics"],
      related_topics=["vehicle-dynamics-chassis", "vehicle-operation-maintenance", "automotive-engineering-overview"],
      cite="cite.wikipedia-braking"),
    E(id="eq.datacenter.whue", name="Waste-heat utilization effectiveness idea", domain="Data Centers",
      latex=r"\mathrm{WHUE}=\frac{Q_{\mathrm{reused}}}{Q_{\mathrm{reject}}}", blurb="Reused reject heat over total reject heat.",
      symbols=[("WHUE", "Waste-heat utilization", "1"), (r"Q_{\mathrm{reused}}", "Reused heat", "J"),
               (r"Q_{\mathrm{reject}}", "Reject heat", "J")],
      assumptions=["Consistent thermal boundary"],
      methodologies=["techno-economic-analysis", "thermodynamic-cycles"],
      related_topics=["data-center-waste-heat-characterization", "data-center-district-heating",
                     "data-center-agricultural-heat-use"],
      cite="cite.wikipedia-exergy"),
]

CITATIONS = [
    dict(id="cite.wikipedia-work-energy", title="Wikipedia — Work–energy principle", url="https://en.wikipedia.org/wiki/Work_(physics)#Work%E2%80%93energy_principle", kind="encyclopedia"),
    dict(id="cite.wikipedia-power", title="Wikipedia — Power (physics)", url="https://en.wikipedia.org/wiki/Power_(physics)", kind="encyclopedia"),
    dict(id="cite.wikipedia-centripetal", title="Wikipedia — Centripetal force", url="https://en.wikipedia.org/wiki/Centripetal_force", kind="encyclopedia"),
    dict(id="cite.wikipedia-continuity", title="Wikipedia — Continuity equation", url="https://en.wikipedia.org/wiki/Continuity_equation", kind="encyclopedia"),
    dict(id="cite.wikipedia-ntu", title="Wikipedia — NTU method", url="https://en.wikipedia.org/wiki/NTU_method", kind="encyclopedia"),
    dict(id="cite.wikipedia-lumped-capacitance", title="Wikipedia — Lumped-capacitance model", url="https://en.wikipedia.org/wiki/Lumped-capacitance_model", kind="encyclopedia"),
    dict(id="cite.wikipedia-maxwell", title="Wikipedia — Maxwell's equations", url="https://en.wikipedia.org/wiki/Maxwell%27s_equations", kind="encyclopedia"),
    dict(id="cite.wikipedia-capacitance", title="Wikipedia — Capacitance", url="https://en.wikipedia.org/wiki/Capacitance", kind="encyclopedia"),
    dict(id="cite.wikipedia-zn", title="Wikipedia — Ziegler–Nichols method", url="https://en.wikipedia.org/wiki/Ziegler%E2%80%93Nichols_method", kind="encyclopedia"),
    dict(id="cite.wikipedia-glide-ratio", title="Wikipedia — Lift-to-drag ratio", url="https://en.wikipedia.org/wiki/Lift-to-drag_ratio", kind="encyclopedia"),
    dict(id="cite.wikipedia-mach", title="Wikipedia — Mach number", url="https://en.wikipedia.org/wiki/Mach_number", kind="encyclopedia"),
    dict(id="cite.wikipedia-neutron-diffusion", title="Wikipedia — Neutron diffusion", url="https://en.wikipedia.org/wiki/Neutron_transport#Diffusion_theory", kind="encyclopedia"),
    dict(id="cite.wikipedia-hooke", title="Wikipedia — Hooke's law", url="https://en.wikipedia.org/wiki/Hooke%27s_law", kind="encyclopedia"),
    dict(id="cite.wikipedia-availability", title="Wikipedia — Availability", url="https://en.wikipedia.org/wiki/Availability", kind="encyclopedia"),
    dict(id="cite.wikipedia-cycle-time", title="Wikipedia — Cycle time", url="https://en.wikipedia.org/wiki/Cycle_time", kind="encyclopedia"),
    dict(id="cite.wikipedia-compliance", title="Wikipedia — Compliance (physiology)", url="https://en.wikipedia.org/wiki/Compliance_(physiology)", kind="encyclopedia"),
    dict(id="cite.wikipedia-inverse-kinematics", title="Wikipedia — Inverse kinematics", url="https://en.wikipedia.org/wiki/Inverse_kinematics", kind="encyclopedia"),
    dict(id="cite.wikipedia-npv", title="Wikipedia — Net present value", url="https://en.wikipedia.org/wiki/Net_present_value", kind="encyclopedia"),
    dict(id="cite.wikipedia-betz", title="Wikipedia — Betz's law", url="https://en.wikipedia.org/wiki/Betz%27s_law", kind="encyclopedia"),
    dict(id="cite.wikipedia-bayes", title="Wikipedia — Bayes' theorem", url="https://en.wikipedia.org/wiki/Bayes%27_theorem", kind="encyclopedia"),
    dict(id="cite.wikipedia-binomial", title="Wikipedia — Binomial distribution", url="https://en.wikipedia.org/wiki/Binomial_distribution", kind="encyclopedia"),
    dict(id="cite.wikipedia-euler-method", title="Wikipedia — Euler method", url="https://en.wikipedia.org/wiki/Euler_method", kind="encyclopedia"),
    dict(id="cite.wikipedia-brinell", title="Wikipedia — Brinell scale", url="https://en.wikipedia.org/wiki/Brinell_scale", kind="encyclopedia"),
    dict(id="cite.wikipedia-first-order", title="Wikipedia — First-order reaction", url="https://en.wikipedia.org/wiki/Order_of_reaction#First-order_reactions", kind="encyclopedia"),
    dict(id="cite.wikipedia-braking", title="Wikipedia — Braking distance", url="https://en.wikipedia.org/wiki/Braking_distance", kind="encyclopedia"),
]

CONCEPTS = [
    dict(id="concept.controls.sensitivity_pair", name="S and T sensitivity pair", domain="Controls",
         blurb="Sensitivity S and complementary sensitivity T partition disturbance vs noise tradeoffs.",
         related_equations=["eq.controls.sensitivity_fn", "eq.controls.complementary_sensitivity"],
         related_topics=["stability-margins", "transfer-functions"]),
    dict(id="concept.energy.betz", name="Betz limit", domain="Energy",
         blurb="Actuator-disk theory caps ideal wind turbine Cp at 16/27.",
         related_equations=["eq.energy.betz_limit"],
         related_topics=["renewables-storage-intro"]),
    dict(id="concept.stats.bayes_binomial", name="Bayes and binomial models", domain="Mathematics",
         blurb="Binomial likelihoods and Bayes updates support validation and reliability reasoning.",
         related_equations=["eq.math.bayes", "eq.math.binomial_pmf"],
         related_topics=["probability-statistics"]),
]

TOPIC_LINKS = {
    "continuum-and-properties": ["eq.mech.work_energy", "eq.mech.power_force_velocity"],
    "vehicle-dynamics-chassis": ["eq.mech.centripetal_accel", "eq.mech.power_force_velocity", "eq.auto.brake_distance"],
    "continuity-equation": ["eq.fluids.continuity_incomp"],
    "effectiveness-ntu": ["eq.heat.ntu_effectiveness_counter"],
    "thermal-resistance": ["eq.heat.fourier_number_transient"],
    "convection-intro": ["eq.heat.fourier_number_transient"],
    "electromagnetics-intro": ["eq.elec.maxwell_faraday_diff"],
    "capacitors-inductors": ["eq.elec.capacitance_def"],
    "pid-control": ["eq.controls.ziegler_nichols_ku"],
    "stability-margins": ["eq.controls.complementary_sensitivity"],
    "transfer-functions": ["eq.controls.complementary_sensitivity"],
    "flight-mechanics-intro": ["eq.aerospace.glide_ratio", "eq.aerospace.mach_number_aero"],
    "compressible-flow-intro": ["eq.aerospace.mach_number_aero"],
    "neutron-moderation": ["eq.nuclear.diffusion_length"],
    "criticality-intro": ["eq.nuclear.diffusion_length"],
    "strength-of-materials": ["eq.civil.hooke_axial"],
    "reliability-overview": ["eq.reliability.availability_mttr"],
    "fault-tree-intro": ["eq.reliability.availability_mttr"],
    "manufacturing-overview": ["eq.mfg.cycle_time"],
    "process-capability": ["eq.mfg.cycle_time"],
    "physiological-fluid-mechanics": ["eq.biomed.compliance"],
    "robot-kinematics": ["eq.robotics.inverse_kin_idea"],
    "motion-planning-intro": ["eq.robotics.inverse_kin_idea"],
    "data-center-investment-case": ["eq.systems.npv"],
    "data-center-techno-economic-analysis": ["eq.systems.npv"],
    "renewables-storage-intro": ["eq.energy.betz_limit"],
    "energy-systems-overview": ["eq.energy.betz_limit"],
    "probability-statistics": ["eq.math.bayes", "eq.math.binomial_pmf"],
    "numerical-methods": ["eq.comp.explicit_euler"],
    "ordinary-differential-equations": ["eq.comp.explicit_euler"],
    "functional-safety-intro": ["eq.safety.sil_risk_graph_idea"],
    "materials-overview": ["eq.materials.hardness_brinell"],
    "water-treatment-intro": ["eq.enviro.thod_removal"],
    "automotive-engineering-overview": ["eq.auto.brake_distance"],
    "vehicle-operation-maintenance": ["eq.auto.brake_distance"],
    "data-center-waste-heat-characterization": ["eq.datacenter.whue"],
    "data-center-district-heating": ["eq.datacenter.whue"],
    "kirchhoff-laws": ["eq.elec.series_resistors", "eq.elec.parallel_resistors", "eq.elec.ohms_law"],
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
            "review_notes": "Bulk wave-7 seed",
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

    print(f"wave7 equations={n_eq} citations={n_ci} concepts={n_co} topics_updated={n_tp}")


if __name__ == "__main__":
    main()
