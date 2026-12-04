"""Print every assumption line for selected equation files."""
from pathlib import Path

ids = Path(r"c:/code/codex/_eq_dump.py").read_text(encoding="utf-8")
# reuse id list by scanning yaml directly
root = Path(r"c:/code/codex/knowledge/equations")
names = [
    "eq.aerospace.lift_force",
    "eq.aerospace.stall_speed",
    "eq.aerospace.range_breguet",
    "eq.aerospace.endurance_prop",
    "eq.aerospace.prop_efficiency",
    "eq.aerospace.dynamic_stability_idea",
    "eq.thermo.ideal_gas",
    "eq.thermo.steady_energy_balance",
    "eq.fluids.mach_number",
    "eq.fluids.continuity",
    "eq.biomed.fick_principle",
    "eq.biomed.ejection_fraction",
    "eq.civil.center_of_pressure",
    "eq.civil.manning",
    "eq.civil.beam_bending",
    "eq.materials.paris_law",
    "eq.materials.creep_norton",
    "eq.aerospace.oswald_efficiency",
    "eq.aerospace.lift_curve_slope",
    "eq.mech.rigid_euler",
]
for i in names:
    text = (root / f"{i}.yaml").read_text(encoding="utf-8")
    lines = text.splitlines()
    print("===", i)
    grab = False
    for line in lines:
        if line.startswith("assumptions:"):
            grab = True
            continue
        if grab:
            if line.startswith("- ") or line.startswith("  - "):
                print(line)
            elif line and not line.startswith(" ") and not line.startswith("-"):
                break
    print()
