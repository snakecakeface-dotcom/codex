# -*- coding: utf-8 -*-
"""Wave 15 — cross 600 equations."""
from __future__ import annotations

from pathlib import Path
import re
import yaml
from codex_knowledge import CONTENT, KNOWLEDGE, load_equations


def E(**kw):
    return kw


EQUATIONS = [
    E(id="eq.mech.potential_energy_grav", name="Gravitational potential energy", domain="Mechanical",
      latex=r"U=m g h", blurb="Near-earth gravitational potential energy.",
      symbols=[("U", "Potential energy", "J"), ("m", "Mass", "kg"), ("g", "Gravity", "m/s^2"), ("h", "Height", "m")],
      assumptions=["Constant g", "Datum at h=0"],
      methodologies=["conservation-laws"], related_topics=["continuum-and-properties", "statics-structures"],
      cite="cite.wikipedia-potential-energy"),
    E(id="eq.fluids.dynamic_viscosity_def", name="Newtonian viscosity", domain="Mechanical",
      latex=r"\tau=\mu \frac{du}{dy}", blurb="Shear stress proportional to velocity gradient.",
      symbols=[(r"\tau", "Shear stress", "Pa"), (r"\mu", "Viscosity", "Pa*s"), ("u", "Velocity", "m/s"), ("y", "Wall-normal", "m")],
      assumptions=["Newtonian fluid", "Simple shear"],
      methodologies=["constitutive-relations", "transport-phenomena"], related_topics=["continuum-and-properties", "reynolds-number"],
      cite="cite.wikipedia-viscosity"),
    E(id="eq.heat.critical_radius_insulation", name="Critical insulation radius", domain="Chemical",
      latex=r"r_{\mathrm{cr}}=k/h", blurb="Cylinder radius minimizing heat loss for given k,h.",
      symbols=[(r"r_{\mathrm{cr}}", "Critical radius", "m"), ("k", "Insulation k", "W/(m*K)"), ("h", "HTC", "W/(m^2*K)")],
      assumptions=["Long cylinder", "Constant properties"],
      methodologies=["transport-phenomena", "network-analogy"], related_topics=["thermal-resistance", "convection-intro"],
      cite="cite.wikipedia-critical-radius"),
    E(id="eq.elec.faraday_loop_flux", name="Flux linkage EMF", domain="Electrical",
      latex=r"\mathcal{E}=-N\frac{d\Phi}{dt}", blurb="N-turn coil EMF from flux change.",
      symbols=[(r"\mathcal{E}", "EMF", "V"), ("N", "Turns", "1"), (r"\Phi", "Flux per turn", "Wb")],
      assumptions=["Lumped coil"],
      methodologies=["circuit-analysis", "continuum-fields"], related_topics=["transformers-intro", "electromagnetics-intro"],
      cite="cite.wikipedia-faraday"),
    E(id="eq.controls.delay_pade_1", name="First-order Pade delay", domain="Controls",
      latex=r"e^{-Ts}\approx\frac{1-Ts/2}{1+Ts/2}", blurb="First-order Padé approximation of a pure delay.",
      symbols=[("T", "Delay", "s"), ("s", "Laplace variable", "1/s")],
      assumptions=["Low-order approximation"],
      methodologies=["feedback-control", "numerical-approximation"], related_topics=["transfer-functions", "pid-control"],
      cite="cite.wikipedia-pade"),
    E(id="eq.aerospace.glide_speed_min_sink", name="Min-sink speed idea", domain="Aerospace",
      latex=r"V_{\mathrm{ms}}\propto\sqrt{W/(\rho S)}", blurb="Minimum-sink speed scales with wing loading.",
      symbols=[(r"V_{\mathrm{ms}}", "Min-sink speed", "m/s"), ("W", "Weight", "N"), (r"\rho", "Density", "kg/m^3"), ("S", "Area", "m^2")],
      assumptions=["Steady glide polar scaling"],
      methodologies=["lumped-dynamics", "dimensional-analysis"], related_topics=["flight-mechanics-intro", "aircraft-performance"],
      cite="cite.wikipedia-glide-ratio"),
    E(id="eq.math.harmonic_mean", name="Harmonic mean", domain="Mathematics",
      latex=r"H=\frac{n}{\sum_i 1/x_i}", blurb="Harmonic mean of positive numbers.",
      symbols=[("H", "Harmonic mean", "1"), ("n", "Count", "1"), ("x_i", "Value", "1")],
      assumptions=["Positive x_i"],
      methodologies=["numerical-approximation"], related_topics=["probability-statistics", "algebra-essentials"],
      cite="cite.wikipedia-harmonic-mean"),
    E(id="eq.nuclear.macroscopic_xs", name="Macroscopic cross section", domain="Nuclear",
      latex=r"\Sigma=N\sigma", blurb="Macroscopic XS from number density times microscopic XS.",
      symbols=[(r"\Sigma", "Macroscopic XS", "1/m"), ("N", "Number density", "1/m^3"), (r"\sigma", "Microscopic XS", "m^2")],
      assumptions=["Single nuclide contribution"],
      methodologies=["nuclear-methods"], related_topics=["neutron-moderation", "atomic-nucleus", "criticality-intro"],
      cite="cite.wikipedia-cross-section"),
    E(id="eq.civil.center_of_pressure", name="Center of pressure depth", domain="Civil",
      latex=r"y_{\mathrm{cp}}=y_c+\frac{I_c}{y_c A}", blurb="Center-of-pressure shift from centroid for a plane area.",
      symbols=[(r"y_{\mathrm{cp}}", "CP depth", "m"), ("y_c", "Centroid depth", "m"), ("I_c", "2nd moment", "m^4"), ("A", "Area", "m^2")],
      assumptions=["Plane submerged surface"],
      methodologies=["structural-mechanics", "conservation-laws"], related_topics=["hydrostatics", "statics-structures"],
      cite="cite.wikipedia-hydrostatics"),
    E(id="eq.energy.efficiency_from_heat_rate", name="Efficiency from heat rate", domain="Energy",
      latex=r"\eta=\frac{1}{\mathrm{HR}}", blurb="Thermal efficiency as reciprocal of heat rate (consistent units).",
      symbols=[(r"\eta", "Efficiency", "1"), ("HR", "Heat rate", "1")],
      assumptions=["Same energy units in HR"],
      methodologies=["thermodynamic-cycles", "techno-economic-analysis"], related_topics=["energy-systems-overview", "power-grid-basics"],
      cite="cite.wikipedia-heat-rate"),
    E(id="eq.coding.test_suite_duration", name="Test suite duration", domain="Coding",
      latex=r"T=\sum_i t_i", blurb="Suite wall time as sum of test durations (serial).",
      symbols=[("T", "Total time", "s"), ("t_i", "Test i time", "s")],
      assumptions=["Serial execution"],
      methodologies=["computational-workflow"], related_topics=["testing-numerical-code", "git-basics", "jupyter-notebooks"],
      cite="cite.wikipedia-unit-test"),
    E(id="eq.datacenter.cooling_tower_approach", name="Cooling tower approach", domain="Data Centers",
      latex=r"\Delta T_{\mathrm{app}}=T_{\mathrm{cws}}-T_{\mathrm{wb}}", blurb="Cold-water supply minus ambient wet bulb.",
      symbols=[(r"\Delta T_{\mathrm{app}}", "Approach", "K"), (r"T_{\mathrm{cws}}", "Cold water supply", "K"), (r"T_{\mathrm{wb}}", "Wet bulb", "K")],
      assumptions=["Defined tower operating point"],
      methodologies=["transport-phenomena", "techno-economic-analysis"], related_topics=["data-center-cooling-design", "data-center-cooling-heat-reuse"],
      cite="cite.wikipedia-cooling-tower"),
    E(id="eq.materials.hardness_rockwell_idea", name="Rockwell hardness reading", domain="Materials",
      latex=r"\mathrm{HR}=N-d/s", blurb="Rockwell number from depth reading with scale constants.",
      symbols=[("HR", "Rockwell hardness", "1"), ("N", "Scale constant", "1"), ("d", "Depth", "m"), ("s", "Scale factor", "m")],
      assumptions=["Specified Rockwell scale"],
      methodologies=["constitutive-relations", "manufacturing-process"], related_topics=["materials-overview", "manufacturing-overview"],
      cite="cite.wikipedia-rockwell"),
    E(id="eq.automotive.engine_bmep", name="Brake mean effective pressure", domain="Automotive",
      latex=r"\mathrm{BMEP}=\frac{W_b}{V_d}", blurb="Brake work per cycle over displaced volume.",
      symbols=[("BMEP", "Brake MEP", "Pa"), ("W_b", "Brake work/cycle", "J"), ("V_d", "Displacement", "m^3")],
      assumptions=["Defined engine cycle"],
      methodologies=["thermodynamic-cycles", "lumped-dynamics"], related_topics=["automotive-powertrain-systems", "automotive-engineering-overview"],
      cite="cite.wikipedia-bmep"),
    E(id="eq.robotics.ik_damped_least_squares", name="Damped least-squares IK", domain="Robotics",
      latex=r"\dot{q}=J^{T}(JJ^{T}+\lambda^{2}I)^{-1}\dot{x}", blurb="Damped Jacobian inverse for stable IK near singularities.",
      symbols=[("J", "Jacobian", "1"), (r"\lambda", "Damping", "1"), ("q", "Joints", "1"), ("x", "Task", "1")],
      assumptions=["Local linearization"],
      methodologies=["linear-algebra-methods", "optimization-simulation"], related_topics=["robot-kinematics", "motion-planning-intro"],
      cite="cite.wikipedia-inverse-kinematics"),
    E(id="eq.safety.lel_fraction", name="LEL fraction", domain="Safety",
      latex=r"\%\mathrm{LEL}=100\frac{C}{C_{\mathrm{LEL}}}", blurb="Concentration as percent of lower explosive limit.",
      symbols=[("C", "Concentration", "kg/m^3"), (r"C_{\mathrm{LEL}}", "LEL concentration", "kg/m^3")],
      assumptions=["Defined LEL basis"],
      methodologies=["risk-safety"], related_topics=["process-safety-petro", "hazard-analysis-intro", "engineering-safety-overview"],
      cite="cite.wikipedia-lel"),
    E(id="eq.biomed.ejection_fraction", name="Ejection fraction", domain="Biomedical",
      latex=r"\mathrm{EF}=\frac{\mathrm{EDV}-\mathrm{ESV}}{\mathrm{EDV}}", blurb="Stroke volume over end-diastolic volume.",
      symbols=[("EF", "Ejection fraction", "1"), ("EDV", "End-diastolic volume", "m^3"), ("ESV", "End-systolic volume", "m^3")],
      assumptions=["Defined imaging/measurement method"],
      methodologies=["lumped-dynamics", "systems-engineering"], related_topics=["physiological-fluid-mechanics", "biomedical-engineering-overview", "biomechanics"],
      cite="cite.wikipedia-ejection-fraction"),
    E(id="eq.mfg.takt_time", name="Takt time", domain="Manufacturing",
      latex=r"t_{\mathrm{takt}}=\frac{T_{\mathrm{available}}}{D}", blurb="Available production time over customer demand count.",
      symbols=[(r"t_{\mathrm{takt}}", "Takt time", "s"), (r"T_{\mathrm{available}}", "Available time", "s"), ("D", "Demand count", "1")],
      assumptions=["Steady demand over the period"],
      methodologies=["manufacturing-process"], related_topics=["manufacturing-overview", "process-capability", "additive-manufacturing-intro"],
      cite="cite.wikipedia-takt"),
    E(id="eq.comp.richardson_extrap", name="Richardson extrapolation idea", domain="Computational",
      latex=r"f^{*}=\frac{r^{p}f_h-f_{rh}}{r^{p}-1}", blurb="Combine coarse/fine estimates assuming order-p convergence.",
      symbols=[("r", "Refinement ratio", "1"), ("p", "Order", "1"), ("h", "Fine spacing", "1")],
      assumptions=["Asymptotic order-p error"],
      methodologies=["numerical-approximation"], related_topics=["numerical-methods", "cfd-intro", "fea-intro"],
      cite="cite.wikipedia-richardson"),
    E(id="eq.petro.k_factor_wilson", name="Wilson K-factor estimate", domain="Petrochemical",
      latex=r"K_i=\frac{P_{c,i}}{P}\exp\!\big[5.37(1+\omega_i)(1-T_{c,i}/T)\big]", blurb="Approximate K-value from critical properties and acentric factor.",
      symbols=[("K_i", "K-value", "1"), ("P", "Pressure", "Pa"), ("T", "Temperature", "K"), (r"\omega_i", "Acentric factor", "1")],
      assumptions=["Wilson correlation regime"],
      methodologies=["property-models"], related_topics=["distillation-intro", "petrochemical-overview"],
      cite="cite.wikipedia-k-value"),
]

CITATIONS = [
    dict(id="cite.wikipedia-potential-energy", title="Wikipedia — Potential energy", url="https://en.wikipedia.org/wiki/Potential_energy", kind="encyclopedia"),
    dict(id="cite.wikipedia-viscosity", title="Wikipedia — Viscosity", url="https://en.wikipedia.org/wiki/Viscosity", kind="encyclopedia"),
    dict(id="cite.wikipedia-critical-radius", title="Wikipedia — Critical insulation thickness", url="https://en.wikipedia.org/wiki/Critical_insulation_thickness", kind="encyclopedia"),
    dict(id="cite.wikipedia-pade", title="Wikipedia — Padé approximant", url="https://en.wikipedia.org/wiki/Pad%C3%A9_approximant", kind="encyclopedia"),
    dict(id="cite.wikipedia-harmonic-mean", title="Wikipedia — Harmonic mean", url="https://en.wikipedia.org/wiki/Harmonic_mean", kind="encyclopedia"),
    dict(id="cite.wikipedia-cross-section", title="Wikipedia — Neutron cross section", url="https://en.wikipedia.org/wiki/Neutron_cross_section", kind="encyclopedia"),
    dict(id="cite.wikipedia-cooling-tower", title="Wikipedia — Cooling tower", url="https://en.wikipedia.org/wiki/Cooling_tower", kind="encyclopedia"),
    dict(id="cite.wikipedia-rockwell", title="Wikipedia — Rockwell scale", url="https://en.wikipedia.org/wiki/Rockwell_scale", kind="encyclopedia"),
    dict(id="cite.wikipedia-bmep", title="Wikipedia — Mean effective pressure", url="https://en.wikipedia.org/wiki/Mean_effective_pressure", kind="encyclopedia"),
    dict(id="cite.wikipedia-lel", title="Wikipedia — Flammability limit", url="https://en.wikipedia.org/wiki/Flammability_limit", kind="encyclopedia"),
    dict(id="cite.wikipedia-ejection-fraction", title="Wikipedia — Ejection fraction", url="https://en.wikipedia.org/wiki/Ejection_fraction", kind="encyclopedia"),
    dict(id="cite.wikipedia-takt", title="Wikipedia — Takt time", url="https://en.wikipedia.org/wiki/Takt_time", kind="encyclopedia"),
    dict(id="cite.wikipedia-richardson", title="Wikipedia — Richardson extrapolation", url="https://en.wikipedia.org/wiki/Richardson_extrapolation", kind="encyclopedia"),
]

TOPIC_LINKS = {
    "continuum-and-properties": ["eq.mech.potential_energy_grav", "eq.fluids.dynamic_viscosity_def"],
    "statics-structures": ["eq.mech.potential_energy_grav", "eq.civil.center_of_pressure"],
    "reynolds-number": ["eq.fluids.dynamic_viscosity_def"],
    "thermal-resistance": ["eq.heat.critical_radius_insulation"],
    "transformers-intro": ["eq.elec.faraday_loop_flux"],
    "electromagnetics-intro": ["eq.elec.faraday_loop_flux"],
    "transfer-functions": ["eq.controls.delay_pade_1"],
    "pid-control": ["eq.controls.delay_pade_1"],
    "flight-mechanics-intro": ["eq.aerospace.glide_speed_min_sink"],
    "aircraft-performance": ["eq.aerospace.glide_speed_min_sink"],
    "probability-statistics": ["eq.math.harmonic_mean"],
    "neutron-moderation": ["eq.nuclear.macroscopic_xs"],
    "criticality-intro": ["eq.nuclear.macroscopic_xs"],
    "hydrostatics": ["eq.civil.center_of_pressure"],
    "energy-systems-overview": ["eq.energy.efficiency_from_heat_rate"],
    "testing-numerical-code": ["eq.coding.test_suite_duration"],
    "data-center-cooling-design": ["eq.datacenter.cooling_tower_approach"],
    "materials-overview": ["eq.materials.hardness_rockwell_idea"],
    "automotive-powertrain-systems": ["eq.automotive.engine_bmep"],
    "robot-kinematics": ["eq.robotics.ik_damped_least_squares"],
    "process-safety-petro": ["eq.safety.lel_fraction"],
    "physiological-fluid-mechanics": ["eq.biomed.ejection_fraction"],
    "manufacturing-overview": ["eq.mfg.takt_time"],
    "numerical-methods": ["eq.comp.richardson_extrap"],
    "distillation-intro": ["eq.petro.k_factor_wilson"],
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
        "lifecycle": {"status": "reviewed", "reviewed_at": "2026-12-03", "review_notes": "Bulk wave-15 seed"},
    }
    path = KNOWLEDGE / "equations" / f"{eid}.yaml"
    path.write_text(yaml.safe_dump(doc, sort_keys=False, allow_unicode=True), encoding="utf-8")
    existing.add(eid)
    latex_owners[key] = eid
    return True


def main():
    existing_eq = set(load_equations())
    latex_owners = {re.sub(r"\s+", "", (eq.get("latex") or "").lower()): eid for eid, eq in load_equations().items()}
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
    print(f"wave15 equations={n_eq} citations={n_ci} topics_updated={n_tp}")


if __name__ == "__main__":
    main()
