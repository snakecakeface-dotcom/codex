---
id: derivatives
title: Derivatives (differentiation)
domain: Mathematics
status: outline
path: articles/derivatives.html
blurb: 'Rates of change: velocity, sensitivity, linearization.'
tags:
- calculus
methodologies:
- calculus-foundations
requires:
- limits-continuity
equations:
- eq.math.derivative_limit
- eq.math.central_difference
- eq.math.chain_rule
- eq.math.product_rule
- eq.math.taylor_first
- eq.math.lhopital
- eq.comp.finite_difference_1st
- eq.math.taylor_second
- eq.math.taylor_remainder
notebooks:
- math-derivatives-demo
sources:
- title: OpenStax — Calculus Vol. 1 (derivatives)
  url: https://openstax.org/details/books/calculus-volume-1
  note: Differentiation chapters
- title: MIT OCW — 18.01SC
  url: https://ocw.mit.edu/courses/18-01sc-single-variable-calculus-fall-2010/
  note: Derivatives unit
- title: Wikipedia — Derivative
  url: https://en.wikipedia.org/wiki/Derivative
  note: Definitions + refs
---

# Derivatives (differentiation)

The derivative is the instantaneous rate of change of a function. This article answers: how that rate is defined as a limit; how the product rule and chain rule compute it for formulas you can differentiate by hand; what a first- and second-order Taylor polynomial commits you to near a point; how forward and central differences approximate the same rate from samples; where L’Hôpital’s rule borrows derivatives to evaluate a limit; and how large the remainder can be when the linear picture is all you kept.

Velocity is a derivative of position. Sensitivity of a calculated output to an input is a derivative. A linearization used inside a controller or a Newton solve is a first-order Taylor polynomial. All three are the same operation with different names and units.

## Definition as a limit

$$
f'(x) = \lim_{\Delta x \to 0} \frac{f(x+\Delta x)-f(x)}{\Delta x}
$$

when $f$ is defined in a neighborhood of $x$, with one-sided limits at an endpoint [eq.math.derivative_limit]. The difference quotient is the secant slope over a step $\Delta x$. The derivative is the limit of those slopes. Units of $f'$ are units of $f$ per unit of $x$. If $x$ is time in seconds and $f$ is metres, $f'$ is metres per second.

For $f(x)=x^{2}$ at $x=3$, the quotient is $((3+\Delta x)^{2}-9)/\Delta x=6+\Delta x$ for $\Delta x\neq 0$. The limit as $\Delta x\to 0$ is $6$. The derivative function is $f'(x)=2x$, and $2\cdot 3=6$.

If the limit does not exist, the derivative does not exist. Absolute value at $0$ has a right-hand quotient $1$ and a left-hand quotient $-1$. There is no two-sided derivative at the corner. A device with a hard stop, a relay, or a saturation corner needs one-sided derivatives on each piece, not a single $f'$ at the corner.

Standard derivatives used below, each of which can be proved from the limit: $d(x^{n})/dx=nx^{n-1}$ for integer $n$; $d(\sin x)/dx=\cos x$ and $d(\cos x)/dx=-\sin x$ with $x$ in radians; $d(e^{x})/dx=e^{x}$. The radian hypothesis is the same one trigonometry imposes on Euler’s formula. Differentiating $\sin(x^{\circ})$ without converting the mode produces a missing factor of $\pi/180$.

## Product rule and chain rule

$$
(uv)'=u'v+uv'
$$

when $u$ and $v$ are differentiable [eq.math.product_rule]. For $u=x$ and $v=x$, $(x\cdot x)'=1\cdot x+x\cdot 1=2x$, which matches $(x^{2})'$. For a product of a growing amplitude and an oscillation, both terms survive. Dropping $u'v$ is the mistake when the amplitude is “slowly varying” only by hope. If $u=t$ and $v=\sin t$, with $t$ in the unit of the derivative (radians if $\sin$ is the calculus sine), then $(t\sin t)'=\sin t+t\cos t$. At $t=0$ the derivative is $0$. At $t=\pi/2$ it is $1+0=1$.

$$
(f\circ g)'(x)=f'(g(x))\,g'(x)
$$

when the composition is differentiable [eq.math.chain_rule]. The outer derivative is evaluated at $g(x)$, not at $x$. For $f(u)=u^{2}$ and $g(x)=3x+1$, $f'(u)=2u$ and $g'(x)=3$, so the derivative is $2(3x+1)\cdot 3=6(3x+1)$. At $x=1$, $g(1)=4$ and the derivative is $6\cdot 4=24$. The expanded function $(3x+1)^{2}$ has derivative $2(3x+1)\cdot 3=24$ at $x=1$ as well.

The chain rule is how unit conversions enter a sensitivity. If a calibration is $y=f(u)$ and $u=g(x)$, the sensitivity of $y$ to $x$ multiplies the two gains. A gain quoted “per volt” times a gain quoted “volts per count” yields “per count” only if the intermediate unit really is volts on both sides.

## Taylor polynomials and the remainder

Near a point $a$ where $f$ is differentiable,

$$
f(x)\approx f(a)+f'(a)(x-a)
$$

[eq.math.taylor_first]. This is the tangent-line approximation. The error is zero at $x=a$ and typically grows like $(x-a)^{2}$ when $f''$ exists. For $f(x)=e^{x}$, $a=0$, $x=0.1$: the linear approximation is $1+0.1=1.1$. The true value $e^{0.1}\approx 1.105171$. The absolute error is about $0.00517$, which is $0.5\%$ of the function value and about $5\%$ of the increment $0.1$. Basis: $e^{0.1}$ from the series $1+0.1+0.005+0.0001666+\cdots$.

If $f$ is twice differentiable near $a$,

$$
f(x)\approx f(a)+f'(a)(x-a)+\tfrac{1}{2}f''(a)(x-a)^{2}
$$

[eq.math.taylor_second]. For the same exponential, $f''(0)=1$, so the quadratic approximation is $1+0.1+0.5(0.01)=1.105$. The remaining gap to $e^{0.1}$ is about $1.7\times 10^{-4}$.

The Lagrange remainder after the degree-$n$ Taylor polynomial is

$$
R_n(x)=\frac{f^{(n+1)}(\xi)}{(n+1)!}(x-a)^{n+1}
$$

for some $\xi$ between $a$ and $x$, when $f$ is smooth enough for that derivative to exist on the interval [eq.math.taylor_remainder]. For $n=1$, $R_1(x)=f''(\xi)(x-a)^{2}/2$. On $e^{x}$ from $0$ to $0.1$, $f''(\xi)=e^{\xi}$ lies between $1$ and $e^{0.1}\approx 1.10517$, so the remainder lies between $0.005$ and about $0.005526$. The actual linear-approximation error $0.005171$ sits inside that interval. The remainder formula does not tell you $\xi$; it tells you a bound once you bound the derivative. Quoting the approximation without a bound is a modeling choice, not a theorem.

For $f(x)=x^{2}$ the third derivative is identically zero, so the second-order Taylor polynomial at any $a$ is exact everywhere. That is why the quadratic check below comes out exact, and why the same exactness must not be expected for $e^{x}$, $\sin x$, or a measured calibration curve.

## Differences that code actually computes

Samples do not contain the limit. Two standard replacements, with their truncation statements:

$$
f'(x)\approx\frac{f(x+h)-f(x)}{h}
$$

is the forward difference, assuming a smooth $f$, with truncation error of order $h$ [eq.comp.finite_difference_1st].

$$
f'(x)\approx\frac{f(x+h)-f(x-h)}{2h}
$$

is the central difference, assuming a smooth $f$, with truncation error of order $h^{2}$ [eq.math.central_difference]. The central formula is a neighbor of the definition in the sense that it is not the limit; it is a particular secant that cancels the even-powered leading error when $f$ is smooth. It needs samples on both sides of $x$. At the first sample of a log you only have the forward form, unless you change the experiment.

For $f(x)=x^{2}$ at $x=3$ and $h=0.1$: forward difference $(3.1^{2}-3^{2})/0.1=(9.61-9)/0.1=6.1$, error $0.1$, which matches the order-$h$ term (the exact quotient was $6+h$). Central difference $(9.61-8.41)/0.2=1.2/0.2=6$, error $0$. The error is zero because $f'''=0$, so the $O(h^{2})$ term, which involves $f'''$, vanishes. For $e^{x}$ at $0$ with $h=0.1$, the central difference is $(e^{0.1}-e^{-0.1})/0.2\approx (1.1051709-0.9048374)/0.2=1.001667$, against $f'(0)=1$. The error is about $1.7\times 10^{-3}$, consistent with an $h^{2}/6$ leading term for this function (basis: Taylor expansion of the central quotient).

**Roundoff versus truncation.** In double precision a function value of order $1$ carries an absolute error on the order of $10^{-16}$. A forward difference divides a difference of two such values by $h$, so the roundoff piece is on the order of $10^{-16}/h$. Truncation is on the order of $h$ times a second derivative of modest size. Those two contributions cross near $h\sim 10^{-8}$ for a forward difference, and near $h\sim 10^{-5}$ to $10^{-6}$ for a central difference whose truncation is $O(h^{2})$ and whose roundoff is $O(10^{-16}/h)$. Basis: equate $h$ with $10^{-16}/h$ for the forward balance, and $h^{2}$ with $10^{-16}/h$ for the central balance, assuming derivatives of order $1$. Taking $h=10^{-12}$ on a central difference does not buy twelve correct digits. It mostly divides noise by a tiny number.

## L’Hôpital uses derivatives; it is not a derivative

$$
\lim\frac{f}{g}=\lim\frac{f'}{g'}
$$

when the conditions of the theorem are satisfied [eq.math.lhopital]. This record is a neighbor of differentiation: it evaluates a limit of a quotient, and the derivatives are tools inside that theorem. It does not define $f'$. The conditions are the indeterminate form $0/0$ or $\infty/\infty$ and the existence of the limit of the ratio of derivatives, along with the rest of the theorem’s hypotheses (differentiability near the point, $g'\neq 0$ nearby). $\lim_{x\to 0}\sin x/x=1$ is the textbook case, already checked numerically under limits and continuity. Using the rule on $(x+1)/x$ as $x\to 0$ is still illegal here: the form is not indeterminate, and the derivatives’ ratio tends to $1$ while the original expression does not.

## What the number means in a design

If $y=x^{2}$ and the operating point is $x=10$, then $y'=20$. A change $\Delta x=0.1$ (one percent of $x$) changes $y$ by about $20\cdot 0.1=2$, which is one percent of $y=100$ times two, i.e. a two percent change in $y$. The linearization says relative errors double. The exact change is $10.1^{2}-100=2.01$, so the linearization missed $0.01$, which is the $\tfrac{1}{2}f''(\Delta x)^{2}=0.01$ term with $f''=2$. For a one-percent input disturbance at this operating point, quoting the sensitivity $2$ (relative) is honest to about half a percent of the output change. For a $50\%$ input disturbance the missed quadratic piece is $\tfrac{1}{2}\cdot 2\cdot 5^{2}=25$ on a linear prediction of $20\cdot 5=100$, and $y$ actually changes from $100$ to $225$, a change of $125$. The linear map is the wrong model at that amplitude.

## Forms, when they apply, and common mistakes

| Form | When it applies | Common mistake |
|---|---|---|
| Limit definition of $f'$ | $f$ defined in a neighborhood; one-sided at an endpoint | Averaging left and right secants across a corner and calling that $f'$ |
| Power, sine, exponential rules | Interior point; radians for sine and cosine | Degree mode; differentiating $x^{n}$ to $x^{n-1}$ and dropping $n$ |
| Product rule $(uv)'=u'v+uv'$ | Differentiable $u$ and $v$ | Keeping only one term |
| Chain rule $f'(g(x))g'(x)$ | Differentiable composition | Evaluating $f'$ at $x$ instead of at $g(x)$ |
| First-order Taylor | Differentiable near $a$ | Using it far from $a$ with no remainder bound |
| Second-order Taylor | Twice differentiable near $a$ | Expecting exactness for a non-polynomial |
| Lagrange remainder | $f$ smooth enough that $f^{(n+1)}$ exists between $a$ and $x$ | Treating $\xi$ as $a$, or ignoring the $(n+1)!$ |
| Forward difference | Smooth $f$; truncation $O(h)$ | Using it as exact; taking $h$ so small that roundoff dominates |
| Central difference | Smooth $f$; samples on both sides; truncation $O(h^{2})$ | Using it at the first or last sample without a one-sided formula |
| L’Hôpital | Indeterminate $0/0$ or $\infty/\infty$ and the theorem’s conditions | Reading the rule as a derivative identity |

## **Checkable example**

Let $f(x)=x^{2}$, $a=3$, $h=0.1$. The exact derivative is $f'(3)=6$.

1. Difference quotient: $(f(3+h)-f(3))/h=6+h=6.1$. The limit definition’s quotient at this finite $h$ is $6.1$, not $6$. The limit is the value after $h\to 0$.
2. Forward difference at the same $h$: $(9.61-9)/0.1=6.1$. Truncation of order $h$ accounts for the entire $0.1$ error on this polynomial.
3. Central difference: $(f(3.1)-f(2.9))/(2h)=(9.61-8.41)/0.2=6$. Error $0$ because $f'''\equiv 0$.
4. First-order Taylor at $a=3$ for the value at $3.1$: $9+6\cdot 0.1=9.6$. The true value is $9.61$.
5. Second-order Taylor: $9+6\cdot 0.1+\tfrac{1}{2}\cdot 2\cdot(0.1)^{2}=9.6+0.01=9.61$, which matches $f(3.1)$ exactly.
6. Remainder after the linear polynomial, $n=1$: $R_1=f''(\xi)(0.1)^{2}/2$. Here $f''=2$ constantly, so $R_1=0.01$, and $9.6+0.01=9.61$. The $\xi$ ambiguity collapses because the second derivative does not depend on $\xi$.

Product-rule spot check on the same function: $x\cdot x$ differentiates to $2x$, and at $x=3$ the derivative is $6$, matching step 1’s limit. Chain-rule spot check: $f(x)=(3x)^{2}$ has outer derivative $2u$ at $u=9$ equal to $18$, times inner derivative $3$, giving $54$. Directly, $9x^{2}$ has derivative $18x=54$ at $x=3$.

## Failure modes

- **Corner.** No two-sided derivative of $|x|$ at $0$. A finite-difference code will return a number that depends on $h$ and on whether the stencil is one-sided or straddling, and that number is not $f'(0)$.
- **Degree mode.** $d(\sin x)/dx=\cos x$ is false if $x$ is in degrees. At $30^{\circ}$ the calculus derivative with respect to radians, converted per degree, carries a factor $\pi/180\approx 0.0175$.
- **Linearization far from the point.** The $x^{2}$ example at $x=10$ with $\Delta x=5$ predicts $\Delta y=100$ and the true change is $125$.
- **Forward difference with tiny $h$.** Truncation falls and roundoff rises. For double precision and $O(1)$ derivatives, $h$ near $10^{-8}$ is the forward-difference balance stated above, not $10^{-16}$.
- **Central difference at an endpoint.** $f(x-h)$ does not exist in the data. Inventing it by clamping to $f(x)$ biases the slope toward zero.
- **Product rule with a discontinuous factor.** Differentiability of both factors is the hypothesis. A step times a smooth function is not differentiable at the step.
- **Remainder ignored on an exponential.** The linear model of $e^{x}$ at $0$ is already $0.005$ high in error at $x=0.1$, about half a percent of the value.
- **L’Hôpital mistaken for the definition.** The definition divides a difference of $f$ by $\Delta x$. L’Hôpital differentiates the numerator and denominator of an indeterminate limit. They answer different questions.

## Limits and links

The derivative is a limit of secant slopes, with units, and it exists only where that limit exists. Taylor polynomials add smoothness hypotheses and a remainder that still contains an unknown intermediate point until you bound it. Forward and central differences are truncated versions of the same idea; their error orders are $O(h)$ and $O(h^{2})$ only while $f$ is smooth and $h$ is not so small that roundoff leads. L’Hôpital’s rule is a theorem about limits that happens to call derivatives.

Prerequisite: [Limits and continuity](topic.html?id=limits-continuity). Accumulation of a rate is [Integrals](topic.html?id=integrals). Difference formulas in solvers are [Numerical methods](topic.html?id=numerical-methods). Several independent variables are [Multivariable calculus](topic.html?id=multivariable-calculus). Rates that become state equations are [Ordinary differential equations](topic.html?id=ordinary-differential-equations).
