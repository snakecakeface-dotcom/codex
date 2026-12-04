---
id: functions-graphs
title: Functions and graphs
domain: Mathematics
status: outline
path: articles/functions-graphs.html
blurb: Function notation, slopes, and reading engineering plots.
tags:
- functions
methodologies:
- calculus-foundations
requires:
- algebra-essentials
sources:
- title: Khan Academy — Functions
  url: https://www.khanacademy.org/math/algebra/x2f8bb11595b61c86:functions
  note: Intro functions
- title: OpenStax — Precalculus (functions)
  url: https://openstax.org/details/books/precalculus-2e
  note: CC textbook
equations:
- eq.math.limit_definition
- eq.math.chain_rule
- eq.math.function_composition
- eq.math.squeeze_idea
---

# Functions and graphs

A function assigns one output to each input in its domain. This article answers: how to read $f(x)$ without turning it into “$f$ times $x$”; how composition nests two devices or two calibrations; how to compute a slope from a plot and know when that slope is only a secant; how log axes change what a straight line means; and how the attached limit, squeeze, and chain-rule records sit next to a graph without being the definition of a function.

Engineering plots are functions only after the axes, units, and hold-constant list are stated. A pump curve of head versus flow is a function at a stated speed. The same drawing at two speeds is a family of functions.

## Notation and domain

$f(x)$ means the value of the rule $f$ at the input $x$. The parentheses are application, not multiplication. $f(2)$ is a number once $f$ and the unit of $2$ are fixed. The domain is the set of inputs for which the rule returns a value you accept: denominators nonzero, logarithms of positive reals, square roots of nonnegative reals when you are staying real, and any physical restriction such as a valve that cannot open past $100\%$.

The range is the set of outputs actually hit. A pressure transducer specified from $0$ to $10\,\mathrm{bar}$ has a range inside that interval only if the calibration really covers it. Extrapolating a fitted line outside the measured $x$ values produces numbers the data did not constrain.

Independent variable goes on the horizontal axis by the usual plotting convention, dependent variable on the vertical axis. Swapping them silently changes the slope from $\Delta y/\Delta x$ into $\Delta x/\Delta y$. Label both axes with the quantity and the unit. A number read off a graph without a unit is not yet a measurement.

**Vertical line test.** A curve is the graph of a function of $x$ when each vertical line meets it at most once. A circle fails. The upper semicircle $y=\sqrt{r^{2}-x^{2}}$ for $|x|\le r$ passes, with domain $[-r,r]$.

## Composition

Apply $g$ first, then $f$:

$$
(f\circ g)(x)=f(g(x))
$$

provided $g(x)$ lies in the domain of $f$ [eq.math.function_composition]. Composition is associative and not commutative. A calibration chain is a composition: raw counts $n$ go through $g(n)$ to volts, then $f(v)$ to engineering units. $(f\circ g)(n)$ is the end-to-end map. $(g\circ f)$ would feed engineering units into the volt formula, which is a different function and usually the wrong one.

If $f(u)=2u+1$ and $g(x)=x^{2}$, then $(f\circ g)(3)=f(9)=19$ and $(g\circ f)(3)=g(7)=49$. The two numbers are not close. Writing $f(g(x))$ as $2x^{2}+1$ is the first composition; writing $(2x+1)^{2}=4x^{2}+4x+1$ is the second. Expanding the wrong nest is the usual algebra error inside an otherwise correct chain.

The derivative of a composition, when both pieces are differentiable, is

$$
(f\circ g)'(x)=f'(g(x))\,g'(x)
$$

[eq.math.chain_rule]. This record is a neighbor of the function article: it is the rate of change of the nested rule, not the definition of composition. The product $f'(g(x))\,g'(x)$ uses the outer derivative evaluated at the inner output, then multiplies by the inner derivative. For the same $f$ and $g$, $f'(u)=2$ and $g'(x)=2x$, so $(f\circ g)'(x)=2\cdot 2x=4x$. At $x=3$, the derivative is $12$. The direct function $(f\circ g)(x)=2x^{2}+1$ has derivative $4x$, which matches. Differentiability of the composition is the assumption on the record. A relay or a saturation block fails that assumption at the corner even when each piece has a slope on either side.

## Slopes read from a graph

Between two points $(x_1,y_1)$ and $(x_2,y_2)$ with $x_2\neq x_1$, the secant slope is $(y_2-y_1)/(x_2-x_1)$. Units are the unit of $y$ per unit of $x$. On the line through $(0,2)$ and $(4,10)$, the slope is $(10-2)/(4-0)=2$, so $y=2x+2$ if the relationship really is that line. Then $y(3)=8$. The check is substitution: $2\cdot 3+2=8$, and both given points satisfy the same line ($2\cdot 0+2=2$, $2\cdot 4+2=10$).

A secant over a wide interval is not a local sensitivity. If the curve bends, the slope between the endpoints misses the steep part in the middle. Reading a “gain” off a plot means stating the two $x$ values you used. For a straight segment that the device is specified to follow, the secant and the local slope agree. For a square-law sensor they do not.

Intercepts are function values: the vertical intercept is $f(0)$ only if $0$ is in the domain and the axis really is at $x=0$ in the plotted unit. A plot that starts at $x=10$ has no visible vertical intercept; extending the line to $x=0$ is an extrapolation.

## Log axes and what “straight” means

| Axis scales | A straight line means | Slope you read | Common mistake |
|---|---|---|---|
| Linear $x$, linear $y$ | $y=mx+b$ | $\Delta y/\Delta x$ in the axis units | Using millimetres of paper instead of axis units |
| Log $x$, linear $y$ | $y=m\log_{10}x+b$ | Rise in $y$ per decade of $x$ | Treating the slope as a power |
| Linear $x$, log $y$ | $\log_{10}y=mx+b$, so $y$ is exponential in $x$ | Decades of $y$ per unit $x$ | Reading a percent per unit off the raw picture without the log |
| Log $x$, log $y$ | $y=Cx^{m}$ | $m=\Delta\log y/\Delta\log x$ | Fitting a power law through nonpositive data |

Basis for the log-log slope: if $y=Cx^{m}$, then $\log y=\log C+m\log x$, so the slope on equal log axes is the exponent. A line that rises one decade in $y$ for one decade in $x$ has $m=1$. A line that rises two decades in $y$ per decade in $x$ has $m=2$ (square law). Data at $0$ cannot be plotted on a log axis; the model $Cx^{m}$ is a statement about positive $x$ and $y$.

**Order of magnitude on a log axis.** One decade is a factor of $10$, by the definition of $\log_{10}$. Half a decade is a factor of $\sqrt{10}\approx 3.16$. A grid line that looks “halfway” up a log decade is about $3.16$ times the bottom of that decade, not $5$ times, unless the axis is linear. That geometric halfway point is the usual place a sketched operating point is mis-read.

## Attached limit statements are neighbors of the drawing

The limit record

$$
\lim_{x\to a}f(x)=L
$$

is the statement that $f(x)$ approaches $L$ as $x$ approaches $a$, in the standard real-analysis setting [eq.math.limit_definition]. It is a neighbor of function notation: the limit does not require $f(a)$ to equal $L$, and it does not by itself draw the graph. On the line $y=2x+2$, as $x$ approaches $3$, $y$ approaches $8$, and $f(3)$ is also $8$. On $f(x)=(x^{2}-9)/(x-3)$ for $x\neq 3$, the limit as $x\to 3$ is $6$, while $f(3)$ is undefined. The graph has a hole. Reading the hole as a plotted point invents a function value the formula does not give.

The squeeze record says that if $g(x)\le f(x)\le h(x)$ and the limits of $g$ and $h$ exist and agree, then the limit of $f$ exists and equals that common value [eq.math.squeeze_idea]. The latex is $g(x)\le f(x)\le h(x)\Rightarrow\lim f=\lim g=\lim h$. This is a neighbor used when a graph is trapped between two simpler curves, for example an error bound $|e(x)|\le x^{2}$ near $0$, which forces $e(x)\to 0$ as $x\to 0$. It is not a recipe for reading a slope off a single curve. The hypothesis that the outer limits exist and are equal is the part that fails when the two bounding sensors do not settle to the same number.

## Piecewise rules, inverses, and even or odd symmetry

A piecewise function uses different formulas on different parts of the domain. A saturation $f(x)=x$ for $|x|\le 1$ and $f(x)=\operatorname{sign}(x)$ outside is a function: one output per input. It is not differentiable at $x=\pm 1$. Plotting it as a single straight line through those corners misstates the device.

An inverse $f^{-1}$ satisfies $f(f^{-1}(y))=y$ on the range of $f$, and it exists as a function when $f$ is one-to-one. The notation $f^{-1}$ is not $1/f$. For $f(x)=2x+2$, the inverse is $f^{-1}(y)=(y-2)/2$. Check: $f(3)=8$ and $f^{-1}(8)=(8-2)/2=3$. A non-monotone calibration (a thermocouple over a range that folds, a valve with hysteresis drawn as a loop) does not have a single-valued inverse. Hysteresis fails the function test of the pair (input, output) unless the history is added as another input.

Even symmetry $f(-x)=f(x)$ makes the graph mirror across the vertical axis (a power $x^{2}$, a cosine if the origin is the right phase). Odd symmetry $f(-x)=-f(x)$ makes the graph symmetric through the origin (a power $x^{3}$, a sine). A bias voltage destroys odd symmetry. Checking $f(-1)$ against $\pm f(1)$ is a four-arithmetic-operation test before you assume a Fourier sine or cosine series will drop half the coefficients.

## Forms, when they apply, and common mistakes

| Form | When it applies | Common mistake |
|---|---|---|
| $f(x)$ value | $x$ in the domain | Reading $f$ as a multiplier |
| $(f\circ g)(x)=f(g(x))$ | $g(x)$ in the domain of $f$ | Swapping the order of a calibration chain |
| $(f\circ g)'=f'(g)\,g'$ | Differentiable composition | Evaluating $f'$ at $x$ instead of at $g(x)$ |
| Secant slope $(y_2-y_1)/(x_2-x_1)$ | $x_2\neq x_1$; axis units | Measuring millimetres on a nonlinear axis |
| $\lim_{x\to a}f(x)=L$ | Standard real setting of the record | Forcing $L=f(a)$ when $a$ is not in the domain |
| Squeeze implication | Outer limits exist and agree | Concluding a limit from one inequality |
| Log-log straight line | Positive $x$ and $y$; $y=Cx^{m}$ | Quoting a slope in degrees of the paper |
| Inverse $f^{-1}$ | $f$ one-to-one on the stated domain | Replacing $f^{-1}$ by $1/f$ |

## **Checkable example**

A transmitter is specified by two compositions. Counts to volts: $g(n)=0.01\,n$, for counts $n$ from $0$ to $1000$ (so volts from $0$ to $10$). Volts to kilopascals: $f(v)=20v+100$. The end-to-end rule is $(f\circ g)(n)=20(0.01 n)+100=0.2n+100$, and $g(n)$ must land in the domain of $f$, which it does on $0\le n\le 1000$ if $f$ accepts $0$ to $10\,\mathrm{V}$.

1. At $n=250$ counts, $g(250)=2.5\,\mathrm{V}$ and $f(2.5)=20\cdot 2.5+100=150\,\mathrm{kPa}$. The composed formula gives $0.2\cdot 250+100=150\,\mathrm{kPa}$.
2. The secant slope of $f\circ g$ from $n=0$ to $n=1000$ is $(300-100)/(1000-0)=0.2\,\mathrm{kPa}$ per count. Because the composition is exactly linear, the secant equals the local slope everywhere in the interval.
3. Chain rule in counts, treating the $0.01$ and $20$ as constant gains: outer derivative $20\,\mathrm{kPa/V}$, inner derivative $0.01\,\mathrm{V/count}$, product $0.2\,\mathrm{kPa/count}$. Same number.
4. The swapped composition $(g\circ f)$ is not the transmitter. $f$ outputs kilopascals; $g$ expects counts. At the number $150$, $g(150)=1.5$, which is not $150\,\mathrm{kPa}$.

Limit check on the same line: as $n\to 250$, $0.2n+100\to 150$, and the function value is $150$, so the hole is not present. Squeeze check on a noise model: if the reading $r(n)$ satisfies $0.2n+100-0.5\le r(n)\le 0.2n+100+0.5$, the bounds and $r$ cannot be given three different limits. The recorded squeeze implication says the middle limit matches the outer limits when those exist and agree; here both bounds approach $150$ as $n\to 250$ only after the $\pm 0.5$ is recognized as not tending to zero. The bounds approach $149.5$ and $150.5$, which do not agree, so the squeeze hypothesis fails and you may not conclude that $r(n)$ approaches $150$. You may conclude that $r(n)$ stays inside a $1\,\mathrm{kPa}$ band around the line. That is the useful engineering reading of a failed squeeze: the trap is a band, not a single limit.

## Failure modes

- **Composition out of domain.** $g(x)=-3$ fed to $f(u)=\sqrt{u}$ is not a real value. The algebraic expression $f(g(x))$ can still be typed.
- **Chain rule at a corner.** Absolute value composed with a smooth function is not differentiable where the inner output crosses zero. Quoting $f'(g)g'$ there invents a slope.
- **Secant reported as a local gain.** A valve from $0\%$ to $100\%$ open can have a secant slope that matches neither the crack-open region nor the nearly flat region near full open.
- **Log-axis arithmetic.** Averaging two points by eye halfway up a log decade does not average the engineering quantity.
- **Limit equals value.** A removable hole, a jump, and a vertical asymptote are three different pictures. Only the first can be repaired by defining $f(a)=L$.
- **Inverse notation.** $f^{-1}(8)=3$ for $f(x)=2x+2$. The reciprocal $1/f(8)=1/8$ is a different calculation.
- **Unlabeled dual axes.** A slope read against the wrong vertical scale is a unit error, often a factor of $10$ or $10^{3}$ when the grid was drawn for kilo-units.
- **Family of curves read as one function.** A compressor map with several speed lines is not a function of mass flow alone. The second input has to be stated.

## Limits and links

Function notation, composition, and a secant slope are exact once the domain and the axis units are fixed. A limit statement is a claim about nearby inputs. A chain-rule slope adds a differentiability hypothesis the graph may violate at a corner. None of these steps estimates scatter; repeated points at the same $x$ are a cloud, and the cloud is a statistics question.

Prerequisite: [Algebra essentials](topic.html?id=algebra-essentials). The limit and squeeze records are developed in [Limits and continuity](topic.html?id=limits-continuity). The chain rule as a differentiation method continues in [Derivatives](topic.html?id=derivatives). Several inputs at once are [Multivariable calculus](topic.html?id=multivariable-calculus). Reading uncertainty off repeated measurements is [Probability and statistics](topic.html?id=probability-statistics).
