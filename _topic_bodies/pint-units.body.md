# Unit-safe quantities with Pint

Pint attaches a unit to a magnitude and evaluates operations in quantity calculus. A quantity is a magnitude plus a unit. Compatible quantities convert by a scale. Incompatible dimensions are rejected on addition and on comparison. This article answers how to keep a registry consistent, which conversions are a linear factor, why offset temperatures are a separate case, how dimensional homogeneity and the Buckingham count fit a pipe-flow example, and where a unit-aware calculation still accepts a wrong but dimensionally legal number.

The library makes unit bookkeeping executable. It does not know whether the magnitude came from the right sensor.

## Registry, parse, convert

Create one unit registry for a project and pass it explicitly where reproducibility matters. Parsing `2 m` and `30 cm` on that registry yields quantities. Addition converts to a common unit and adds magnitudes. The reporting conversion happens at the output boundary, and the label uses the same unit as the converted magnitude.

Multiplication and division combine dimensions. Addition requires dimensions that match after conversion. Stripping `.magnitude` in the middle of a derivation throws the unit away. The rest of the pipeline is then ordinary floats, and a later addition of a time and a length will succeed. Convert at a documented boundary: into a routine that only accepts SI floats, and back onto a quantity as soon as the number returns.

**Checkable example.** Length \(2\,\mathrm{m}\) plus \(30\,\mathrm{cm}\). The centimetre magnitude converts by a linear factor. With \(x=30\) in centimetres and \(f=0.01\,\mathrm{m\,cm^{-1}}\),

$$
x_{\mathrm{SI}}=x\cdot f
$$

[eq.coding.unit_conversion] gives \(0.30\,\mathrm{m}\). The assumption is a linear scale, not an offset temperature. Adding the metre quantity produces \(2.30\,\mathrm{m}\). Adding a duration of \(5\,\mathrm{s}\) to the length must fail. Under quantity calculus the two sides of a legal equation match:

$$
[L]=[R]
$$

[eq.coding.pint_dimensionality]. Length and time do not match, so the addition is rejected. That rejection is a bookkeeping check. It does not prove the \(2\,\mathrm{m}\) tape was on the pipe you think it was.

A test suite around those two operations, both asserted, has a pass rate

$$
P=\frac{N_{\mathrm{pass}}}{N_{\mathrm{tests}}}
$$

[eq.coding.unit_test_pass_rate] once the suite is defined. Two tests, both passing, give \(P=1\). A suite that only adds the lengths will stay green if a refactor stops raising on the time addition. Include the expected rejection in \(N_{\mathrm{tests}}\).

## Coherent units and temperature

A coherent derived unit is a product of base-unit powers:

$$
[Q]=\prod_i\mathrm{B}_i^{e_i}
$$

[eq.math.si_coherent], in a coherent SI system. The pascal is \(\mathrm{kg\,m^{-1}\,s^{-2}}\): mass, length, and time with exponents \(1,\ -1,\ -2\). A pressure computed as \(\rho V^{2}\) has those dimensions. A pressure computed as \(\rho V\) does not, and a dimensionality check against pascal fails even though every input carried a unit. That is the useful failure. The check uses the exponents; it does not look up a material allowable.

Offset temperatures sit outside [eq.coding.unit_conversion]. The factor formula has no additive constant. A reading of \(20\,^\circ\mathrm{C}\) is not \(20\times f\) kelvin for a dimensionless or unity \(f\). Absolute temperature and a temperature difference are different quantities in a careful registry: differences convert by a scale, absolute temperatures carry the offset. Adding \(10\,\mathrm{K}\) to \(20\,^\circ\mathrm{C}\) can be a legal temperature rise. Adding \(10\,^\circ\mathrm{C}\) stored as an absolute to another absolute, by naively adding the magnitudes 10 and 20, double-counts nothing in the numbers and still mis-states the operation if one of them was a rise. Name the quantity in the variable: `delta_T` versus `T_abs`. Test both.

## How many dimensionless groups

When a relation is dimensionally homogeneous, the variables include everything relevant, and a dimension matrix represents their dependencies with rank \(r\), the number of independent dimensionless groups is

$$
k = n - r
$$

[eq.math.buckingham_pi]. Pipe friction written with density \(\rho\), velocity \(V\), diameter \(D\), and viscosity \(\mu\) has \(n=4\) quantities and three base dimensions (mass, length, time), so \(r=3\) and \(k=1\). That one group is a Reynolds number. The count does not by itself write the group; it says a complete homogeneous relation among these four is a relation in one dimensionless argument. Leave out roughness and you have assumed roughness does not matter. That assumption is in the theorem’s premises (all relevant variables included), not in Pint.

Pint will still add `1.2 kg/m**3` to `1.2 g/cm**3` only after conversion, and will refuse to add either to a viscosity. It will not tell you that roughness belonged in the list.

## Boundaries with arrays and with the harness

Numeric libraries often want a bare array in a fixed unit. The safe pattern is a thin wrapper: check dimensions, convert to the SI unit the array routine documents, pass magnitudes, and reattach the output unit the routine documents. Doing the conversion inside the numeric kernel, or not at all, is how a metre array and a millimetre array meet in one multiply.

A harness tool that accepts unit strings is another boundary. The string `0.05 m` should agree with the Pint quantity you would have built. If you strip the unit and send `0.05`, you are betting the schema’s description. Keep the quantity until the schema forces the issue, then convert with an explicit \(f\) and record \(f\).

Registry aliases are part of the project. A custom unit defined in one notebook and not in the test runtime will fail parsing on CI, or worse, parse against a different definition. Store the registry setup next to the tests. Prefer SI coherent outputs in files other people will read, and keep the original stated unit in the metadata so a 2.30 m result can be traced to a 30 cm measurement.

## How unit-aware code still fails

| Failure | What happens | What the check can and cannot do |
|---|---|---|
| `.magnitude` taken too early | Later add of seconds and metres succeeds | [eq.coding.pint_dimensionality] never sees the quantities |
| Linear factor on °C absolute | 20 °C becomes 20 K | Outside the assumption of [eq.coding.unit_conversion] |
| Right dimensions, wrong sensor | A length from the wrong pipe adds cleanly to 2.30 m | Homogeneity does not know the hardware |
| Two registries | `m` parses and a project unit does not, or parses differently | Pin one registry in the test suite |
| Broadcast of a quantity across a bare array | Units dropped or a surprising object dtype | Convert at a named boundary |
| Buckingham count with a missing variable | \(k\) is “right” for the wrong list | The theorem assumed the list was complete |
| Pass rate on conversion tests only | \(P=1\) while the rejection test is absent | Define \(N_{\mathrm{tests}}\) to include the illegal add |
| Offset difference versus absolute | A rise of 10 °C added as if it were an absolute | Name and test the two operations separately |

The 2.30 m result is the checkable success. The 5 s rejection is the checkable failure. Both belong in the suite before a larger model trusts the helper.

## Limits and links

Pint enforces the algebra of dimensions you attached. It does not calibrate instruments, choose which variables belong in a relation, or apply an offset the linear factor formula omits. Coherent SI tells you the base-unit product. It does not pick a unit system for a drawing that is contractually in inches; it tells you the conversion must be explicit.

Read [SI units and dimensions](topic.html?id=si-units) and [Dimensional analysis](topic.html?id=dimensional-analysis) for the quantity system behind the checks. Build the wrappers as [Functions and modules](topic.html?id=python-functions-modules). Send converted arguments through [Calling the engineering harness](topic.html?id=calling-engineering-harness) and [JSON tool schemas](topic.html?id=json-tool-schemas).
