---
id: algebra-essentials
title: Algebra essentials
domain: Mathematics
status: outline
path: articles/algebra-essentials.html
blurb: Equations, exponents, logarithms, and rearranging formulas.
tags:
- algebra
methodologies:
- calculus-foundations
requires: []
sources:
- title: Khan Academy — Algebra
  url: https://www.khanacademy.org/math/algebra
  note: Free structured practice
- title: LibreTexts — Elementary Algebra
  url: https://math.libretexts.org/Bookshelves/Algebra/Elementary_Algebra_(OpenStax)
  note: Open textbook
- title: OpenStax — Elementary Algebra
  url: https://openstax.org/details/books/elementary-algebra-2e
  note: CC textbook
equations:
- eq.math.pythagorean
- eq.math.quadratic_formula
- eq.math.mean_variance
- eq.math.quadratic_mean_root
- eq.math.binomial_theorem
- eq.math.geometric_series
---

# Algebra essentials

Algebra is the set of legal moves that turn a relation you can write down into a number you can check. This article answers: which rearrangements preserve an equation; how powers and logarithms undo each other; how to solve a quadratic and read its discriminant; when a binomial expansion or a finite geometric sum has a closed form; and which of those formulas fail on the first engineering problem that violates an assumption.

A formula in a datasheet is already an equation. Solving it for the symbol you can measure, substituting numbers with units, and substituting the result back into the original line is the whole discipline. Symbolic software does not replace the last step.

## What an equation allows

An equation says two expressions name the same number on the domain where both are defined. Adding the same quantity to both sides, multiplying both sides by the same nonzero quantity, and applying a one-to-one function (such as the exponential, or the logarithm on positive numbers) produces an equivalent equation. Squaring both sides, multiplying by an expression that might be zero, and cancelling a factor you have not proved is nonzero all change the solution set.

**Linear solve.** For \(ax+b=c\) with \(a\neq 0\), \(x=(c-b)/a\). Electrical power \(P=I^{2}R\) rearranged for resistance is \(R=P/I^{2}\) only while \(I\neq 0\). With \(P=100\,\mathrm{W}\) and \(I=2\,\mathrm{A}\), \(R=100/4=25\,\Omega\). The check is the original line: \(I^{2}R=4\times 25=100\,\mathrm{W}\).

**Proportions.** If \(y=kx\) and \(k\) is constant, ratios of \(y\) equal ratios of \(x\). That statement is about the model \(y=kx\), not about every plot that looks roughly straight. A log-log plot that is straight is a power law \(y=kx^{n}\), and the slope is the exponent only after the logarithms are defined (positive \(x\) and \(y\)).

## Powers, roots, and logarithms

For a fixed positive base \(a\neq 1\) and exponents where the powers are defined:

- \(a^{m}a^{n}=a^{m+n}\) and \((a^{m})^{n}=a^{mn}\).
- \((ab)^{n}=a^{n}b^{n}\) when both factors are positive, or when \(n\) is an integer.
- \(a^{0}=1\) for \(a\neq 0\). \(a^{-n}=1/a^{n}\).
- \(\log_{a}(a^{x})=x\) and \(a^{\log_{a} x}=x\) for \(x>0\).
- \(\log_{a}(xy)=\log_{a}x+\log_{a}y\) and \(\log_{a}(x^{n})=n\log_{a}x\), again for positive arguments.
- Change of base: \(\log_{b}x=\ln x/\ln b\).

**Order of magnitude.** \(\log_{10} 2\approx 0.3010\), so \(2^{10}=1024\approx 10^{3}\). Ten doublings are about three orders of decimal magnitude; that is why kilobyte-scale counts and \(2^{10}\) sit next to each other. A repeated factor \(1.01\) doubles after \(N=\ln 2/\ln 1.01\) steps. \(\ln 2\approx 0.693\), \(\ln 1.01\approx 0.00995\), so \(N\approx 69.7\). The “rule of 72” is a rounded mnemonic for that calculation, not a separate law. \(\sqrt{10}\approx 3.162\), so \(10^{1.5}\approx 31.62\), and \(\log_{10}(31.62)\) returns \(1.5\) within ordinary rounding.

Roots are fractional powers: \(\sqrt{x}=x^{1/2}\) for \(x\ge 0\) in the reals. The equation \(x^{2}=9\) has two real solutions, \(x=3\) and \(x=-3\). Writing \(\sqrt{9}=3\) selects the nonnegative root. Dropping the negative root is a modeling choice (a length) or a mistake (a signed coordinate).

## Quadratics and the discriminant

A quadratic \(ax^{2}+bx+c=0\) with \(a\neq 0\) has roots

$$
x=\frac{-b\pm\sqrt{b^{2}-4ac}}{2a}
$$

The formula allows real or complex values under the radical [eq.math.quadratic_formula]. The quantity under the radical is the discriminant

$$
\Delta=b^{2}-4ac
$$

for real coefficients [eq.math.quadratic_mean_root]. Read \(\Delta\) before taking the square root:

| Discriminant | Roots over the reals | What to do in a calculation |
|---|---|---|
| \(\Delta>0\) | Two distinct real roots | Keep both until the model (time, length, concentration) rejects one |
| \(\Delta=0\) | One repeated real root | The graph touches the axis; a small coefficient error splits it into two nearby roots or a complex pair |
| \(\Delta<0\) | No real root | Stay in complex numbers, or conclude the real model has no solution |

The sum of the roots is \(-b/a\) and the product is \(c/a\), which is a fast check that does not repeat the square root. Completing the square is the same algebra written as a shift of the parabola; use it when you need the vertex \((-b/(2a),\; c-b^{2}/(4a))\) rather than the roots.

## Right triangles as an algebraic constraint

$$
a^{2}+b^{2}=c^{2}
$$

holds for a right triangle in the Euclidean plane, with the right angle between legs \(a\) and \(b\) [eq.math.pythagorean]. It is an attached geometry constraint, not a general identity for every triple that shows up in a formula. On a 3–4–5 triangle, \(9+16=25\). Solving for a leg, \(a=\sqrt{c^{2}-b^{2}}\), requires \(c\ge b\) when you stay in the reals and requires that the angle opposite \(c\) really is the right angle. A non-right triangle uses the law of cosines; applying the Pythagorean line there is the wrong model, not a rounding issue. Lengths in the symbol list are in metres when the equation is used as a geometric statement; the algebra is identical for any common unit.

## Binomial powers and finite geometric sums

For a nonnegative integer \(n\),

$$
(x+y)^{n}=\sum_{k=0}^{n}\binom{n}{k}x^{n-k}y^{k}
$$

[eq.math.binomial_theorem]. The hypothesis is the integer \(n\). The identity is the expanded product, not an approximation. For \(n=3\),

\[
(x+y)^{3}=x^{3}+3x^{2}y+3xy^{2}+y^{3}.
\]

At \(x=y=1\), both sides equal \(8\). The binomial coefficients for \(n=3\) are \(1,3,3,1\). Two failures are common: expanding \((x+y)^{2}\) as \(x^{2}+y^{2}\), and using the integer-\(n\) sum for a non-integer power. A non-integer power has an infinite series about \(0\) with a restricted radius; that series is a different statement.

A finite geometric sum with ratio \(r\neq 1\) and \(n\) terms starting at \(k=0\) is

$$
\sum_{k=0}^{n-1}r^{k}=\frac{1-r^{n}}{1-r}
$$

[eq.math.geometric_series]. The count of terms is \(n\), so the last power is \(r^{n-1}\), not \(r^{n}\). If \(r=1\), the sum is \(n\), which is why the closed form excludes that case. The infinite sum \(1/(1-r)\) needs \(|r|<1\) as an extra hypothesis this finite formula does not carry. Using the infinite form for a filter gain, a loan, or a truncated series when \(|r|\ge 1\) produces a number that is not the sum of the terms you wrote down.

## Sample mean is a neighbor

The arithmetic mean of a finite sample is

$$
\bar{x}=\frac{1}{n}\sum_{i=1}^{n}x_i
$$

[eq.math.mean_variance]. The record’s name in the equation file is the sample mean; the latex is that average, under the assumption of a finite sample. It is a neighbor of formula rearrangement: it defines a summary of numbers, and it is not derived by solving a polynomial. Interpretation of spread, bias, and sample size belongs with probability and statistics. Algebra’s job here is mechanical: the mean is the unique number \(\bar{x}\) for which the residuals sum to zero, \(\sum(x_i-\bar{x})=0\). For \(10,12,14\), the mean is \(12\), and the residuals \(-2,0,2\) sum to \(0\).

## Forms, when they apply, and common mistakes

| Form | When it applies | Common mistake |
|---|---|---|
| \(ax+b=c\) | \(a\neq 0\), same units on both sides after rearrangement | Dividing by a symbol that is zero at the operating point |
| \(R=P/I^{2}\) | \(P=I^{2}R\) and \(I\neq 0\) | Reporting resistance from power and voltage with this line |
| Quadratic formula | \(a\neq 0\); real or complex radical as the problem allows | Sign error on \(-b\); dividing by \(a\) instead of \(2a\) |
| Discriminant \(\Delta=b^{2}-4ac\) | Real coefficients | Treating \(\Delta<0\) as a failed calculator rather than a complex or empty real solution |
| Root sum and product | Same quadratic, \(a\neq 0\) | Checking only one root |
| Pythagorean relation | Euclidean plane, right angle between the legs | Using it on a general triangle or on orthogonal vectors that are not the sides of that triangle |
| Exponent and log rules | Arguments of logs positive; base positive and not 1 | \(\log(x+y)=\log x+\log y\); \((a+b)^{2}=a^{2}+b^{2}\) |
| Binomial theorem | Nonnegative integer \(n\) | Dropping binomial coefficients; using the finite sum for non-integer powers |
| Finite geometric sum | \(r\neq 1\); \(n\) terms from \(k=0\) | Off-by-one in the last power; infinite-sum formula when \(\lvert r\rvert\ge 1\) |
| Sample mean | Finite \(n\ge 1\) | Treating the formula as a variance, or as proof that the process mean equals \(\bar{x}\) |

## Orders of magnitude you should be able to redo

| Quantity | Scale | Basis |
|---|---|---|
| \(2^{10}\) | \(1.024\times 10^{3}\) | Direct power; \(\log_{10}2\approx 0.301\) gives \(10\times 0.301=3.01\) decades |
| \(10^{3}\), \(10^{6}\), \(10^{-3}\) | thousand, million, thousandth | Decimal definition of the exponent |
| Steps of \(+1\%\) to double | about \(70\) | \(\ln 2/\ln 1.01\approx 69.7\) |
| \(\sqrt{10}\) | about \(3.16\) | \(3.16^{2}=9.9856\), close to \(10\) |
| Relative gap of two roots | \(\sqrt{\Delta}/\lvert a\rvert\) | Difference of the \(\pm\) roots is \(\sqrt{\Delta}/\lvert a\rvert\) |

When \(b^{2}\) is much larger than \(\lvert 4ac\rvert\), the root that uses \(-b+\mathrm{sign}(b)\sqrt{\Delta}\) cancels leading digits. Compute the non-cancelling root first and recover the other from the product \(c/a\). That is algebra protecting floating-point evaluation; it does not change the formula.

## **Checkable example**

Solve \(2x^{2}-4x-6=0\). Here \(a=2\), \(b=-4\), \(c=-6\), and \(a\neq 0\).

1. Discriminant: \(\Delta=(-4)^{2}-4(2)(-6)=16+48=64\).
2. Roots: \(x=\big(4\pm\sqrt{64}\big)/4=(4\pm 8)/4\). So \(x=12/4=3\) and \(x=-4/4=-1\).
3. Sum of roots: \(3+(-1)=2\), and \(-b/a=4/2=2\).
4. Product: \(3(-1)=-3\), and \(c/a=-6/2=-3\).
5. Substitute \(x=3\): \(2(9)-4(3)-6=18-12-6=0\). Substitute \(x=-1\): \(2(1)-4(-1)-6=2+4-6=0\).

Both roots are real because \(\Delta>0\). If the constant term had been \(+6\) instead of \(-6\), then \(\Delta=16-48=-32<0\) and the same formula would return a complex pair, which is a solution of the polynomial and not a length.

Geometric check on the same page of arithmetic: four terms of ratio \(1/2\),

\[
\sum_{k=0}^{3}\left(\frac{1}{2}\right)^{k}=\frac{1-(1/2)^{4}}{1-1/2}=\frac{1-1/16}{1/2}=\frac{15}{8}=1.875.
\]

Adding \(1+0.5+0.25+0.125\) gives the same \(1.875\). The closed form used \(n=4\) and \(r\neq 1\).

## Two unknowns by substitution

Scalar algebra still solves a pair of linear relations before matrices are worth the setup. From \(x+y=10\) and \(x-y=4\), add the equations: \(2x=14\), so \(x=7\). Then \(y=10-7=3\). The second equation checks: \(7-3=4\). The same pair written as \(y=10-x\) and \(y=x-4\) intersects once. If the second equation had been \(2x+2y=20\), it would be the first equation doubled, the intersection would be a whole line, and “the” solution would not exist. That detection — identical information versus contradictory information — is the algebra underneath a singular linear system.

A formula with two symbols can be rearranged the same way. From \(s=ut+\tfrac{1}{2}at^{2}\) with known \(s\), \(u\), and \(a\), the unknown \(t\) is a quadratic in disguise: \(\tfrac{1}{2}a\,t^{2}+u\,t-s=0\). The quadratic formula applies with the coefficient of \(t^{2}\) nonzero, so \(a\neq 0\). A zero acceleration is the linear case \(t=s/u\) for \(u\neq 0\), not a quadratic with \(a=0\).

## Relative change and rational expressions

A change from \(80\) to \(100\) is \((100-80)/80=+0.25\). The reverse change, from \(100\) to \(80\), is \((80-100)/100=-0.20\). The two percentages differ because the reference value in the denominator differs. Reporting “a 25% swing” without naming the baseline mixes those two calculations.

On a restricted domain, \((x^{2}-4)/(x-2)=x+2\) only for \(x\neq 2\). At \(x=5\), \((25-4)/3=7\) and \(5+2=7\). At \(x=2\) the left side is undefined, even though the simplified line equals \(4\). Cancelling the factor and then substituting \(x=2\) answers a different function. The same pattern appears in sensitivity formulas that divide by a measured zero: simplify the symbol, then put the operating point back into the original expression.

Percent equations are linear once they are written as counts. “\(8\) out of \(10\)” is the ratio \(0.8\). Algebra will solve \(0.8n=8\) to get \(n=10\). It will not turn that ratio into a long-run probability; that reading is a statistical claim about the sampling process.

## Failure modes

- **Hidden division by zero.** Cancelling \(x-2\) from a rational equation deletes the candidate \(x=2\). Substitute survivors into the original expression and watch the denominator.
- **Extraneous roots from squaring.** Starting from \(\sqrt{x+3}=x-1\) and squaring produces a quadratic that may contain a root that makes \(x-1\) negative. The square-root symbol denotes a nonnegative value, so any root with \(x-1<0\) is not a solution of the line you started with.
- **Domain of the logarithm.** \(\ln(x-5)\) is undefined for \(x\le 5\) in the reals. A solver that returns \(x=4\) has left the domain even if later algebra looks clean.
- **Integer binomial used as a general power.** \((1.01)^{2.5}\) is not a three-term binomial expansion.
- **Geometric off-by-one.** Summing through \(r^{n}\) when the formula stops at \(r^{n-1}\) adds one extra term. Write the first index and the last index before using the closed form.
- **Pythagorean on the wrong angle.** If the given angle is \(60^{\circ}\) rather than \(90^{\circ}\), \(a^{2}+b^{2}\) is not the square of the opposite side.
- **Units stripped too early.** \(100/4=25\) is \(25\,\Omega\) only because watts and amperes were consistent with \(P=I^{2}R\) in SI. The algebra does not restore a unit you dropped.
- **Mean treated as a variance.** The attached mean formula divides by \(n\), not by \(n-1\). Using it as a sample variance answers a different question.

## Limits and links

Algebra checks structure. It does not choose which physical terms belong in the model, and it does not assign uncertainty to a measured coefficient. Every root still has to be substituted back, and every logarithm still has to sit on a positive argument.

Continue to [Functions and graphs](topic.html?id=functions-graphs) for notation and plots, [Trigonometry](topic.html?id=trigonometry) for the right-triangle relations that sit next to the Pythagorean constraint, and [Complex numbers](topic.html?id=complex-numbers) for the case \(\Delta<0\). [SI units and dimensions](topic.html?id=si-units) is where a rearranged symbol regains its unit. [Matrix algebra](topic.html?id=linear-algebra) is the same discipline for several unknowns at once. The sample-mean formula is interpreted in [Probability and statistics](topic.html?id=probability-statistics).
