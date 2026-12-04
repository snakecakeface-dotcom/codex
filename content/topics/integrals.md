---
id: integrals
title: Integrals (integration)
domain: Mathematics
status: outline
path: articles/integrals.html
blurb: 'Accumulation: area, mass, energy, and mean values.'
tags:
- calculus
methodologies:
- calculus-foundations
requires:
- derivatives
equations:
- eq.math.fundamental_theorem_calculus
- eq.math.definite_integral
- eq.math.average_value
- eq.coding.trapezoid_rule
- eq.math.integration_by_parts
- eq.math.partial_fractions_idea
sources:
- title: OpenStax — Calculus Vol. 1 (integration)
  url: https://openstax.org/details/books/calculus-volume-1
  note: Integration chapters
- title: MIT OCW — 18.01SC
  url: https://ocw.mit.edu/courses/18-01sc-single-variable-calculus-fall-2010/
  note: Integration unit
- title: Wikipedia — Integral
  url: https://en.wikipedia.org/wiki/Integral
  note: Survey
---

# Integrals (integration)

An integral accumulates a density. This article answers: how a definite integral is evaluated from an antiderivative; how that result differs from the average value of the same function; when integration by parts or a partial-fraction split is the hand method that applies; what the trapezoidal rule computes from samples; and which hypotheses fail for a jump, a singularity, or a non-polynomial curve you only sampled coarsely.

Distance is the integral of speed when speed does not change sign. Mass is the integral of density. Energy delivered by a constant voltage is voltage times the integral of current. The integral returns the accumulation. It does not return the peak, and it does not return the value at the right endpoint.

## Antiderivatives and the evaluation formula

If $F'=f$ on $[a,b]$, the definite-integral record says

$$
\int_{a}^{b}f(x)\,dx=F(b)-F(a)
$$

[eq.math.definite_integral]. The fundamental theorem record is the same evaluation, with the sufficient condition that $f$ is continuous on $[a,b]$ written as the assumption, and with $F'=f$ in the latex:

$$
\int_a^b f(x)\,dx = F(b)-F(a)\quad (F'=f)
$$

[eq.math.fundamental_theorem_calculus]. These are two records of one evaluation identity. Continuity of $f$ is a sufficient condition on the fundamental-theorem record; weaker hypotheses exist and are not what the record states. The definite-integral record assumes $F'=f$ on the interval. Neither record claims that every antiderivative you guess from a table is valid at a singularity inside $[a,b]$.

The constant of integration cancels in $F(b)-F(a)$. Adding $17$ to $F$ does not change a definite integral. It does change an indefinite integral, which is a family of antiderivatives, not a number.

**Polynomial check.** $\int_0^2 x\,dx$. An antiderivative is $F(x)=x^{2}/2$, and $F'(x)=x$. Then $F(2)-F(0)=2$. The same integral is the area of a triangle of base $2$ and height $2$, which is also $2$. $\int_0^1 x^{2}\,dx=1/3$, because $F(x)=x^{3}/3$, $F(1)-F(0)=1/3$.

Signed area matters. $\int_0^{2\pi}\sin x\,dx=(-\cos x)$ from $0$ to $2\pi$ equals $(-1)-(-1)=0$. The positive and negative lobes cancel. If the engineering quantity is a flow that can reverse, the integral is net flow. If the quantity is a total variation or a total fuel used, you need $\int |\sin x|\,dx$ or a different model, and that is not the same number. On $[0,\pi]$, $\int\sin x\,dx=2$.

## Average value

$$
f_{\mathrm{avg}}=\frac{1}{b-a}\int_{a}^{b}f(x)\,dx
$$

for integrable $f$, with $b\neq a$ [eq.math.average_value]. The average is the integral divided by the length of the interval. For $f(x)=x$ on $[0,2]$, the integral is $2$ and the average is $2/2=1$, which is the midpoint value of a linear function and not the value at the right endpoint. Reporting $f(b)$ as the “average” is a different functional.

A mean over time uses the time interval in the denominator, in the same unit as $dx$. An integral of power over seconds is energy. Dividing that energy by the duration returns average power. Dividing by the number of samples instead of by the duration is correct only when the samples are uniformly spaced and you have already built a quadrature that represents the integral. The average-value formula itself integrates the function, then divides by $b-a$.

RMS is not this average. The root-mean-square of a current is the square root of the average of the square. For $\sin x$ on $[0,\pi]$, the ordinary average of $\sin x$ is $2/\pi\approx 0.637$, while the average of $\sin^{2} x$ is $1/2$ and the RMS is $1/\sqrt{2}\approx 0.707$. The attached average-value record is the first of those three numbers when $f=\sin$. Using $0.637$ as an RMS understates heating, which follows the square.

## Integration by parts

$$
\int u\,dv=uv-\int v\,du
$$

under a sufficient-smoothness assumption [eq.math.integration_by_parts]. The identity is the product rule read backwards: $(uv)'=u'v+uv'$ integrated on both sides. Choose $u$ so that $du$ gets simpler, and $dv$ so that $v$ is an antiderivative you know.

For $\int x e^{x}\,dx$, take $u=x$, $dv=e^{x}\,dx$, so $du=dx$ and $v=e^{x}$. Then $xe^{x}-\int e^{x}\,dx=e^{x}(x-1)+C$. On $[0,1]$ the definite integral is $\big[e^{x}(x-1)\big]_0^1=(0)- (1\cdot(-1))=1$. A rough rectangle check: $x e^{x}$ runs from $0$ to $e\approx 2.718$, and a trapezoid on the single panel is $(1/2)(0+e)\approx 1.359$, which is above $1$ because the function is convex ($f''=e^{x}(x+2)>0$ on $[0,1]$). The trapezoid is not the exact integral; it is a bound-shaped estimate. The parts result $1$ is the exact value under the smoothness that $x e^{x}$ has on $[0,1]$.

Parts fails to help when the new integral is worse than the old one. It also fails to apply across a point where $u$ or $v$ is not differentiable enough for the identity you used. A definite form needs the boundary term $uv$ evaluated at both ends; dropping the lower limit is a sign error of that term.

## Partial fractions, with a narrow hypothesis

$$
\frac{P(x)}{Q(x)}=\sum_i\frac{A_i}{x-r_i}
$$

for a proper rational function whose denominator splits into distinct linear factors [eq.math.partial_fractions_idea]. Proper means the degree of $P$ is less than the degree of $Q$. Distinct linear factors means no repeated root and no irreducible quadratic factor left in $Q$. The record does not cover repeated roots, which need terms $A/(x-r)+B/(x-r)^{2}$, and it does not cover a factor $x^{2}+1$, which needs a linear numerator $Bx+C$.

For $1/((x-1)(x-2))$, set $A/(x-1)+B/(x-2)$. Then $A(x-2)+B(x-1)=1$. At $x=1$, $A(-1)=1$, so $A=-1$. At $x=2$, $B(1)=1$, so $B=1$. Thus

$$
\frac{1}{(x-1)(x-2)}=\frac{-1}{x-1}+\frac{1}{x-2}
$$

on the domain $x\neq 1$, $x\neq 2$. Check at $x=0$: left side is $1/2$; right side is $-1/(-1)+1/(-2)=1-1/2=1/2$. Each term now has an antiderivative $\ln|x-r|$. On an interval that avoids the poles, for example $[3,4]$,

$$
\int_3^4\left(\frac{-1}{x-1}+\frac{1}{x-2}\right)dx=\big[-\ln|x-1|+\ln|x-2|\big]_3^4
$$

$=(-\ln 3+\ln 2)-(-\ln 2+\ln 1)=\ln 2-\ln 3+\ln 2=\ln(4/3)$. Numerically $\ln(4/3)\approx 0.2877$. The integral through $x=1$ or $x=2$ is not this calculation: the hypotheses fail because the integrand is unbounded at the poles, and the fundamental theorem’s continuity assumption on $f$ is false on any interval that contains a pole.

## Trapezoidal rule

$$
\int_a^b f\approx\frac{h}{2}\big(f(a)+2\sum f(x_i)+f(b)\big)
$$

on uniform panels [eq.coding.trapezoid_rule]. The sum is over the interior nodes. One panel has no interior node: $(h/2)(f(a)+f(b))$ with $h=b-a$. The rule is exact for linear $f$ on uniform panels, because the trapezoid and the graph coincide. It is not exact for a curve. The record assumes uniform panels; a variable-width trapezoid is a different formula (average the two heights, multiply by that panel’s width, and sum).

For $f(x)=x$ on $[0,2]$, one panel gives $(2/2)(0+2)=2$, matching the exact integral. For $f(x)=x^{2}$ on $[0,1]$, one panel gives $(1/2)(0+1)=0.5$. Two uniform panels, $h=0.5$, interior value $f(0.5)=0.25$: $(0.5/2)(0+2\cdot 0.25+1)=0.25\cdot 1.5=0.375$. The exact integral is $1/3\approx 0.3333$. The two-panel error is $0.375-0.3333\approx 0.0417$. Doubling the panel count again is a numerical-methods question (Richardson extrapolation lives there). Here the point is smaller: the trapezoid answer $0.375$ is not $1/3$, and the gap is the curvature the rule cannot see.

## Orders of magnitude

| Accumulation | Scale | Basis |
|---|---|---|
| $\int_0^2 x\,dx$ | $2$ | Antiderivative $x^{2}/2$, or triangle area |
| Average of $x$ on $[0,2]$ | $1$ | Integral $2$ divided by length $2$ |
| $\int_0^\pi \sin x\,dx$ | $2$ | $-\cos\pi-(-\cos 0)$ |
| Average of $\sin x$ on $[0,\pi]$ | $2/\pi\approx 0.637$ | Divide by the length $\pi$ |
| RMS of $\sin x$ on a half period where the mean of the square is $1/2$ | $1/\sqrt{2}\approx 0.707$ | Square, average, then square root; not the attached plain average |
| Trapezoid of $x^{2}$ on $[0,1]$, two panels | $0.375$ versus exact $1/3$ | Uniform-panel formula, $h=0.5$ |
| $\int_0^1 x e^{x}\,dx$ | $1$ | Parts, boundary term $e^{x}(x-1)$ |

An integral of a density in $\mathrm{kg/m}$ over a length in $\mathrm{m}$ is a mass in $\mathrm{kg}$. Dividing by the length returns $\mathrm{kg/m}$, the average density, not a mass. Unit balance after the integral is the check that $b-a$ was in the same unit as the integration variable.

## Forms, when they apply, and common mistakes

| Form | When it applies | Common mistake |
|---|---|---|
| $\int_a^b f=F(b)-F(a)$ with $F'=f$ | Antiderivative valid on the whole interval | Using an antiderivative that blows up inside $[a,b]$ |
| FTC with continuous $f$ | $f$ continuous on $[a,b]$; sufficient condition on that record | Integrating across a discontinuity or a pole as if $f$ were continuous |
| Average $1/(b-a)\int f$ | Integrable $f$, $b\neq a$ | Dividing by the sample count instead of by $b-a$; quoting the right endpoint |
| Integration by parts | Sufficient smoothness | Dropping the lower-limit boundary term |
| Partial fractions as written | Proper rational; distinct linear factors | Repeated roots or a quadratic factor forced into $A/(x-r)$ only |
| $\ln\|x-r\|$ after that split | Interval that avoids every pole | Integrating through $x=r$ |
| Trapezoidal rule | Uniform panels | Calling the result exact on a curve; mixing panel widths inside the uniform formula |
| Signed integral | The integrand’s sign is meaningful (net flow) | Using it as a total of a positive quantity when the signal reverses |

## **Checkable example**

Compute the integral and the average of $f(x)=x$ on $[0,2]$, then compare a curved integral with the trapezoid.

1. $F(x)=x^{2}/2$ satisfies $F'=x$. $F(2)-F(0)=2-0=2$. So $\int_0^2 x\,dx=2$.
2. Average: $1/(2-0)\cdot 2=1$. The endpoint value $f(2)=2$ is twice the average. The midpoint value $f(1)=1$ matches the average because $f$ is linear.
3. $\int_0^1 x^{2}\,dx=1/3\approx 0.333333$.
4. One-panel trapezoid on $[0,1]$: $(1/2)(0+1)=0.5$. Error $0.5-1/3=1/6\approx 0.1667$.
5. Two uniform panels: $(0.5/2)\big(0+2\cdot 0.25+1\big)=0.375$. Error $0.375-1/3=1/24\approx 0.04167$.
6. Parts check on a different integrand, $\int_0^1 x e^{x}\,dx=1$, from $e^{x}(x-1)$ evaluated at the ends: $0-(-1)=1$.
7. Partial-fraction check at a point, not through a pole: $1/((0-1)(0-2))=1/2$ and $-1/(0-1)+1/(0-2)=1/2$.

The linear integral, the average, and both trapezoids are four different numbers ($2$, $1$, $0.5$, $0.375$). Only the first two are exact statements about $\int_0^2 x\,dx$ and its average. The trapezoid numbers are exact for $x^{2}$ only in the limit of vanishing panel width, which these two panel counts have not reached.

## Failure modes

- **Antiderivative across a pole.** $\int_{-1}^{1} x^{-2}\,dx$ is not $\big[-1/x\big]_{-1}^{1}=-1-1=-2$. The integrand is unbounded at $0$ and positive. The fundamental theorem’s continuity hypothesis does not hold.
- **Signed area reported as a total.** $\int_0^{2\pi}\sin x\,dx=0$ is net area. It is not the integral of $|\sin x|$, which equals $4$ on that interval.
- **Average versus RMS.** Heating and AC power depend on the average of a square. The attached average of $f$ is smaller than the RMS for a sine.
- **Parts boundary term.** Forgetting $uv$ at the lower limit flips the sign of that contribution. In the $x e^{x}$ example the entire answer $1$ comes from the lower limit.
- **Partial fractions on an improper fraction.** If the degree of $P$ is at least the degree of $Q$, divide first. The displayed sum of simple poles assumes a proper fraction.
- **Repeated factors.** $1/(x-1)^{2}$ is already a partial-fraction term. Writing it as $A/(x-1)$ cannot match.
- **Nonuniform panels inside the uniform formula.** A log-spaced grid does not have one $h$. The record’s formula does not apply until you sum panel by panel with each panel’s width.
- **Units of the average.** Dividing a metre-second integral of speed by a sample count returns a nonsense unit. Divide by elapsed time.

## Limits and links

The evaluation identity needs an antiderivative that really differentiates back to $f$ on the interval you named, and the fundamental-theorem record adds continuity of $f$ as a sufficient condition. The average divides that integral by the length. Parts and partial fractions are hand methods with smoothness and factoring hypotheses. The trapezoidal rule replaces the integral by a weighted sum on uniform panels and is exact for straight pieces, not for general curves.

Prerequisite: [Derivatives](topic.html?id=derivatives). Several integrals at once are [Multivariable calculus](topic.html?id=multivariable-calculus). Using the integral as a projection coefficient is [Fourier series](topic.html?id=fourier-series). Quadrature error, step size, and extrapolation are [Numerical methods](topic.html?id=numerical-methods). A time accumulation that you differentiate again to get a rate equation is [Ordinary differential equations](topic.html?id=ordinary-differential-equations).
