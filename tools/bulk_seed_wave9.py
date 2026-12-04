# -*- coding: utf-8 -*-
"""Ninth bulk knowledge wave — keep expanding SSOT coverage."""
from __future__ import annotations

from pathlib import Path

import yaml

from codex_knowledge import CONTENT, KNOWLEDGE, load_equations


def E(**kw):
    return kw


EQUATIONS = [
    E(id="eq.mech.hooke_spring", name="Linear spring law", domain="Mechanical",
      latex=r"F=kx", blurb="Restoring force proportional to displacement.",
      symbols=[("F", "Force", "N"), ("k", "Stiffness", "N/m"), ("x", "Displacement", "m")],
      assumptions=["Linear elastic spring"],
      methodologies=["constitutive-relations", "lumped-dynamics"],
      related_topics=["vibrations-intro", "continuum-and-properties"],
      cite="cite.wikipedia-hooke"),
    E(id="eq.mech.torsional_spring", name="Torsional spring", domain="Mechanical",
      latex=r"M=\kappa\theta", blurb="Moment proportional to twist angle.",
      symbols=[("M", "Moment", "N*m"), (r"\kappa", "Torsional stiffness", "N*m/rad"), (r"\theta", "Angle", "rad")],
      assumptions=["Linear torsional spring"],
      methodologies=["constitutive-relations", "lumped-dynamics"],
      related_topics=["vibrations-intro", "robot-dynamics", "sensors-actuators"],
      cite="cite.wikipedia-hooke"),
    E(id="eq.fluids.euler_eq_along", name="Euler equation along streamline", domain="Mechanical",
      latex=r"\frac{\partial V}{\partial t}+V\frac{\partial V}{\partial s}=-\frac{1}{\rho}\frac{\partial p}{\partial s}+g_s",
      blurb="Inviscid momentum along a streamline.",
      symbols=[("V", "Speed", "m/s"), ("s", "Streamwise coordinate", "m"), ("p", "Pressure", "Pa"),
               (r"\rho", "Density", "kg/m^3")],
      assumptions=["Inviscid continuum"],
      methodologies=["conservation-laws", "continuum-fields"],
      related_topics=["bernoulli", "compressible-flow-intro", "continuity-equation"],
      cite="cite.wikipedia-euler-fluid"),
    E(id="eq.heat.nusselt_flat_plate", name="Flat-plate Nu (laminar local idea)", domain="Chemical",
      latex=r"\mathrm{Nu}_x=0.332\,\mathrm{Re}_x^{1/2}\mathrm{Pr}^{1/3}", blurb="Local laminar forced-convection Nu on an isothermal plate.",
      symbols=[(r"\mathrm{Nu}_x", "Local Nusselt", "1"), (r"\mathrm{Re}_x", "Local Reynolds", "1"),
               (r"\mathrm{Pr}", "Prandtl", "1")],
      assumptions=["Laminar boundary layer", "Constant properties", "Pr≳0.6 typical"],
      methodologies=["dimensionless-correlations", "transport-phenomena"],
      related_topics=["nusselt-correlations", "convection-intro"],
      cite="cite.wikipedia-nusselt"),
    E(id="eq.chem.henry_law", name="Henry's law", domain="Chemical",
      latex=r"p_i=H x_i", blurb="Partial pressure proportional to liquid mole fraction (dilute).",
      symbols=[("p_i", "Partial pressure", "Pa"), ("H", "Henry constant", "Pa"), ("x_i", "Liquid mole fraction", "1")],
      assumptions=["Dilute ideal solution form"],
      methodologies=["property-models", "transport-phenomena"],
      related_topics=["distillation-intro", "water-treatment-intro", "petrochemical-overview"],
      cite="cite.wikipedia-henry"),
    E(id="eq.elec.norton_current", name="Norton equivalent current", domain="Electrical",
      latex=r"I_N=\frac{V_{Th}}{R_{Th}}", blurb="Norton current from Thévenin pair.",
      symbols=[("I_N", "Norton current", "A"), ("V_{Th}", "Thévenin voltage", "V"),
               ("R_{Th}", "Thévenin resistance", "ohm")],
      assumptions=["Linear network at the port"],
      methodologies=["circuit-analysis", "network-analogy"],
      related_topics=["ohms-law", "kirchhoff-laws", "series-parallel-resistors"],
      cite="cite.wikipedia-norton"),
    E(id="eq.elec.thevenin_voltage", name="Thévenin open-circuit voltage", domain="Electrical",
      latex=r"V_{Th}=V_{\mathrm{oc}}", blurb="Thévenin voltage equals port open-circuit voltage.",
      symbols=[("V_{Th}", "Thévenin voltage", "V"), (r"V_{\mathrm{oc}}", "Open-circuit voltage", "V")],
      assumptions=["Linear network"],
      methodologies=["circuit-analysis", "network-analogy"],
      related_topics=["ohms-law", "kirchhoff-laws", "electrical-power"],
      cite="cite.wikipedia-thevenin"),
    E(id="eq.controls.root_locus_angle", name="Root-locus angle condition", domain="Controls",
      latex=r"\angle L(s)=(2k+1)180^{\circ}", blurb="Points on the locus satisfy odd multiples of 180° for positive K.",
      symbols=[("L", "Loop gain", "1"), ("s", "Complex frequency", "1/s"), ("k", "Integer", "1")],
      assumptions=["Open-loop L(s); positive gain convention"],
      methodologies=["feedback-control"],
      related_topics=["stability-margins", "transfer-functions", "pid-control"],
      cite="cite.wikipedia-root-locus"),
    E(id="eq.aerospace.lift_curve_slope", name="Thin-airfoil lift slope", domain="Aerospace",
      latex=r"C_{L\alpha}=2\pi", blurb="Ideal 2D thin-airfoil lift-curve slope per radian.",
      symbols=[(r"C_{L\alpha}", "Lift-curve slope", "1/rad")],
      assumptions=["Inviscid thin airfoil theory", "Small angle"],
      methodologies=["dimensional-analysis", "continuum-fields"],
      related_topics=["flight-mechanics-intro", "aircraft-stability-control", "aerospace-overview"],
      cite="cite.wikipedia-thin-airfoil"),
    E(id="eq.nuclear.one_group_critical", name="One-group criticality condition", domain="Nuclear",
      latex=r"k_{\mathrm{eff}}=\frac{\nu\Sigma_f/D}{B_g^{2}+\Sigma_a/D}", blurb="Critical when production balances leakage+absorption (schematic).",
      symbols=[(r"k_{\mathrm{eff}}", "Effective multiplication", "1"), (r"\nu\Sigma_f", "Fission production", "1/m"),
               ("D", "Diffusion coeff", "m"), ("B_g", "Geometric buckling", "1/m"),
               (r"\Sigma_a", "Absorption", "1/m")],
      assumptions=["One-group diffusion bare reactor schematic"],
      methodologies=["nuclear-methods", "continuum-fields"],
      related_topics=["criticality-intro", "neutron-moderation"],
      cite="cite.wikipedia-buckling"),
    E(id="eq.civil.truss_method_joints", name="Joint equilibrium (2D)", domain="Civil",
      latex=r"\sum F_x=0,\quad\sum F_y=0", blurb="Planar joint force equilibrium used in method of joints.",
      symbols=[("F_x", "Force x", "N"), ("F_y", "Force y", "N")],
      assumptions=["Pin joints", "Static truss"],
      methodologies=["structural-mechanics", "conservation-laws"],
      related_topics=["statics-structures", "civil-engineering-overview"],
      cite="cite.wikipedia-statics"),
    E(id="eq.materials.rule_of_mixtures_e", name="Rule of mixtures (modulus)", domain="Materials",
      latex=r"E_c=E_f V_f+E_m(1-V_f)", blurb="Isostrain composite modulus estimate.",
      symbols=[("E_c", "Composite modulus", "Pa"), ("E_f", "Fiber modulus", "Pa"),
               ("E_m", "Matrix modulus", "Pa"), ("V_f", "Fiber volume fraction", "1")],
      assumptions=["Isostrain Voigt bound idealization"],
      methodologies=["constitutive-relations", "manufacturing-process"],
      related_topics=["materials-selection-intro", "biomaterials-device-materials", "materials-overview"],
      cite="cite.wikipedia-rule-mixtures"),
    E(id="eq.reliability.exponential_reliability", name="Exponential reliability", domain="Reliability",
      latex=r"R(t)=e^{-\lambda t}", blurb="Reliability under constant hazard rate λ.",
      symbols=[("R", "Reliability", "1"), (r"\lambda", "Failure rate", "1/s"), ("t", "Time", "s")],
      assumptions=["Memoryless exponential lifetime"],
      methodologies=["reliability-methods"],
      related_topics=["failure-distributions", "reliability-overview", "fault-tree-intro"],
      cite="cite.wikipedia-mtbf"),
    E(id="eq.mfg.feed_rate", name="Turning feed speed", domain="Manufacturing",
      latex=r"v_f=f\,n", blurb="Feed speed from feed per rev and spindle speed.",
      symbols=[("v_f", "Feed speed", "m/s"), ("f", "Feed per rev", "m"), ("n", "Spindle speed", "1/s")],
      assumptions=["Constant feed"],
      methodologies=["manufacturing-process"],
      related_topics=["manufacturing-overview", "additive-manufacturing-intro"],
      cite="cite.wikipedia-mrr"),
    E(id="eq.robotics.manipulability", name="Yoshikawa manipulability", domain="Robotics",
      latex=r"w=\sqrt{\det(JJ^{T})}", blurb="Scalar measure of instantaneous kinematic dexterity.",
      symbols=[("w", "Manipulability", "1"), ("J", "Jacobian", "1")],
      assumptions=["Square or fat Jacobian as applicable"],
      methodologies=["linear-algebra-methods", "optimization-simulation"],
      related_topics=["robot-kinematics", "motion-planning-intro", "robot-dynamics"],
      cite="cite.wikipedia-jacobian-robotics"),
    E(id="eq.systems.roi", name="Return on investment", domain="Systems",
      latex=r"\mathrm{ROI}=\frac{\mathrm{Gain}-\mathrm{Cost}}{\mathrm{Cost}}", blurb="Net gain relative to cost.",
      symbols=[("ROI", "Return on investment", "1"), ("Gain", "Return", "1"), ("Cost", "Investment", "1")],
      assumptions=["Consistent cash basis"],
      methodologies=["techno-economic-analysis"],
      related_topics=["data-center-investment-case", "data-center-techno-economic-analysis", "systems-engineering-overview"],
      cite="cite.wikipedia-roi"),
    E(id="eq.energy.capacity_credit_idea", name="Capacity credit proxy", domain="Energy",
      latex=r"\mathrm{CC}=\frac{P_{\mathrm{firm}}}{P_{\mathrm{rated}}}", blurb="Firm capacity contribution over nameplate rating.",
      symbols=[("CC", "Capacity credit", "1"), (r"P_{\mathrm{firm}}", "Firm power", "W"),
               (r"P_{\mathrm{rated}}", "Rated power", "W")],
      assumptions=["Planning definition of firm power"],
      methodologies=["techno-economic-analysis"],
      related_topics=["power-grid-basics", "renewables-storage-intro", "energy-systems-overview"],
      cite="cite.wikipedia-capacity-factor"),
    E(id="eq.math.integration_by_parts", name="Integration by parts", domain="Mathematics",
      latex=r"\int u\,dv=uv-\int v\,du", blurb="Product-rule rearranged for integrals.",
      symbols=[("u", "Differentiated factor", "1"), ("v", "Integrated factor", "1")],
      assumptions=["Sufficient smoothness"],
      methodologies=["calculus-foundations"],
      related_topics=["integrals", "derivatives", "ordinary-differential-equations"],
      cite="cite.wikipedia-ibp"),
    E(id="eq.math.lhopital", name="L'Hôpital's rule", domain="Mathematics",
      latex=r"\lim\frac{f}{g}=\lim\frac{f'}{g'}", blurb="Indeterminate 0/0 or ∞/∞ forms via derivatives.",
      symbols=[("f", "Numerator", "1"), ("g", "Denominator", "1")],
      assumptions=["Conditions of the theorem satisfied"],
      methodologies=["calculus-foundations"],
      related_topics=["limits-continuity", "derivatives"],
      cite="cite.wikipedia-lhopital"),
    E(id="eq.comp.finite_difference_1st", name="Forward difference", domain="Computational",
      latex=r"f'(x)\approx\frac{f(x+h)-f(x)}{h}", blurb="First-order forward finite difference.",
      symbols=[("h", "Step", "1"), ("f", "Function", "1"), ("x", "Point", "1")],
      assumptions=["Smooth f", "Truncation O(h)"],
      methodologies=["numerical-approximation"],
      related_topics=["numerical-methods", "derivatives", "cfd-intro", "fea-intro"],
      cite="cite.wikipedia-finite-difference"),
    E(id="eq.safety.risk_priority_number", name="FMEA RPN", domain="Safety",
      latex=r"\mathrm{RPN}=S\times O\times D", blurb="Severity × occurrence × detection risk priority number.",
      symbols=[("RPN", "Risk priority number", "1"), ("S", "Severity", "1"), ("O", "Occurrence", "1"),
               ("D", "Detection", "1")],
      assumptions=["Ordinal scores on a defined scale"],
      methodologies=["risk-safety", "reliability-methods"],
      related_topics=["hazard-analysis-intro", "reliability-overview", "automotive-manufacturing-quality"],
      cite="cite.wikipedia-fmea"),
    E(id="eq.enviro.dilution_ratio", name="Simple dilution ratio", domain="Environmental",
      latex=r"S=\frac{Q_r+Q_w}{Q_w}", blurb="River+waste flow over waste flow as a dilution factor.",
      symbols=[("S", "Dilution ratio", "1"), ("Q_r", "River flow", "m^3/s"), ("Q_w", "Waste flow", "m^3/s")],
      assumptions=["Instant complete mixing idealization"],
      methodologies=["conservation-laws", "transport-phenomena"],
      related_topics=["water-treatment-intro", "air-dispersion-intro", "environmental-engineering-overview"],
      cite="cite.wikipedia-dilution"),
    E(id="eq.auto.engine_torque", name="Engine brake torque", domain="Automotive",
      latex=r"T=\frac{P}{\omega}", blurb="Torque from brake power and angular speed.",
      symbols=[("T", "Torque", "N*m"), ("P", "Power", "W"), (r"\omega", "Angular speed", "rad/s")],
      assumptions=["Steady operating point"],
      methodologies=["lumped-dynamics", "thermodynamic-cycles"],
      related_topics=["automotive-powertrain-systems", "automotive-engineering-overview"],
      cite="cite.wikipedia-torque"),
    E(id="eq.datacenter.wue", name="Water usage effectiveness", domain="Data Centers",
      latex=r"\mathrm{WUE}=\frac{V_{\mathrm{water}}}{E_{\mathrm{IT}}}", blurb="Site water use per IT energy.",
      symbols=[("WUE", "Water usage effectiveness", "m^3/J"), (r"V_{\mathrm{water}}", "Water volume", "m^3"),
               (r"E_{\mathrm{IT}}", "IT energy", "J")],
      assumptions=["Declared metering boundary"],
      methodologies=["techno-economic-analysis", "systems-engineering"],
      related_topics=["data-center-cooling-design", "data-center-thermal-loads-and-metrics",
                     "data-center-cooling-heat-reuse"],
      cite="cite.wikipedia-pue"),
    E(id="eq.biomed.ekg_period", name="Heart period from rate", domain="Biomedical",
      latex=r"T=\frac{60}{\mathrm{BPM}}", blurb="Mean cardiac period from beats per minute.",
      symbols=[("T", "Period", "s"), ("BPM", "Beats per minute", "1/min")],
      assumptions=["Steady mean rate"],
      methodologies=["lumped-dynamics", "systems-engineering"],
      related_topics=["biomedical-instrumentation", "physiological-fluid-mechanics"],
      cite="cite.wikipedia-heart-rate"),
    E(id="eq.coding.hash_load_factor", name="Hash table load factor", domain="Coding",
      latex=r"\alpha=\frac{n}{m}", blurb="Entries over buckets; drives collision behavior.",
      symbols=[(r"\alpha", "Load factor", "1"), ("n", "Entries", "1"), ("m", "Buckets", "1")],
      assumptions=["Static table size m"],
      methodologies=["computational-workflow"],
      related_topics=["python-basics", "python-functions-modules", "json-tool-schemas"],
      cite="cite.wikipedia-hash-table"),
    E(id="eq.petro.reflux_ratio", name="Reflux ratio", domain="Petrochemical",
      latex=r"R=\frac{L}{D}", blurb="Liquid reflux returned over distillate product.",
      symbols=[("R", "Reflux ratio", "1"), ("L", "Reflux molar flow", "mol/s"), ("D", "Distillate", "mol/s")],
      assumptions=["Steady column operation"],
      methodologies=["transport-phenomena", "conservation-laws"],
      related_topics=["distillation-intro", "petrochemical-overview"],
      cite="cite.wikipedia-distillation"),
    E(id="eq.math.svd_idea", name="SVD factorization", domain="Mathematics",
      latex=r"A=U\Sigma V^{T}", blurb="Singular value decomposition of a real matrix.",
      symbols=[("A", "Matrix", "1"), ("U", "Left singular vectors", "1"), (r"\Sigma", "Singular values", "1"),
               ("V", "Right singular vectors", "1")],
      assumptions=["Real matrix; economy/full forms as chosen"],
      methodologies=["linear-algebra-methods", "numerical-approximation"],
      related_topics=["linear-algebra", "eigenvalues-eigenvectors", "fea-intro", "numpy-arrays"],
      cite="cite.wikipedia-svd"),
]

CITATIONS = [
    dict(id="cite.wikipedia-euler-fluid", title="Wikipedia — Euler equations (fluid dynamics)", url="https://en.wikipedia.org/wiki/Euler_equations_(fluid_dynamics)", kind="encyclopedia"),
    dict(id="cite.wikipedia-nusselt", title="Wikipedia — Nusselt number", url="https://en.wikipedia.org/wiki/Nusselt_number", kind="encyclopedia"),
    dict(id="cite.wikipedia-henry", title="Wikipedia — Henry's law", url="https://en.wikipedia.org/wiki/Henry%27s_law", kind="encyclopedia"),
    dict(id="cite.wikipedia-norton", title="Wikipedia — Norton's theorem", url="https://en.wikipedia.org/wiki/Norton%27s_theorem", kind="encyclopedia"),
    dict(id="cite.wikipedia-thevenin", title="Wikipedia — Thévenin's theorem", url="https://en.wikipedia.org/wiki/Th%C3%A9venin%27s_theorem", kind="encyclopedia"),
    dict(id="cite.wikipedia-root-locus", title="Wikipedia — Root locus", url="https://en.wikipedia.org/wiki/Root_locus", kind="encyclopedia"),
    dict(id="cite.wikipedia-thin-airfoil", title="Wikipedia — Thin airfoil theory", url="https://en.wikipedia.org/wiki/Thin_airfoil_theory", kind="encyclopedia"),
    dict(id="cite.wikipedia-rule-mixtures", title="Wikipedia — Rule of mixtures", url="https://en.wikipedia.org/wiki/Rule_of_mixtures", kind="encyclopedia"),
    dict(id="cite.wikipedia-roi", title="Wikipedia — Return on investment", url="https://en.wikipedia.org/wiki/Return_on_investment", kind="encyclopedia"),
    dict(id="cite.wikipedia-ibp", title="Wikipedia — Integration by parts", url="https://en.wikipedia.org/wiki/Integration_by_parts", kind="encyclopedia"),
    dict(id="cite.wikipedia-lhopital", title="Wikipedia — L'Hôpital's rule", url="https://en.wikipedia.org/wiki/L%27H%C3%B4pital%27s_rule", kind="encyclopedia"),
    dict(id="cite.wikipedia-finite-difference", title="Wikipedia — Finite difference", url="https://en.wikipedia.org/wiki/Finite_difference", kind="encyclopedia"),
    dict(id="cite.wikipedia-fmea", title="Wikipedia — Failure mode and effects analysis", url="https://en.wikipedia.org/wiki/Failure_mode_and_effects_analysis", kind="encyclopedia"),
    dict(id="cite.wikipedia-dilution", title="Wikipedia — Dilution (equation)", url="https://en.wikipedia.org/wiki/Dilution_(equation)", kind="encyclopedia"),
    dict(id="cite.wikipedia-torque", title="Wikipedia — Torque", url="https://en.wikipedia.org/wiki/Torque", kind="encyclopedia"),
    dict(id="cite.wikipedia-heart-rate", title="Wikipedia — Heart rate", url="https://en.wikipedia.org/wiki/Heart_rate", kind="encyclopedia"),
    dict(id="cite.wikipedia-hash-table", title="Wikipedia — Hash table", url="https://en.wikipedia.org/wiki/Hash_table", kind="encyclopedia"),
    dict(id="cite.wikipedia-svd", title="Wikipedia — Singular value decomposition", url="https://en.wikipedia.org/wiki/Singular_value_decomposition", kind="encyclopedia"),
]

CONCEPTS = [
    dict(id="concept.elec.thevenin_norton", name="Thévenin–Norton equivalents", domain="Electrical",
         blurb="Linear port reduction to VTh/RTh or IN/RN.",
         related_equations=["eq.elec.thevenin_voltage", "eq.elec.norton_current"],
         related_topics=["ohms-law", "kirchhoff-laws"]),
    dict(id="concept.math.svd_toolkit", name="SVD toolkit", domain="Mathematics",
         blurb="SVD underpins conditioning, PCA-style reductions, and stable solves.",
         related_equations=["eq.math.svd_idea", "eq.comp.condition_number"],
         related_topics=["linear-algebra", "fea-intro"]),
]

TOPIC_LINKS = {
    "vibrations-intro": ["eq.mech.hooke_spring", "eq.mech.torsional_spring"],
    "bernoulli": ["eq.fluids.euler_eq_along"],
    "nusselt-correlations": ["eq.heat.nusselt_flat_plate"],
    "convection-intro": ["eq.heat.nusselt_flat_plate"],
    "distillation-intro": ["eq.chem.henry_law", "eq.petro.reflux_ratio"],
    "water-treatment-intro": ["eq.chem.henry_law", "eq.enviro.dilution_ratio"],
    "ohms-law": ["eq.elec.thevenin_voltage", "eq.elec.norton_current"],
    "kirchhoff-laws": ["eq.elec.thevenin_voltage", "eq.elec.norton_current"],
    "stability-margins": ["eq.controls.root_locus_angle"],
    "transfer-functions": ["eq.controls.root_locus_angle"],
    "flight-mechanics-intro": ["eq.aerospace.lift_curve_slope"],
    "aircraft-stability-control": ["eq.aerospace.lift_curve_slope"],
    "criticality-intro": ["eq.nuclear.one_group_critical"],
    "statics-structures": ["eq.civil.truss_method_joints"],
    "materials-selection-intro": ["eq.materials.rule_of_mixtures_e"],
    "biomaterials-device-materials": ["eq.materials.rule_of_mixtures_e"],
    "failure-distributions": ["eq.reliability.exponential_reliability"],
    "manufacturing-overview": ["eq.mfg.feed_rate"],
    "robot-kinematics": ["eq.robotics.manipulability"],
    "data-center-investment-case": ["eq.systems.roi"],
    "power-grid-basics": ["eq.energy.capacity_credit_idea"],
    "integrals": ["eq.math.integration_by_parts"],
    "limits-continuity": ["eq.math.lhopital"],
    "derivatives": ["eq.math.lhopital", "eq.comp.finite_difference_1st"],
    "numerical-methods": ["eq.comp.finite_difference_1st"],
    "hazard-analysis-intro": ["eq.safety.risk_priority_number"],
    "automotive-powertrain-systems": ["eq.auto.engine_torque"],
    "data-center-cooling-design": ["eq.datacenter.wue"],
    "biomedical-instrumentation": ["eq.biomed.ekg_period"],
    "python-basics": ["eq.coding.hash_load_factor"],
    "linear-algebra": ["eq.math.svd_idea"],
    "eigenvalues-eigenvectors": ["eq.math.svd_idea"],
    "petrochemical-overview": ["eq.petro.reflux_ratio", "eq.chem.henry_law"],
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
            "review_notes": "Bulk wave-9 seed",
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

    print(f"wave9 equations={n_eq} citations={n_ci} concepts={n_co} topics_updated={n_tp}")


if __name__ == "__main__":
    main()
