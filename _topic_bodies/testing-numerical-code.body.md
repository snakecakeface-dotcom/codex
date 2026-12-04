# Testing numerical code

Numerical software can print a plausible answer while the index is off, the unit is off, or the stopping test is off. Tests make expected behavior explicit and keep it explicit when the code changes. This article answers how to choose exact checks versus tolerances, how relative error, machine epsilon, and unit roundoff spacing set that tolerance, how a Newton step and a matrix condition number become test cases, and what a pass rate and a serial suite duration do and do not certify.

No single style of test establishes that a model matches the hardware. A suite establishes that selected properties hold for selected inputs.

## Exact checks and tolerances

Use exact equality for integers, for discrete flags, and for values that are exactly representable and computed without rounding. For floating results, compare with a documented tolerance. Absolute tolerance fits an error budget that stays constant near zero. Relative tolerance fits an error that should scale with the magnitude.

Relative error against a nonzero reference \(x\) is

$$
e_{\mathrm{rel}}=\frac{\lvert x-\hat{x}\rvert}{\lvert x\rvert}
$$

[eq.coding.relative_error]. **Checkable example.** Reference \(x=2\), computed \(\hat{x}=2.002\). Then \(e_{\mathrm{rel}}=0.001\). A test that allows relative error \(10^{-3}\) passes. A test that allows \(10^{-6}\) fails. Widening the tolerance until today’s bug passes is how the assertion stops testing. Set it from the accuracy the decision needs and from the rounding you can justify, and record that reason next to the number.

The teaching statement for unit roundoff is that a small enough increment does not change one:

$$
1+\varepsilon\neq 1\quad(\varepsilon\approx\varepsilon_{\mathrm{mach}})
$$

[eq.coding.machine_epsilon_idea], as a floating-point teaching statement. In binary floating point the local spacing is the unit in the last place

$$
\mathrm{ulp}(x)=2^{e-p+1}
$$

[eq.coding.floating_ulp]. For a binary64 value in the binade of 1, take exponent \(e=0\) and precision \(p=53\). Then \(\mathrm{ulp}(1)=2^{-52}\approx 2.22\times 10^{-16}\). An absolute tolerance much tighter than that, on a quantity of order 1 that went through several operations, will fail on rounding noise. An absolute tolerance of \(10^{-3}\) on that same quantity will pass a bug that moves the third digit. The ulp formula assumes a binary format. It tells you the gap at \(x\). It does not choose the engineering tolerance. The engineering tolerance has to be at least as large as genuine roundoff and as small as the decision requires.

## Conditioning and a Newton step

A linear solve can be sensitive even when the arithmetic is stable. For an invertible matrix and a consistent norm,

$$
\kappa(A)=\|A\|\|A^{-1}\|
$$

[eq.comp.condition_number]. The diagonal matrix with entries \(1\) and \(100\), in the matrix 2-norm, has \(\kappa=100\). A right-hand side perturbation can be amplified on the order of that factor in the solution. A test that only checks a residual of a well-scaled identity system will stay green on a solver that falls apart at \(\kappa=100\). Include one moderately conditioned system and assert the known solution with a tolerance that acknowledges \(\kappa\), not only machine epsilon.

This condition number is a property of the matrix in the chosen norm. It is a neighbor of “how good is the engineering model”: a friendly \(\kappa\) says the linear algebra is well scaled, not that the matrix is the right physics.

A scalar Newton update with nonzero derivative is

$$
x_{k+1}=x_k-\frac{f(x_k)}{f'(x_k)}
$$

[eq.coding.newton_raphson]. For \(f(x)=x^{2}-2\), \(f'(x)=2x\), and \(x_0=1\), the next value is \(1.5\). Assert that update exactly, within a couple of ulps, before you assert convergence. Then assert a later iterate against \(\sqrt{2}\) with a relative tolerance you can derive from the update, or compare to a known reference value such as \(1.414213562\) within \(10^{-9}\) relative if the implementation claims that accuracy. Also assert the guarded failure: a guess where \(f'=0\) must not return a finite fake root. The assumption \(f'\neq 0\) is part of the contract under test.

## Pass rate and serial duration

On a defined suite,

$$
P=\frac{N_{\mathrm{pass}}}{N_{\mathrm{tests}}}
$$

[eq.coding.unit_test_pass_rate]. Eighteen passes out of twenty tests give \(P=0.9\). The two failures are part of the result. Skipping them so the denominator shrinks raises \(P\) without fixing the code. Quoting \(P=1\) from a suite that never included the singular Newton guess or the \(\kappa=100\) system is a defined suite that is too small. Grow the suite when you learn a new failure mode, and let \(P\) move honestly.

Serial duration is the sum of case times:

$$
T=\sum_i t_i
$$

[eq.coding.test_suite_duration]. The assumption is serial execution. If five cases take \(0.2\,\mathrm{s}\) each, \(T=1.0\,\mathrm{s}\). Parallel workers can finish the wall clock sooner. That speedup does not change \(P\), and it is outside the serial-sum assumption. Report duration with the execution mode. A suite that became faster because it dropped the slow conditioning case improved \(T\) and damaged the definition of \(N_{\mathrm{tests}}\).

pytest collects tests, runs assertions, and supports parametrization and fixtures. Use it to run the same relative-error assertion on several magnitudes, not to hide setup in a fixture nobody can read. Failure text should show the expected value, the actual value, the unit, and the parameter. A message that says only `assert False` wastes the run.

## Properties, references, and what is out of reach

When a closed form is available, test it. The Newton update and the relative-error arithmetic above are that kind of check. When it is not, a property can still be tested: a length converter is linear, so `f(2x)=2f(x)` for differences; a sort of sensor ids is idempotent; a conservation residual on a closed balance stays at roundoff. A metamorphic check applies a change whose effect you know, such as scaling all inputs of a homogeneous function. These checks do not need the full answer at every point. They fail on a specific broken invariant. Keep the failing inputs, and the random seed if you sampled them.

A published reference may use a different unit, a different friction definition, or a one-sided convention. Write that down before comparing. A regression file that freezes a wrong output will protect the wrong output forever. Update a golden value only with a reason that is about the mathematics, and review the diff.

Separate two questions in the test plan. Software verification asks whether this function implements the method you named: the Newton update, the relative error, the linear solve. Validation asks whether that method is adequate for the hardware. A green unit test does not answer the second question. Say which one the file is for.

| Failure | How the suite stays green | What to add |
|---|---|---|
| Tolerance widened to fit a bug | \(e_{\mathrm{rel}}\) of 0.1 passes a \(10^{-1}\) gate | Gate from the decision, not from today’s error |
| Absolute tolerance on a huge magnitude | A 1 Pa error on 1 MPa looks tiny in absolute Pa and huge as \(e_{\mathrm{rel}}\) | Relative check when scale matters; the formula needs \(x\neq 0\) |
| ULP ignored | Equality on floats flakes across platforms | Tolerance at least a small multiple of [eq.coding.floating_ulp] where roundoff dominates |
| Only the identity matrix | \(\kappa\approx 1\) forever | A case with a known \(\kappa\), such as the diagonal 1 and 100 |
| Newton tested only at convergence | An off-by-one update still drifts toward the root | Assert \(x_1=1.5\) from \(x_0=1\) |
| Skipped failures | \(P\) rises because \(N_{\mathrm{tests}}\) fell | Keep the failing cases in the defined suite |
| Parallel time compared with serial \(T=\sum t_i\) | A “regression” in duration that is only scheduling | State the serial assumption |
| Golden file of an unexamined printout | The bug is now the specification | Replace with an independent expected value |

Edge cases belong in the suite when the contract allows them, and they belong in the rejection tests when it does not: empty arrays, a zero reference for relative error, a zero derivative, a singular matrix. Warnings that the numeric library emits should be visible in the test run, not filtered into silence.

## Limits and links

A test certifies the cases and properties it contains, on the versions it ran. It does not certify untested branches, and a pass rate of 0.9 is not an availability claim for the product. Conditioning explains sensitivity of a linear solve. It does not replace a derivation.

Build the functions under test in [Functions and modules](topic.html?id=python-functions-modules). The numerical context for tolerances is [Numerical methods](topic.html?id=numerical-methods). Statistical comparisons of residuals sit with [Probability and statistics](topic.html?id=probability-statistics). Store the suite next to the code with [Git basics](topic.html?id=git-basics).
