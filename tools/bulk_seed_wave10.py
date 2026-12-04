# -*- coding: utf-8 -*-
"""Tenth bulk knowledge wave — continue expanding SSOT."""
from __future__ import annotations

from pathlib import Path

import yaml

from codex_knowledge import CONTENT, KNOWLEDGE, load_equations


def E(**kw):
    return kw


EQUATIONS = [
    E(id="eq.mech.parallel_axis", name="Parallel-axis theorem", domain="Mechanical",
      latex=r"I=I_{\mathrm{cm}}+md^{2}", blurb="Moment of inertia about a parallel axis offset by d.",
      symbols=[("I", "Inertia about axis", "kg*m^2"), (r"I_{\mathrm{cm}}", "CM inertia", "kg*m^2"),
               ("m", "Mass", "kg"), ("d", "Offset", "m")],
      assumptions=["Parallel axes", "Rigid body"],
      methodologies=["lumped-dynamics", "structural-mechanics"],
      related_topics=["statics-structures", "robot-dynamics", "vibrations-intro"],
      cite="cite.wikipedia-parallel-axis"),
    E(id="eq.fluids.hydraulic_diameter", name="Hydraulic diameter", domain="Mechanical",
      latex=r"D_h=\frac{4A}{P}", blurb="Four times area over wetted perimeter.",
      symbols=[("D_h", "Hydraulic diameter", "m"), ("A", "Flow area", "m^2"), ("P", "Wetted perimeter", "m")],
      assumptions=["Defined for the flow cross-section"],
      methodologies=["dimensional-analysis", "transport-phenomena"],
      related_topics=["darcy-weisbach", "reynolds-number", "open-channel-flow"],
      cite="cite.wikipedia-hydraulic-diameter"),
    E(id="eq.heat.fin_efficiency_idea", name="Fin efficiency definition", domain="Chemical",
      latex=r"\eta_f=\frac{q_f}{q_{\mathrm{ideal}}}", blurb="Actual fin heat transfer over ideal isothermal-fin heat transfer.",
      symbols=[(r"\eta_f", "Fin efficiency", "1"), ("q_f", "Fin heat rate", "W"),
               (r"q_{\mathrm{ideal}}", "Ideal heat rate", "W")],
      assumptions=["Defined ideal reference"],
      methodologies=["transport-phenomena", "network-analogy"],
      related_topics=["thermal-resistance", "convection-intro", "fourier-conduction"],
      cite="cite.wikipedia-fin"),
    E(id="eq.chem.ergun", name="Ergun packed-bed pressure drop", domain="Chemical",
      latex=r"\frac{\Delta p}{L}=150\frac{\mu(1-\varepsilon)^{2}}{\varepsilon^{3}d_p^{2}}V+1.75\frac{\rho(1-\varepsilon)}{\varepsilon^{3}d_p}V^{2}",
      blurb="Viscous+inertial pressure drop through a packed bed.",
      symbols=[(r"\Delta p", "Pressure drop", "Pa"), ("L", "Bed length", "m"), (r"\mu", "Viscosity", "Pa*s"),
               (r"\varepsilon", "Void fraction", "1"), ("d_p", "Particle diameter", "m"),
               ("V", "Superficial velocity", "m/s"), (r"\rho", "Density", "kg/m^3")],
      assumptions=["Packed spherical-particle correlation regime"],
      methodologies=["transport-phenomena", "dimensionless-correlations"],
      related_topics=["reactors-intro", "darcy-weisbach", "petrochemical-overview"],
      cite="cite.wikipedia-ergun"),
    E(id="eq.elec.mutual_inductance", name="Mutual inductance EMF", domain="Electrical",
      latex=r"\mathcal{E}_2=-M\frac{di_1}{dt}", blurb="Induced EMF in circuit 2 from changing current in circuit 1.",
      symbols=[(r"\mathcal{E}_2", "Induced EMF", "V"), ("M", "Mutual inductance", "H"), ("i_1", "Current", "A")],
      assumptions=["Linear magnetically coupled circuits"],
      methodologies=["circuit-analysis", "continuum-fields"],
      related_topics=["transformers-intro", "electromagnetics-intro", "capacitors-inductors"],
      cite="cite.wikipedia-mutual"),
    E(id="eq.controls.gain_margin_db", name="Gain margin (dB)", domain="Controls",
      latex=r"\mathrm{GM}_{\mathrm{dB}}=20\log_{10}\frac{1}{|L(j\omega_{\mathrm{pc}})|}",
      blurb="Gain margin from loop gain at phase crossover.",
      symbols=[(r"\mathrm{GM}_{\mathrm{dB}}", "Gain margin", "1"), ("L", "Loop gain", "1"),
               (r"\omega_{\mathrm{pc}}", "Phase-crossover frequency", "rad/s")],
      assumptions=["SISO frequency-response definition"],
      methodologies=["feedback-control"],
      related_topics=["stability-margins", "transfer-functions"],
      cite="cite.wikipedia-phase-margin"),
    E(id="eq.aerospace.dynamic_stability_idea", name="Short-period natural frequency idea", domain="Aerospace",
      latex=r"\omega_{sp}\propto V\sqrt{\frac{\rho S \bar{c} C_{m\alpha}}{2 I_y}}",
      blurb="Short-period frequency scales with speed and pitching stiffness.",
      symbols=[(r"\omega_{sp}", "Short-period frequency", "rad/s"), ("V", "Speed", "m/s"),
               (r"\rho", "Density", "kg/m^3"), ("S", "Area", "m^2"), (r"\bar{c}", "MAC", "m"),
               (r"C_{m\alpha}", "Pitching stiffness", "1/rad"), ("I_y", "Pitch inertia", "kg*m^2")],
      assumptions=["Linearized longitudinal dynamics scaling"],
      methodologies=["feedback-control", "lumped-dynamics"],
      related_topics=["aircraft-stability-control", "flight-mechanics-intro"],
      cite="cite.wikipedia-static-margin"),
    E(id="eq.nuclear.migration_area", name="Migration area", domain="Nuclear",
      latex=r"M^{2}=L^{2}+\tau", blurb="Diffusion area plus Fermi age (migration area).",
      symbols=[("M", "Migration length", "m"), ("L", "Diffusion length", "m"), (r"\tau", "Fermi age", "m^2")],
      assumptions=["Age-diffusion theory grouping"],
      methodologies=["nuclear-methods"],
      related_topics=["neutron-moderation", "criticality-intro"],
      cite="cite.wikipedia-neutron-diffusion"),
    E(id="eq.civil.section_modulus", name="Elastic section modulus", domain="Civil",
      latex=r"S=\frac{I}{c}", blurb="Second moment divided by extreme-fiber distance.",
      symbols=[("S", "Section modulus", "m^3"), ("I", "Second moment", "m^4"), ("c", "Extreme fiber distance", "m")],
      assumptions=["Elastic bending theory"],
      methodologies=["structural-mechanics"],
      related_topics=["strength-of-materials", "statics-structures"],
      cite="cite.wikipedia-section-modulus"),
    E(id="eq.materials.thermal_expansion", name="Linear thermal expansion", domain="Materials",
      latex=r"\frac{\Delta L}{L}=\alpha\Delta T", blurb="Fractional length change with temperature.",
      symbols=[(r"\Delta L", "Length change", "m"), ("L", "Original length", "m"),
               (r"\alpha", "Expansion coeff", "1/K"), (r"\Delta T", "Temperature change", "K")],
      assumptions=["Linear isotropic expansion"],
      methodologies=["constitutive-relations", "structural-mechanics"],
      related_topics=["materials-overview", "materials-selection-intro", "strength-of-materials"],
      cite="cite.wikipedia-thermal-expansion"),
    E(id="eq.reliability.bathtub_regions", name="Piecewise hazard idea", domain="Reliability",
      latex=r"h(t)=\begin{cases}h_1&t<t_a\\h_2&t_a\le t<t_b\\h_3&t\ge t_b\end{cases}",
      blurb="Bathtub curve as early-life, useful-life, and wear-out hazards.",
      symbols=[("h", "Hazard rate", "1/s"), ("t", "Age", "s")],
      assumptions=["Piecewise-constant schematic"],
      methodologies=["reliability-methods"],
      related_topics=["failure-distributions", "reliability-overview"],
      cite="cite.wikipedia-bathtub"),
    E(id="eq.mfg.surface_roughness_ra", name="Arithmetic roughness Ra", domain="Manufacturing",
      latex=r"R_a=\frac{1}{L}\int_0^{L}|z(x)|\,dx", blurb="Mean absolute deviation of the profile over sample length L.",
      symbols=[("R_a", "Arithmetic roughness", "m"), ("L", "Sample length", "m"), ("z", "Profile height", "m")],
      assumptions=["Filtered profile as defined by the standard"],
      methodologies=["manufacturing-process"],
      related_topics=["manufacturing-overview", "process-capability", "additive-manufacturing-intro"],
      cite="cite.wikipedia-surface-roughness"),
    E(id="eq.controls.pid_isa", name="ISA PID form", domain="Controls",
      latex=r"u=K_c\Big(e+\frac{1}{\tau_I}\int e\,dt+\tau_D\dot{e}\Big)", blurb="Dependent/ISA PID parameterization.",
      symbols=[("u", "Actuation", "1"), ("K_c", "Controller gain", "1"), (r"\tau_I", "Integral time", "s"),
               (r"\tau_D", "Derivative time", "s"), ("e", "Error", "1")],
      assumptions=["Ideal continuous form"],
      methodologies=["feedback-control"],
      related_topics=["pid-control", "embedded-control-loops"],
      cite="cite.wikipedia-pid"),
    E(id="eq.energy.round_trip_storage", name="Storage round-trip (energies)", domain="Energy",
      latex=r"\eta_{RT}=\frac{E_{\mathrm{discharge}}}{E_{\mathrm{charge}}}", blurb="Discharged energy over charged energy.",
      symbols=[(r"\eta_{RT}", "Round-trip efficiency", "1"), (r"E_{\mathrm{discharge}}", "Energy out", "J"),
               (r"E_{\mathrm{charge}}", "Energy in", "J")],
      assumptions=["Same metering boundary for charge/discharge"],
      methodologies=["techno-economic-analysis", "thermodynamic-cycles"],
      related_topics=["renewables-storage-intro", "energy-systems-overview"],
      cite="cite.wikipedia-battery"),
    E(id="eq.math.taylor_second", name="Second-order Taylor", domain="Mathematics",
      latex=r"f(x)\approx f(a)+f'(a)(x-a)+\tfrac{1}{2}f''(a)(x-a)^{2}", blurb="Quadratic local approximation.",
      symbols=[("a", "Expansion point", "1")],
      assumptions=["Twice differentiable near a"],
      methodologies=["calculus-foundations", "numerical-approximation"],
      related_topics=["derivatives", "numerical-methods", "taylor-series"],
      cite="cite.wikipedia-taylor"),
    E(id="eq.comp.central_difference", name="Central difference", domain="Computational",
      latex=r"f'(x)\approx\frac{f(x+h)-f(x-h)}{2h}", blurb="Second-order central first-derivative estimate.",
      symbols=[("h", "Step", "1"), ("f", "Function", "1"), ("x", "Point", "1")],
      assumptions=["Smooth f", "Truncation O(h²)"],
      methodologies=["numerical-approximation"],
      related_topics=["numerical-methods", "cfd-intro", "derivatives"],
      cite="cite.wikipedia-finite-difference"),
    E(id="eq.safety.event_probability_indep", name="Independent AND probability", domain="Safety",
      latex=r"P(A\cap B)=P(A)P(B)", blurb="Joint probability for independent events.",
      symbols=[("P", "Probability", "1")],
      assumptions=["Statistical independence"],
      methodologies=["risk-safety", "reliability-methods"],
      related_topics=["fault-tree-intro", "hazard-analysis-intro", "probability-statistics"],
      cite="cite.wikipedia-fault-tree"),
    E(id="eq.auto.ackermann", name="Ackermann steering idea", domain="Automotive",
      latex=r"\cot\delta_o-\cot\delta_i=\frac{w}{l}", blurb="Outer/inner steer angles related by track and wheelbase.",
      symbols=[(r"\delta_o", "Outer steer angle", "rad"), (r"\delta_i", "Inner steer angle", "rad"),
               ("w", "Track", "m"), ("l", "Wheelbase", "m")],
      assumptions=["Low-speed kinematic steering"],
      methodologies=["lumped-dynamics", "systems-engineering"],
      related_topics=["vehicle-dynamics-chassis", "automotive-engineering-overview"],
      cite="cite.wikipedia-ackermann"),
    E(id="eq.datacenter.delta_t_aisle", name="Aisle air ΔT", domain="Data Centers",
      latex=r"\Delta T=\frac{P_{\mathrm{IT}}}{\dot{m}c_p}", blurb="Air temperature rise from IT heat and coolant mass flow.",
      symbols=[(r"\Delta T", "Temperature rise", "K"), (r"P_{\mathrm{IT}}", "IT heat/power", "W"),
               (r"\dot{m}", "Air mass flow", "kg/s"), ("c_p", "Specific heat", "J/(kg*K)")],
      assumptions=["Steady sensible cooling"],
      methodologies=["conservation-laws", "transport-phenomena"],
      related_topics=["data-center-cooling-design", "data-center-thermal-loads-and-metrics",
                     "data-center-waste-heat-characterization"],
      cite="cite.wikipedia-sensible-heat"),
    E(id="eq.robotics.workspace_volume_proxy", name="Workspace volume proxy", domain="Robotics",
      latex=r"V_{\mathrm{ws}}\propto L^{3}", blurb="Reach envelope volume scales roughly with characteristic link length cubed.",
      symbols=[(r"V_{\mathrm{ws}}", "Workspace volume", "m^3"), ("L", "Characteristic length", "m")],
      assumptions=["Geometrically similar manipulators"],
      methodologies=["dimensional-analysis", "systems-engineering"],
      related_topics=["robotics-overview", "robot-kinematics", "motion-planning-intro"],
      cite="cite.wikipedia-forward-kinematics"),
    E(id="eq.biomed.poiseuille_resistance", name="Poiseuille resistance", domain="Biomedical",
      latex=r"R=\frac{8\mu L}{\pi r^{4}}", blurb="Hydraulic resistance of a rigid circular tube.",
      symbols=[("R", "Resistance", "Pa*s/m^3"), (r"\mu", "Viscosity", "Pa*s"), ("L", "Length", "m"),
               ("r", "Radius", "m")],
      assumptions=["Laminar Newtonian Poiseuille flow"],
      methodologies=["transport-phenomena", "network-analogy"],
      related_topics=["physiological-fluid-mechanics", "biomechanics"],
      cite="cite.wikipedia-poiseuille"),
    E(id="eq.math.chain_rule_multi", name="Multivariable chain rule", domain="Mathematics",
      latex=r"\frac{dz}{dt}=\frac{\partial z}{\partial x}\frac{dx}{dt}+\frac{\partial z}{\partial y}\frac{dy}{dt}",
      blurb="Total derivative via intermediate variables.",
      symbols=[("z", "Dependent", "1"), ("x", "Intermediate", "1"), ("y", "Intermediate", "1"), ("t", "Parameter", "1")],
      assumptions=["Differentiable composition"],
      methodologies=["calculus-foundations"],
      related_topics=["multivariable-calculus", "derivatives", "pde-intro"],
      cite="cite.wikipedia-partial"),
    E(id="eq.elec.rms_sine", name="RMS of sinusoid", domain="Electrical",
      latex=r"V_{\mathrm{rms}}=\frac{V_p}{\sqrt{2}}", blurb="RMS of a pure sine with peak Vp.",
      symbols=[(r"V_{\mathrm{rms}}", "RMS voltage", "V"), ("V_p", "Peak voltage", "V")],
      assumptions=["Pure sinusoid, no DC offset"],
      methodologies=["circuit-analysis"],
      related_topics=["ac-phasors", "electrical-power", "ohms-law"],
      cite="cite.wikipedia-rms"),
    E(id="eq.petro.tray_efficiency", name="Murphree tray efficiency", domain="Petrochemical",
      latex=r"E_{mv}=\frac{y_n-y_{n+1}}{y_n^{*}-y_{n+1}}", blurb="Actual vapor composition change over equilibrium change.",
      symbols=[("E_{mv}", "Murphree efficiency", "1"), ("y_n", "Vapor leaving tray", "1"),
               ("y_{n+1}", "Vapor entering", "1"), (r"y_n^{*}", "Equilibrium vapor", "1")],
      assumptions=["Defined tray model"],
      methodologies=["transport-phenomena"],
      related_topics=["distillation-intro", "petrochemical-overview"],
      cite="cite.wikipedia-distillation"),
    E(id="eq.coding.big_o_hash", name="Average hash lookup", domain="Coding",
      latex=r"T_{\mathrm{lookup}}=O(1+\alpha)", blurb="Average lookup cost grows with load factor α.",
      symbols=[(r"\alpha", "Load factor", "1")],
      assumptions=["Simple uniform hashing"],
      methodologies=["computational-workflow"],
      related_topics=["python-basics", "python-functions-modules", "json-tool-schemas"],
      cite="cite.wikipedia-hash-table"),
    E(id="eq.enviro.streeter_phelps_idea", name="DO sag deficit idea", domain="Environmental",
      latex=r"\frac{dD}{dt}=k_d L-k_a D", blurb="Oxygen deficit from deoxygenation minus reaeration.",
      symbols=[("D", "DO deficit", "kg/m^3"), ("L", "BOD", "kg/m^3"), ("k_d", "Deoxygenation", "1/s"),
               ("k_a", "Reaeration", "1/s")],
      assumptions=["Streeter–Phelps style 1D river model"],
      methodologies=["transport-phenomena", "conservation-laws"],
      related_topics=["water-treatment-intro", "environmental-engineering-overview"],
      cite="cite.wikipedia-streeter"),
    E(id="eq.systems.interface_n2", name="Interface count scaling", domain="Systems",
      latex=r"N_{\mathrm{IF}}\propto n(n-1)/2", blurb="Pairwise interface count grows quadratically with components.",
      symbols=[(r"N_{\mathrm{IF}}", "Interfaces", "1"), ("n", "Components", "1")],
      assumptions=["Fully connected pairwise idealization"],
      methodologies=["systems-engineering"],
      related_topics=["requirements-interfaces", "systems-engineering-overview"],
      cite="cite.wikipedia-systems-engineering"),
]

CITATIONS = [
    dict(id="cite.wikipedia-parallel-axis", title="Wikipedia — Parallel axis theorem", url="https://en.wikipedia.org/wiki/Parallel_axis_theorem", kind="encyclopedia"),
    dict(id="cite.wikipedia-hydraulic-diameter", title="Wikipedia — Hydraulic diameter", url="https://en.wikipedia.org/wiki/Hydraulic_diameter", kind="encyclopedia"),
    dict(id="cite.wikipedia-fin", title="Wikipedia — Fin (extended surface)", url="https://en.wikipedia.org/wiki/Fin_(extended_surface)", kind="encyclopedia"),
    dict(id="cite.wikipedia-ergun", title="Wikipedia — Ergun equation", url="https://en.wikipedia.org/wiki/Ergun_equation", kind="encyclopedia"),
    dict(id="cite.wikipedia-mutual", title="Wikipedia — Inductance", url="https://en.wikipedia.org/wiki/Inductance#Mutual_inductance", kind="encyclopedia"),
    dict(id="cite.wikipedia-section-modulus", title="Wikipedia — Section modulus", url="https://en.wikipedia.org/wiki/Section_modulus", kind="encyclopedia"),
    dict(id="cite.wikipedia-thermal-expansion", title="Wikipedia — Thermal expansion", url="https://en.wikipedia.org/wiki/Thermal_expansion", kind="encyclopedia"),
    dict(id="cite.wikipedia-bathtub", title="Wikipedia — Bathtub curve", url="https://en.wikipedia.org/wiki/Bathtub_curve", kind="encyclopedia"),
    dict(id="cite.wikipedia-surface-roughness", title="Wikipedia — Surface roughness", url="https://en.wikipedia.org/wiki/Surface_roughness", kind="encyclopedia"),
    dict(id="cite.wikipedia-taylor", title="Wikipedia — Taylor series", url="https://en.wikipedia.org/wiki/Taylor_series", kind="encyclopedia"),
    dict(id="cite.wikipedia-ackermann", title="Wikipedia — Ackermann steering geometry", url="https://en.wikipedia.org/wiki/Ackermann_steering_geometry", kind="encyclopedia"),
    dict(id="cite.wikipedia-rms", title="Wikipedia — Root mean square", url="https://en.wikipedia.org/wiki/Root_mean_square", kind="encyclopedia"),
    dict(id="cite.wikipedia-streeter", title="Wikipedia — Streeter–Phelps equation", url="https://en.wikipedia.org/wiki/Streeter%E2%80%93Phelps_equation", kind="encyclopedia"),
]

CONCEPTS = [
    dict(id="concept.heat.fins", name="Extended-surface fins", domain="Chemical",
         blurb="Fin efficiency compares real conduction–convection fins to an isothermal ideal.",
         related_equations=["eq.heat.fin_efficiency_idea"],
         related_topics=["thermal-resistance", "convection-intro"]),
    dict(id="concept.chem.packed_beds", name="Packed-bed pressure drop", domain="Chemical",
         blurb="Ergun combines viscous and inertial losses through porous media.",
         related_equations=["eq.chem.ergun"],
         related_topics=["reactors-intro", "darcy-weisbach"]),
]

TOPIC_LINKS = {
    "statics-structures": ["eq.mech.parallel_axis", "eq.civil.section_modulus"],
    "darcy-weisbach": ["eq.fluids.hydraulic_diameter"],
    "reynolds-number": ["eq.fluids.hydraulic_diameter"],
    "open-channel-flow": ["eq.fluids.hydraulic_diameter"],
    "thermal-resistance": ["eq.heat.fin_efficiency_idea"],
    "reactors-intro": ["eq.chem.ergun"],
    "transformers-intro": ["eq.elec.mutual_inductance"],
    "electromagnetics-intro": ["eq.elec.mutual_inductance"],
    "stability-margins": ["eq.controls.gain_margin_db"],
    "aircraft-stability-control": ["eq.aerospace.dynamic_stability_idea"],
    "neutron-moderation": ["eq.nuclear.migration_area"],
    "strength-of-materials": ["eq.civil.section_modulus", "eq.materials.thermal_expansion"],
    "materials-overview": ["eq.materials.thermal_expansion"],
    "failure-distributions": ["eq.reliability.bathtub_regions"],
    "manufacturing-overview": ["eq.mfg.surface_roughness_ra"],
    "pid-control": ["eq.controls.pid_isa"],
    "renewables-storage-intro": ["eq.energy.round_trip_storage"],
    "derivatives": ["eq.math.taylor_second"],
    "numerical-methods": ["eq.comp.central_difference", "eq.math.taylor_second"],
    "fault-tree-intro": ["eq.safety.event_probability_indep"],
    "vehicle-dynamics-chassis": ["eq.auto.ackermann"],
    "data-center-cooling-design": ["eq.datacenter.delta_t_aisle"],
    "robotics-overview": ["eq.robotics.workspace_volume_proxy"],
    "physiological-fluid-mechanics": ["eq.biomed.poiseuille_resistance"],
    "multivariable-calculus": ["eq.math.chain_rule_multi"],
    "ac-phasors": ["eq.elec.rms_sine"],
    "electrical-power": ["eq.elec.rms_sine"],
    "distillation-intro": ["eq.petro.tray_efficiency"],
    "python-basics": ["eq.coding.big_o_hash"],
    "water-treatment-intro": ["eq.enviro.streeter_phelps_idea"],
    "requirements-interfaces": ["eq.systems.interface_n2"],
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
            "review_notes": "Bulk wave-10 seed",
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

    print(f"wave10 equations={n_eq} citations={n_ci} concepts={n_co} topics_updated={n_tp}")


if __name__ == "__main__":
    main()
