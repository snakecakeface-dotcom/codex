---
id: limits-continuity
title: Limits and continuity
domain: Mathematics
status: outline
path: articles/limits-continuity.html
blurb: Gateway ideas before derivatives and integrals.
tags:
- calculus
methodologies:
- calculus-foundations
- conservation-laws
requires:
- functions-graphs
sources:
- title: OpenStax — Calculus Vol. 1
  url: https://openstax.org/details/books/calculus-volume-1
  note: Ch. on limits
- title: MIT OCW — Single Variable Calculus
  url: https://ocw.mit.edu/courses/18-01sc-single-variable-calculus-fall-2010/
  note: Lecture videos + notes
- title: Khan Academy — Limits
  url: https://www.khanacademy.org/math/calculus-1/cs1-limits-and-continuity
  note: Practice
equations:
- eq.math.limit_definition
- eq.math.continuity_point
- eq.math.squeeze_idea
- eq.math.lhopital
---

# Limits and continuity

A limit is the number a function approaches as the input approaches a point. Continuity is the extra statement that the function’s value there equals that number. This article answers: how to evaluate ordinary limits by algebra; when a hole, a jump, or a blow-up is which failure; how the squeeze idea traps a noisy expression; when L’Hôpital’s rule applies to a $0/0$ or $\infty/\infty$ form; and what a continuous model is refusing to represent at a switch, a shock, or a sensor dropout.

Derivatives are limits of difference quotients. Integrals are limits of sums. If the limit does not exist, those later constructions do not start.

## The limit statement

$$
\lim_{x\to a}f(x)=L
$$

means $f(x)$ approaches $L$ as $x$ approaches $a$, in the standard real-analysis setting [eq.math.limit_definition]. The record does not require $f(a)$ to be defined. What it requires in the $\varepsilon$–$\delta$ reading behind that setting is: for every tolerance $\varepsilon>0$ on the output, some tolerance $\delta>0$ on the input forces $|f(x)-L|<\varepsilon$ whenever $x$ is within $\delta$ of $a$ and $x\neq a$. One-sided limits restrict that approach to $x>a$ or $x<a$. The two-sided limit exists only when both one-sided limits exist and are equal.

**Numeric picture.** Let $f(x)=2x+1$. As $x\to 4$, $L=9$. If the output tolerance is $\varepsilon=0.01$, then $|2x+1-9|=2|x-4|<0.01$ as soon as $|x-4|<0.005$. So $\delta=0.005$ works. The factor $2$ is the slope: a steeper function needs a tighter $\delta$ for the same $\varepsilon$. That is the whole content of the definition on a straight line, and it is why “approaches” can be checked with an explicit pair $(\varepsilon,\delta)$ instead of a gesture at the graph.

Algebra that does not change the function except at $x=a$ does not change the limit. $(x^{2}-4)/(x-2)=x+2$ for $x\neq 2$, so the limit as $x\to 2$ is $4$. The original expression is undefined at $x=2$. The limit is still $4$.

## Continuity at a point

$$
\lim_{x\to a}f(x)=f(a)
$$

is continuity at $a$, which requires $f$ to be defined at $a$ [eq.math.continuity_point]. Three things have to match: the function value, the left-hand approach, and the right-hand approach. Polynomials are continuous at every real $a$. Rational functions are continuous at every $a$ that is not a root of the denominator. A composition of continuous functions is continuous on the set where the composition is defined.

| Picture | Limit | $f(a)$ | Continuous at $a$? |
|---|---|---|---|
| Line $2x+1$ at $x=4$ | $9$ | $9$ | Yes |
| $(x^{2}-4)/(x-2)$ at $x=2$, left undefined | $4$ | undefined | No, until you define $f(2)=4$ |
| Same formula with $f(2)=0$ filled in by hand | $4$ | $0$ | No; the value was defined badly |
| Step: $0$ for $x<0$, $1$ for $x\ge 0$, at $0$ | does not exist (two-sided) | $1$ | No |
| $1/x$ at $0$ | does not exist (unbounded) | undefined | No |

Defining $f(2)=4$ in the removable case produces a continuous extension. Defining any other number produces a function that is defined and still discontinuous. A data system that writes $0$ into a dropout has often done the second thing: the logged value exists, and it is not the limit of the neighboring samples.

On a closed interval, a continuous function attains its maximum and minimum and hits every value between them. Those are existence facts used when you argue a root is present because $f$ changes sign, or that a peak temperature on a continuous model is attained. They do not survive a jump discontinuity. A step change in a command can skip every intermediate value; the intermediate-value argument does not apply across the step.

## Squeeze

$$
g(x)\le f(x)\le h(x)\Rightarrow\lim f=\lim g=\lim h
$$

when the limits of $g$ and $h$ exist and agree [eq.math.squeeze_idea]. The assumption on the record is exactly that agreement. The standard example is $-x^{2}\le x^{2}\sin(1/x)\le x^{2}$ for $x\neq 0$. As $x\to 0$, both $-x^{2}$ and $x^{2}$ approach $0$, so the middle expression approaches $0$ even though $\sin(1/x)$ oscillates and has no limit of its own.

**Numbers.** At $x=0.1$, the trap is $[-0.01,0.01]$. $\sin(1/0.1)=\sin(10\,\mathrm{rad})$. $10-3\pi\approx 10-9.424778=0.575222$, and $\sin(0.575222)\approx 0.5440$, so $x^{2}\sin(1/x)\approx 0.00544$, inside the trap. At $x=0.01$ the trap has shrunk to $[-10^{-4},10^{-4}]$. The oscillation is still violent; the amplitude is not. Reporting the oscillation as evidence that the limit fails confuses “does not settle to a sine” with “does not approach $0$”.

If the bounds do not share a limit, the implication does not fire. Bounds $0$ and $1$ trap a great many functions, some with limit $0$, some with limit $1$, some with no limit. Squeeze is not a substitute for evaluating the function when the bounds are lazy.

## L’Hôpital’s rule

$$
\lim\frac{f}{g}=\lim\frac{f'}{g'}
$$

when the conditions of the theorem are satisfied [eq.math.lhopital]. The record’s assumption is those conditions, not “any fraction of two functions.” The classical conditions used in calculus are: the limit of $f/g$ is an indeterminate form $0/0$ or $\infty/\infty$; $f'$ and $g'$ exist near $a$ (one-sided is enough for a one-sided limit); $g'\neq 0$ near $a$; and the limit of $f'/g'$ exists. Then the original limit exists and equals that value. Applying the rule to a form that is not indeterminate produces a wrong number. Applying it when the derivative limit fails to exist proves nothing, even if a different method finds the original limit.

**A legal use.** $\lim_{x\to 0}\sin x/x$ is $0/0$. Differentiating numerator and denominator gives $\lim_{x\to 0}\cos x/1=1$, so the limit is $1$. A direct check at $x=0.001$ radians: $\sin(0.001)\approx 0.000999999833333$, and the ratio is $\approx 0.999999833$. The gap from $1$ is about $1.7\times 10^{-7}$, consistent with the next term $-x^{2}/6$ in the sine series (basis: Taylor expansion of $\sin x$ about $0$).

**An illegal use.** $\lim_{x\to 0}(x+1)/x$ is not indeterminate; the expression blows up. Differentiating to get $\lim 1/1=1$ is false. The one-sided limits are $+\infty$ and $-\infty$.

**A legal use you can also do by algebra.** $\lim_{x\to 1}(x^{2}-1)/(x-1)$ is $0/0$. L’Hôpital gives $\lim_{x\to 1}2x/1=2$. Factoring gives $\lim_{x\to 1}(x+1)=2$. Prefer the algebra when the factor is visible. The rule is for forms where the algebra is stuck, not a replacement for cancelling a common factor.

Repeated application is allowed only while the new limit is still an indeterminate form of the same kind and the hypotheses hold at each step. Differentiating a quotient with the quotient rule is not what the theorem says. You differentiate $f$ and $g$ separately.

## One-sided limits, infinity, and asymptotes

A heater command that is $0$ for $t<0$ and $1$ for $t\ge 0$ has left-hand limit $0$ and right-hand limit $1$ at $t=0$. The two-sided limit does not exist. A model that assumes continuity in time cannot represent that switch without adding a boundary between two continuous pieces.

$1/x$ as $x\to 0^{+}$ grows without bound. Saying the limit is $+\infty$ is a description of that growth, not a claim that $\infty$ is a real number the function attains. Horizontal asymptotes are limits at infinity: $(2x+1)/(x+5)\to 2$ as $x\to\infty$, because dividing numerator and denominator by $x$ leaves $(2+1/x)/(1+5/x)$. At $x=1000$ the value is $2001/1005\approx 1.991$, already within about $0.5\%$ of $2$. Basis: the difference from $2$ is $(2x+1)/(x+5)-2=(-9)/(x+5)$, which at $x=1000$ is $-9/1005\approx -0.0090$.

A vertical asymptote is not a large sample you should average in. A sensor saturating at a rail is often a discontinuity or a clip, and the average of “rail” and “true” is neither.

## Orders of magnitude for “how close”

| Question | Scale | Basis |
|---|---|---|
| $\delta$ for $|2x+1-9|<0.01$ at $x\to 4$ | $0.005$ | Slope $2$; $\delta=\varepsilon/2$ |
| $\sin(0.001)/0.001$ versus $1$ | gap about $1.7\times 10^{-7}$ | Series term $x^{2}/6$ at $x=0.001$ |
| $(2x+1)/(x+5)$ at $x=1000$ versus $2$ | about $0.9\%$ low | Exact remainder $-9/(x+5)$ |
| Squeeze trap $x^{2}$ at $x=0.1$ | width $0.02$ | $\pm x^{2}$ |
| Jump of a unit step | height $1$ | Left and right limits differ by the step size, independent of how fine the time grid is |

Refining a sample period does not remove a jump. It locates the jump between two samples. Continuity is a property of the model, not a prize for a faster logger.

## Forms, when they apply, and common mistakes

| Form | When it applies | Common mistake |
|---|---|---|
| $\lim_{x\to a}f(x)=L$ | Standard real setting; two-sided unless marked | Requiring $f(a)=L$ as part of the limit |
| Continuity $\lim f=f(a)$ | $f$ defined at $a$ | Declaring continuity from a formula that was never evaluated at $a$ |
| Squeeze | $g\le f\le h$ and $\lim g=\lim h$ | Using bounds whose limits differ |
| L’Hôpital | $0/0$ or $\infty/\infty$, and the derivative limit exists, with the theorem’s other conditions | Differentiating a non-indeterminate quotient; using the quotient rule on $f/g$ |
| One-sided limits | Approach from one side | Averaging the left and right values and calling that the limit |
| Limit at infinity | The stated growth, after algebra | Plugging in a “very large number” in the wrong unit and calling it infinity |
| Removable hole | Limit exists; you may define $f(a)=L$ | Filling the hole with $0$ because the logger defaulted to zero |
| Sign-change root argument | Continuous on the interval | Using it across a step or a vertical asymptote |

## **Checkable example**

Evaluate $\lim_{x\to 1}(x^{2}-1)/(x-1)$ and decide continuity for two different definitions at $x=1$.

1. Direct substitution of the original expression gives $(1-1)/(1-1)$, the indeterminate form $0/0$. Substitution did not produce a number.
2. Algebra: $x^{2}-1=(x-1)(x+1)$, so for $x\neq 1$ the quotient equals $x+1$. The limit as $x\to 1$ is $2$.
3. L’Hôpital applies because the form is $0/0$ and the derivatives $2x$ and $1$ give $\lim_{x\to 1}2x=2$. Same result. The derivative of the denominator is $1\neq 0$.
4. Numeric check at $x=1.001$: numerator $1.001^{2}-1=0.002001$, denominator $0.001$, ratio $2.001$. The gap from $2$ equals the gap in $x$, as $x+1$ predicts.
5. If $f$ is left undefined at $x=1$, the limit is $2$ and $f$ is not continuous there, because continuity requires $f(1)$ to exist and equal the limit.
6. If $f(1)$ is defined to be $2$, then $\lim f=f(1)$ and this extension is continuous at $x=1$.
7. If a table writes $f(1)=0$, the limit is still $2$ and the function is discontinuous at $x=1$. The logged zero did not move the limit.

Squeeze add-on at a different point, so the hypotheses stay visible: $-x^{2}\le x^{2}\sin(1/x)\le x^{2}$ forces the middle limit $0$ as $x\to 0$, and at $x=0.1$ the middle value is about $0.00544$, between $-0.01$ and $0.01$.

## Failure modes

- **Two-sided limit across a step.** Left and right limits differ. Reporting their average is a new function, not the limit.
- **L’Hôpital on $(x+1)/x$ as $x\to 0$.** The form is not indeterminate. The differentiated limit $1$ is unrelated to the blow-up.
- **Quotient rule mistaken for L’Hôpital.** Differentiating $f/g$ as a single function answers a derivative question, not the limit of the ratio via the theorem’s separate derivatives.
- **Squeeze with loose bounds.** $ -1\le \sin x\le 1$ does not imply $\lim_{x\to 0}\sin x=0$ by squeeze, because the outer limits are $-1$ and $1$, which disagree. The sine limit is $0$ by other reasons.
- **$\delta$ in the wrong unit.** An $\varepsilon$ in kelvin and an $x$ in minutes still need the chain of units inside $|f(x)-L|$. A dimensionless $\delta$ copied from a textbook example is not a time tolerance.
- **Filling dropouts with zero.** That defines a function value. It creates a discontinuity if the neighboring limit is anything else, and it biases averages.
- **Infinite limit treated as a large finite alarm setpoint.** $1/x$ exceeds every setpoint as $x\to 0^{+}$. The setpoint is a decision threshold, not the limit.
- **Continuity of the model versus continuity of the plant.** A switched power supply is often modeled as continuous between switches and discontinuous at the switching instants. One theorem does not cover both pieces unless you say which piece you are on.

## Limits and links

A limit can exist when the function value does not. Continuity is the match between them. L’Hôpital’s rule moves a limit only for the indeterminate forms in its hypothesis, and only when the limit of the ratio of derivatives exists. Squeeze needs the outer limits to agree. None of these statements invent a derivative; they only prepare for one.

Prerequisite: [Functions and graphs](topic.html?id=functions-graphs). The difference quotient that uses this limit is [Derivatives](topic.html?id=derivatives). Accumulation that is built as a limit of sums is [Integrals](topic.html?id=integrals). When a time signal really does jump, the model class changes; [Ordinary differential equations](topic.html?id=ordinary-differential-equations) usually assume a derivative between events, and the events have to be written separately.
