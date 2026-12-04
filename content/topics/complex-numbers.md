---
id: complex-numbers
title: Complex numbers
domain: Mathematics
status: outline
path: articles/complex-numbers.html
blurb: Rectangular/polar form — foundation for AC phasors.
tags:
- complex
methodologies:
- calculus-foundations
requires:
- trigonometry
- algebra-essentials
sources:
- title: Khan Academy — Complex numbers
  url: https://www.khanacademy.org/math/algebra2/x2ec2f6f830c9fb89:complex
  note: Intro
- title: Wikipedia — Complex number
  url: https://en.wikipedia.org/wiki/Complex_number
  note: Survey
- title: All About Circuits — Complex numbers
  url: https://www.allaboutcircuits.com/textbook/alternating-current/chpt-2/complex-numbers/
  note: EE-oriented
equations:
- eq.math.euler_identity
- eq.math.euler_formula
- eq.math.quadratic_formula
- eq.math.complex_modulus
- eq.math.quadratic_mean_root
- eq.math.de_moivre
---

# Complex numbers

A complex number is a pair of real numbers with a multiplication rule that makes $i^{2}=-1$ (electrical writing uses $j$ for the same role). This article answers: how rectangular and polar forms represent that pair; how to add, multiply, and divide without dropping a sign; how Euler’s formula turns an angle in radians into a point on the unit circle; when a quadratic with negative discriminant is solved by the same formula as the real case; and which attached expressions are the discriminant or an integer power, not a second definition of length.

Phasor circuit analysis, characteristic equations with oscillatory roots, and Fourier synthesis all store amplitude and phase in this arithmetic. The algebra is exact. The modeling step is deciding whether the imaginary part is a phase, a second state, or a signal that the instrument never measured.

## Rectangular form

Write $z=x+iy$ with real $x$ (the real part) and real $y$ (the imaginary part). Equality means both parts match. Addition is componentwise: $(x_1+iy_1)+(x_2+iy_2)=(x_1+x_2)+i(y_1+y_2)$. Multiplication uses $i^{2}=-1$:

$$
(x_1+iy_1)(x_2+iy_2)=(x_1 x_2-y_1 y_2)+i(x_1 y_2+y_1 x_2).
$$

The conjugate $\bar{z}=x-iy$ satisfies $z\bar{z}=x^{2}+y^{2}$, a real nonnegative number. Division by a nonzero $z$ is multiplication by $\bar{z}/(x^{2}+y^{2})$.

The modulus (absolute value) in Cartesian form is

$$
|z|=\sqrt{x^{2}+y^{2}}
$$

[eq.math.complex_modulus]. The assumption is Cartesian form. $|z|$ is a real length in the plane of the pair $(x,y)$. It is not a signed component. For $z=3+4i$, $|z|=\sqrt{9+16}=5$. The conjugate $3-4i$ has the same modulus. Zero is the only complex number with modulus zero, which is the test that a denominator $x+iy$ is safe to divide by: refuse the division when $x=y=0$.

Argument is the directed angle from the positive real axis to the point $(x,y)$. $\operatorname{atan2}(y,x)$ returns it in $(-\pi,\pi]$ on the usual branch. A raw $\arctan(y/x)$ loses the quadrant whenever $x<0$.

## Polar form and the two Euler records

A nonzero $z$ is $|z|$ times a point on the unit circle at angle $\theta=\arg z$, in radians:

$$
e^{i\theta}=\cos\theta+i\sin\theta
$$

under the complex-analysis setting of that identity [eq.math.euler_formula]. The electrical-engineering record is the same identity with the imaginary unit written $j$:

$$
e^{j\theta}=\cos\theta+j\sin\theta
$$

on a principal branch of the exponential [eq.math.euler_identity]. These two displays are one theorem in two notations. They are neighbors of the modulus formula: the modulus of the right-hand side is $1$ because $\sin^{2}\theta+\cos^{2}\theta=1$, so the radius sits outside the exponential as the positive real factor $|z|$. Therefore $z=|z|e^{i\theta}=|z|(\cos\theta+i\sin\theta)$.

Consequences used every week in linear circuits and oscillations:

- Multiplying by $e^{i\phi}$ rotates by $\phi$ and does not change the modulus.
- $e^{i\pi}=-1$ and $e^{i\pi/2}=i$. In $j$ notation, $e^{j\pi/2}=j$.
- The real part $\operatorname{Re}(Ae^{i\omega t})=A\cos(\omega t)$ when $A$ is real, which is why a phasor $A\angle\theta$ can stand in for a cosine of amplitude $A$ and phase $\theta$. The imaginary unit is bookkeeping for the phase; the voltmeter reads the real cosine after you choose the time convention.
- Powers and products become sums of angles. That is the practical reason to convert before multiplying several impedances’ phase shifts.

Integer powers of a unit-modulus number stay on the circle:

$$
(\cos\theta+i\sin\theta)^{n}=\cos(n\theta)+i\sin(n\theta)
$$

for integer $n$ in the principal form [eq.math.de_moivre]. The hypothesis is the integer $n$. For a general complex power the logarithm is multi-valued; De Moivre’s integer statement does not license an arbitrary real exponent without a chosen branch. Negative integer $n$ is the reciprocal on the unit circle: angle $-\,n$ times $\theta$ when $n$ in the formula is replaced by that negative integer, still an integer.

## Quadratics whose roots are not real

The quadratic formula

$$
x=\frac{-b\pm\sqrt{b^{2}-4ac}}{2a}
$$

requires $a\neq 0$ and allows a real or complex value under the radical [eq.math.quadratic_formula]. The discriminant record is

$$
\Delta=b^{2}-4ac
$$

for real coefficients [eq.math.quadratic_mean_root]. That expression is a neighbor of the modulus: it is the quantity that decides whether the roots leave the real line, not a second formula for $|z|$. When $\Delta>0$ there are two distinct real roots. When $\Delta=0$ there is a repeated real root. When $\Delta<0$, $\sqrt{\Delta}=i\sqrt{|\Delta|}$ and the two roots are conjugates if $a$, $b$, and $c$ are real.

For $x^{2}-2x+5=0$, $a=1$, $b=-2$, $c=5$, so $\Delta=4-20=-16$. Then $x=(2\pm\sqrt{-16})/2=(2\pm 4i)/2=1\pm 2i$. Modulus of each root: $|1+2i|=\sqrt{5}$. Product of the roots is $(1+2i)(1-2i)=5$, matching $c/a=5$. Sum is $2$, matching $-b/a=2$.

## Arithmetic that shows up in phasors

| Operation | Rectangular | Polar | Common mistake |
|---|---|---|---|
| Add two currents | Add real parts and imaginary parts | Convert to rectangular first | Adding the moduli and adding the angles |
| Multiply | Use $i^{2}=-1$ as above | Multiply moduli, add angles | Adding moduli, multiplying angles |
| Divide by $z\neq 0$ | Multiply by $\bar{z}/\|z\|^{2}$ | Divide moduli, subtract angles | Conjugating the numerator instead of the denominator |
| Modulus | $\sqrt{x^{2}+y^{2}}$ | The radius itself | Reporting $\sqrt{x^{2}-y^{2}}$ or a signed component |
| Integer power | Binomial expansion with $i^{2}=-1$ | Raise modulus to $n$, multiply angle by $n$ | Using De Moivre on a number that is not yet written as modulus times unit complex |
| Conjugate | Flip the sign of the imaginary part | Negate the angle | Flipping the real part |

Impedance addition is rectangular because series elements add $R+iX$. A current divider that multiplies transfer functions is easier in polar form, then the result is converted back if the next step is a sum. Write the unit of the modulus (ohms, amperes, volts) and keep the angle dimensionless in radians or label it in degrees at the boundary of the calculation. Euler’s formula itself consumes radians.

## Orders of magnitude

| Situation | Scale | Basis |
|---|---|---|
| $3+4i$ | modulus $5$ | $3^{2}+4^{2}=5^{2}$, exact |
| Phase of $3+4i$ | $\arctan(4/3)\approx 53.13^{\circ}$ | $\cos\theta=3/5$, $\sin\theta=4/5$ |
| $e^{i\pi/2}$ | $i$, modulus $1$ | Euler formula at $\theta=\pi/2$ |
| Angle error of $1^{\circ}$ | $0.0175\,\mathrm{rad}$ | $\pi/180$ |
| Relative modulus error from adding $1^{\circ}$ of phase noise in quadrature | about $\theta^{2}/2$ on the real projection | $\cos\theta\approx 1-\theta^{2}/2$ for small $\theta$ in radians; at $1^{\circ}$, about $1.5\times 10^{-4}$ |
| Double root split | $\sqrt{\|\Delta\|}/\|a\|$ between the imaginary parts | Difference of the $\pm$ roots |

A $5\%$ resistor next to an ideal capacitor does not produce a $5\%$ phase error by algebra alone. Phase is $\arctan(X/R)$. If $X=R$, the angle is $45^{\circ}$ and $d\theta$ in radians is on the order of half the relative reactance error, because $d(\arctan u)/du=1/(1+u^{2})$ and $u=1$ gives $1/2$. State that derivative when you turn a component tolerance into a phase tolerance. The complex arithmetic does not supply the tolerance; the derivative of $\arctan$ does.

## Forms, when they apply, and common mistakes

| Form | When it applies | Common mistake |
|---|---|---|
| $z=x+iy$ | Real $x,y$; $i^{2}=-1$ | Treating $i$ as a measured voltage |
| $\|z\|=\sqrt{x^{2}+y^{2}}$ | Cartesian form | Dropping the square, or using $\sqrt{x^{2}-y^{2}}$ |
| $e^{i\theta}=\cos\theta+i\sin\theta$ | $\theta$ in radians; complex-analysis setting of the record | Degree mode |
| $e^{j\theta}=\cos\theta+j\sin\theta$ | Principal branch; $j$ is the imaginary unit in that record | Using $j$ both as $\sqrt{-1}$ and as a current density in the same line without renaming |
| De Moivre | Integer $n$, principal form, unit-modulus base as written | Non-integer power with an unstated branch |
| Quadratic formula | $a\neq 0$; complex radical allowed | Stopping when a calculator says the discriminant is invalid |
| Discriminant $\Delta=b^{2}-4ac$ | Real coefficients | Calling $\Delta$ a modulus or a variance |
| Conjugate division | Denominator modulus nonzero | Forgetting $i^{2}=-1$ in the numerator |

## **Checkable example**

Take $z=3+4i$.

1. Modulus: $|z|=\sqrt{3^{2}+4^{2}}=\sqrt{25}=5$.
2. Unit complex number: $z/|z|=3/5+i(4/5)=0.6+0.8i$.
3. Double the angle with De Moivre, $n=2$: $\cos 2\theta=\cos^{2}\theta-\sin^{2}\theta=0.36-0.64=-0.28$ and $\sin 2\theta=2\cdot 0.6\cdot 0.8=0.96$. So $(0.6+0.8i)^{2}=-0.28+0.96i$.
4. Direct multiplication: $(0.6+0.8i)^{2}=0.36+2\cdot 0.6\cdot 0.8\,i+0.64 i^{2}=0.36+0.96i-0.64=-0.28+0.96i$.
5. Modulus of the square: $\sqrt{(-0.28)^{2}+(0.96)^{2}}=\sqrt{0.0784+0.9216}=\sqrt{1}=1$, as required for an integer power of a unit complex number.
6. Rotate the original $z$ by $\pi/2$ using $e^{i\pi/2}=i$: $(3+4i)i=3i+4i^{2}=-4+3i$. The modulus is still $\sqrt{16+9}=5$.

The same quadratic check as in the discriminant section: $1+2i$ substituted into $x^{2}-2x+5$ gives $(1+4i-4)-2-4i+5=0$. Both the polar square and the quadratic root are numeric and exact, not a fit.

## Failure modes

- **Adding polar numbers as if they were rectangular.** $3\angle 0^{\circ}+4\angle 90^{\circ}$ is $3+4i$, modulus $5$, not $7\angle 90^{\circ}$.
- **Degree input to Euler’s formula.** $\theta=\pi/2$ radians is a quarter turn. The number $90$ in the exponent is $90$ radians, many turns past a quarter cycle.
- **Branch of the argument.** $\arg(-1)$ is $\pi$ or $-\pi$ on the cut, depending on the library. A phase unwrap that jumps by $2\pi$ is a branch choice. Differences of unwrapped phase along a continuous sweep are the quantity to difference, not two independent calls to $\operatorname{atan2}$ compared after a cut crossing.
- **De Moivre for a non-integer power.** $(e^{i\theta})^{1/2}$ is a square root with two values. The integer-$n$ identity does not select the branch.
- **$j$ used twice.** In power engineering $j$ is $\sqrt{-1}$ and $\mathbf{J}$ may be current density. Rename one of them before multiplying symbols.
- **Real coefficients hiding a conjugate pair.** Reporting only $1+2i$ and dropping $1-2i$ fails the product check $c/a$.
- **Modulus of a sum.** $|z_1+z_2|\le |z_1|+|z_2|$, with equality only when the nonzero summands share an argument. A link budget that adds voltage magnitudes as powers is a different identity.
- **Discriminant treated as $|z|$.** $\Delta=-16$ is not a length. The lengths are the moduli of the roots after the square root is taken in $\mathbb{C}$.

## Limits and links

Rectangular form, polar form, and the quadratic formula are exact algebraic statements under the hypotheses above. They do not choose the time convention that decides whether $e^{+i\omega t}$ or $e^{-i\omega t}$ is the physical cosine, and they do not put a unit on a dimensionless angle. A computed modulus still has to be checked against $\sqrt{x^{2}+y^{2}}$ after the last conversion.

Prerequisites: [Algebra essentials](topic.html?id=algebra-essentials) and [Trigonometry](topic.html?id=trigonometry). The circuit use is [AC phasors](topic.html?id=ac-phasors). Roots of linear systems sit next to [Eigenvalues and eigenvectors](topic.html?id=eigenvalues-eigenvectors). Periodic sums that start from these exponentials are [Fourier series](topic.html?id=fourier-series).
