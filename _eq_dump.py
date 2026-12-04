"""Temporary dump of equation latex and assumptions. Delete after use."""
from pathlib import Path
import re

ids = """
eq.aerospace.lift_force
eq.aerospace.drag_force
eq.fluids.reynolds_number_pipe
eq.fluids.mach_number
eq.aerospace.induced_drag
eq.aerospace.aspect_ratio
eq.aerospace.thrust_required
eq.aerospace.reynolds_aero
eq.aerospace.oswald_efficiency
eq.fluids.blasius_cf
eq.fluids.mach_angle
eq.aerospace.rocket_thrust
eq.aerospace.dynamic_pressure
eq.aerospace.isp
eq.aerospace.stall_speed
eq.mech.newtons_second
eq.aerospace.endurance_prop
eq.aerospace.ceiling_service
eq.aerospace.prop_efficiency
eq.aerospace.glide_speed_min_sink
eq.aerospace.static_margin
eq.aerospace.load_factor
eq.aerospace.turn_rate
eq.mech.rigid_euler
eq.aerospace.lift_curve_slope
eq.aerospace.dynamic_stability_idea
eq.aerospace.lift_coefficient
eq.aerospace.drag_coefficient
eq.aerospace.range_breguet
eq.aerospace.glide_ratio
eq.aerospace.ceiling_roc
eq.mech.angular_momentum
eq.thermo.ideal_gas
eq.aerospace.rocket_equation
eq.aerospace.turbofan_bypass_ratio
eq.aerospace.turbofan_pressure_ratios
eq.aerospace.turbofan_net_thrust
eq.aerospace.turbofan_specific_thrust
eq.aerospace.turbofan_tsfc
eq.thermo.steady_energy_balance
eq.biomed.compliance
eq.materials.young_modulus
eq.biomed.hooke_soft_tissue
eq.materials.rule_of_mixtures_e
eq.materials.rule_mixtures_density
eq.biomed.wall_shear
eq.biomed.young_laplace
eq.biomed.strain_gauge
eq.biomed.allometric_idea
eq.biomed.poiseuille_flow
eq.elec.ohms_law
eq.elec.impedance
eq.elec.charge_current
eq.biomed.snr
eq.biomed.nyquist_rate
eq.mechatronics.adc_resolution
eq.biomed.ekg_period
eq.elec.wheatstone
eq.biomed.ohm_law_biopac
eq.fluids.continuity
eq.fluids.laminar_friction
eq.biomed.ohm_hemodynamic
eq.fluids.stokes_drag
eq.biomed.poiseuille_resistance
eq.biomed.reynolds_vascular
eq.biomed.fick_principle
eq.biomed.ejection_fraction
eq.civil.axial_stress
eq.civil.manning
eq.civil.equilibrium_force
eq.civil.beam_bending
eq.civil.beam_deflection_simple
eq.civil.hydrostatic_force_plane
eq.civil.rankine_active
eq.civil.chezy
eq.civil.mohr_coulomb
eq.civil.buckling_euler
eq.fluids.bernoulli
eq.fluids.froude_number
eq.env.weir_discharge
eq.fluids.hydraulic_diameter
eq.civil.manning_n_range_idea
eq.civil.equilibrium_moment
eq.civil.truss_method_joints
eq.mech.parallel_axis
eq.civil.section_modulus
eq.math.dot_product
eq.math.cross_product_mag
eq.mech.virtual_work
eq.mech.friction_coulomb
eq.civil.deflection_cantilever
eq.mech.potential_energy_grav
eq.civil.center_of_pressure
eq.civil.hookes_law_uniaxial
eq.civil.shear_stress_avg
eq.civil.torsion_round
eq.materials.von_mises
eq.materials.safety_factor
eq.civil.hooke_axial
eq.civil.mohr_circle_tau
eq.materials.thermal_expansion
eq.materials.creep_norton
eq.materials.thermal_stress
eq.materials.paris_law
""".split()

root = Path(r"c:/code/codex/knowledge/equations")
missing = []
out = []
for i in ids:
    p = root / f"{i}.yaml"
    if not p.exists():
        missing.append(i)
        continue
    text = p.read_text(encoding="utf-8")
    name = ""
    m = re.search(r"^name:\s*(.+)$", text, re.M)
    if m:
        name = m.group(1).strip().strip("'\"")
    latex = ""
    m = re.search(r"^latex:\s*(.+)$", text, re.M)
    if m:
        latex = m.group(1).strip()
        if latex in (">", "|", ">-", "|-"):
            # folded block — not expected
            latex = "(block)"
    assums = re.findall(r"(?m)^assumptions:\s*\n((?:^  - .+\n)+)", text)
    assum_s = ""
    if assums:
        items = re.findall(r"^  - (.+)$", assums[0], re.M)
        assum_s = " | ".join(items)
    else:
        m = re.search(r"^assumptions:\s*(.+)$", text, re.M)
        if m:
            assum_s = m.group(1).strip()
    syms = []
    # crude symbol blocks
    for block in re.findall(r"(?m)^- symbol: (.+)\n  meaning: (.+)\n  si_unit: (.+)", text):
        syms.append(f"{block[0].strip()}: {block[1].strip()} [{block[2].strip()}]")
    out.append("=== " + i + " ===")
    out.append("NAME: " + name)
    out.append("LATEX: " + latex)
    out.append("ASSUMPTIONS: " + assum_s)
    out.append("SYMBOLS: " + " ; ".join(syms))
    out.append("")

print("MISSING", len(missing))
for m in missing:
    print("MISSING", m)
print("FOUND", len(ids) - len(missing))
Path(r"c:/code/codex/_eq_dump.txt").write_text("\n".join(out), encoding="utf-8")
print("wrote", len(out), "lines")
