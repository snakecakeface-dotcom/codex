---
id: trigonometry
title: Trigonometry
domain: Mathematics
status: outline
path: articles/trigonometry.html
blurb: Angles, sine/cosine, identities used in phasors and mechanics.
tags:
- trig
methodologies:
- calculus-foundations
requires:
- algebra-essentials
sources:
- title: Khan Academy — Trigonometry
  url: https://www.khanacademy.org/math/trigonometry
  note: Course path
- title: LibreTexts — Trigonometry
  url: https://math.libretexts.org/Bookshelves/Precalculus/Book%3A_Trigonometry_(OpenStax)
  note: OpenStax via LibreTexts
- title: OpenStax — Algebra and Trigonometry
  url: https://openstax.org/details/books/algebra-and-trigonometry-2e
  note: CC textbook
equations:
- eq.math.pythagorean
- eq.math.euler_identity
- eq.math.trig_identity_pythag
- eq.math.law_of_cosines
- eq.math.de_moivre
---

# Trigonometry

Trigonometry turns an angle into a ratio of lengths, and it turns two sides and an included angle back into a third length. This article answers: which unit the angle must be in before a series or a derivative is legal; what sine and cosine mean on a right triangle and on the unit circle; how the Pythagorean identity and the law of cosines differ; where the small-angle approximation is accurate to about a tenth of a percent; and which attached formulas are complex-exponential neighbors rather than triangle theorems.

Mechanics uses these ratios for components of forces and velocities. AC phasors use the same cosine as the real part of a complex exponential. The algebra underneath is the same; the unit of the angle is the usual place the calculation goes wrong.

## Angles, and the unit that the next formula expects

A full turn is \(360^{\circ}\) and it is also \(2\pi\) radians. One degree is \(\pi/180\) radians, so \(180^{\circ}=\pi\,\mathrm{rad}\) and \(1^{\circ}\approx 0.01745\,\mathrm{rad}\). The conversion factor is defined by that correspondence, not fitted.

| Angle | Radians | Where it shows up |
|---|---|---|
| \(0^{\circ}\) | \(0\) | Reference axis |
| \(30^{\circ}\) | \(\pi/6\approx 0.5236\) | Standard triangle ratios |
| \(45^{\circ}\) | \(\pi/4\approx 0.7854\) | Equal components |
| \(60^{\circ}\) | \(\pi/3\approx 1.0472\) | Standard triangle ratios |
| \(90^{\circ}\) | \(\pi/2\approx 1.5708\) | Right angle; sine is \(1\), cosine is \(0\) |
| \(180^{\circ}\) | \(\pi\approx 3.1416\) | Reversal of a component |
| \(5^{\circ}\) | \(\approx 0.0873\) | Edge of the small-angle band discussed below |

Sine and cosine as functions in calculus, in Euler’s formula, and in the argument of a complex exponential take radians. A calculator set to degrees will still return \(\sin 30^{\circ}=1/2\), and the same calculator mode will return nonsense for \(\sin(0.5236)\) if \(0.5236\) was supposed to be radians and the mode is degrees. Write the unit next to every angle that enters a formula from a drawing.

## Right triangles and the circle identity

On a right triangle, with \(\theta\) acute and opposite the side of interest:

- \(\sin\theta=\) opposite / hypotenuse
- \(\cos\theta=\) adjacent / hypotenuse
- \(\tan\theta=\) opposite / adjacent, provided the adjacent side is not zero

The hypotenuse is the side opposite the right angle. These ratios are dimensionless. They do not carry the unit of the length you divided.

$$
a^{2}+b^{2}=c^{2}
$$

is the side relation for that right angle in the Euclidean plane [eq.math.pythagorean]. On the unit circle the same geometry says that a point at angle \(\theta\) from the positive horizontal axis has coordinates \((\cos\theta,\sin\theta)\), and the radius is \(1\). Therefore

$$
\sin^{2}\theta+\cos^{2}\theta=1
$$

for real \(\theta\) [eq.math.trig_identity_pythag]. The side theorem and the circle identity are different statements. The identity is about sine and cosine of one angle. The side theorem is about three lengths with a right angle between two of them. A 5–12–13 triangle has a right angle because \(25+144=169\). If the angle adjacent to the side of length \(12\) is the angle whose sine you want relative to the hypotenuse \(13\), then \(\sin\theta=5/13\) and \(\cos\theta=12/13\), and

\[
\left(\frac{5}{13}\right)^{2}+\left(\frac{12}{13}\right)^{2}=\frac{25+144}{169}=1.
\]

That checks the identity. It does not license \(\sin^{2}+\cos^{2}=1\) as a replacement for the law of cosines in a general triangle.

Standard values worth memorizing because they come from those triangles: \(\sin 30^{\circ}=1/2\), \(\cos 30^{\circ}=\sqrt{3}/2\), \(\sin 45^{\circ}=\cos 45^{\circ}=\sqrt{2}/2\), \(\sin 60^{\circ}=\sqrt{3}/2\), \(\cos 60^{\circ}=1/2\). In radians, \(\sin(\pi/6)=1/2\).

## Law of cosines

For a Euclidean triangle with sides \(a\), \(b\), \(c\) and included angle \(\gamma\) between sides \(a\) and \(b\),

$$
c^{2}=a^{2}+b^{2}-2ab\cos\gamma
$$

[eq.math.law_of_cosines]. When \(\gamma=90^{\circ}\), \(\cos\gamma=0\) and the formula reduces to the Pythagorean side relation. When \(\gamma\) is acute, \(\cos\gamma>0\) and \(c^{2}\) is smaller than \(a^{2}+b^{2}\). When \(\gamma\) is obtuse, \(\cos\gamma<0\) and the opposite side is longer than the right-angle case.

Component form in vectors is the same identity: the squared length of \(\mathbf{u}-\mathbf{v}\) expands with a dot product. If you only know two sides and a non-included angle, this is the wrong tool; the law of sines is the matching relation, and the ambiguous case (two possible triangles) is real. The attached equations do not include the law of sines. Do not invent a sine-law “equation id”; use the cosine law only when you have the included angle or you are solving for an angle given all three sides.

Solving for the angle:

\[
\cos\gamma=\frac{a^{2}+b^{2}-c^{2}}{2ab},
\]

with \(ab\neq 0\). The right-hand side must lie in \([-1,1]\) or the three lengths are not a Euclidean triangle. \(\arccos\) returns an angle in \([0,\pi]\), which is the interior angle you want for a single triangle. A calculator in degrees returns degrees; a library \(\arccos\) returns radians.

## Small-angle approximation

For real \(\theta\) in radians, \(\sin\theta=\theta-\theta^{3}/6+\cdots\) and \(\cos\theta=1-\theta^{2}/2+\cdots\). The first-term approximations \(\sin\theta\approx\theta\), \(\tan\theta\approx\theta\), and \(\cos\theta\approx 1\) are Taylor statements in radians. They are not attached as separate equation records here; the error estimate below uses the first omitted term, which is the basis.

| Angle | \(\theta\) in radians | \(\sin\theta\) | \(\lvert\theta-\sin\theta\rvert\) | Relative to \(\sin\theta\) |
|---|---|---|---|---|
| \(1^{\circ}\) | \(0.01745\) | \(0.01745\) | about \(9\times 10^{-7}\) | about \(0.005\%\) |
| \(5^{\circ}\) | \(0.08727\) | \(0.08716\) | about \(1.1\times 10^{-4}\) | about \(0.13\%\) |
| \(10^{\circ}\) | \(0.1745\) | \(0.1736\) | about \(8.8\times 10^{-4}\) | about \(0.5\%\) |
| \(30^{\circ}\) | \(0.5236\) | \(0.5000\) | \(0.0236\) | about \(4.7\%\) |

Basis for the \(5^{\circ}\) row: \(\theta=5\pi/180\approx 0.087266\), and the cubic term \(\theta^{3}/6\approx 1.11\times 10^{-4}\), which matches the gap between \(\theta\) and \(\sin\theta\). At \(5^{\circ}\) the approximation is fine for many layout sketches and poor for a metrology tolerance quoted to \(0.01\%\). At \(30^{\circ}\) it is the wrong model. Cosine at \(5^{\circ}\) is about \(0.9962\), so replacing \(\cos\theta\) by \(1\) errs by about \(0.4\%\). Pendulum period formulas that use \(\sin\theta\approx\theta\) inherit this restriction: the angle in the derivation is in radians, and the motion has to stay in the band where the cubic term is acceptable for the accuracy you claim.

## Complex exponential neighbors

One attached formula is not a triangle theorem. It is the bridge from an angle to a complex number on the unit circle.

$$
e^{j\theta}=\cos\theta+j\sin\theta
$$

uses the electrical-engineering imaginary unit \(j\), under a principal-branch reading of the exponential [eq.math.euler_identity]. The angle is in radians. This identity is a neighbor of the triangle ratios: the real and imaginary parts are cosine and sine, and the modulus of the right-hand side is \(1\) because of the circle identity. The same relation is often written with the symbol \(i\) in place of \(j\); that notation is taken up with rectangular and polar form in the complex-number article rather than re-derived here as a side-length formula. Multiplying by \(e^{j\theta}\) rotates a phasor by \(\theta\).

Integer powers of a point on the unit circle obey

$$
(\cos\theta+i\sin\theta)^{n}=\cos(n\theta)+i\sin(n\theta)
$$

for integer \(n\) in the principal form [eq.math.de_moivre]. This is again a complex-number statement. It is how you double an angle inside a complex exponential. It is not a replacement for the law of cosines on a drawing of a truss.

## Components in the plane

A vector of length \(F\) at an angle \(\theta\) above the positive horizontal axis has horizontal component \(F\cos\theta\) and vertical component \(F\sin\theta\), with \(\theta\) measured in the same sense as the drawing’s axis. The inverse step, \(\theta=\operatorname{atan2}(F_y,F_x)\), recovers the quadrant. Using \(\arctan(F_y/F_x)\) without the signs collapses quadrant II into quadrant IV.

A force of \(100\,\mathrm{N}\) at \(30^{\circ}\) has components \(100\cos 30^{\circ}=50\sqrt{3}\approx 86.6\,\mathrm{N}\) horizontal and \(100\sin 30^{\circ}=50\,\mathrm{N}\) vertical. The check is the Pythagorean relation on the components: \(50^{2}+(50\sqrt{3})^{2}=2500+7500=10000=100^{2}\).

## Forms, when they apply, and common mistakes

| Form | When it applies | Common mistake |
|---|---|---|
| Degree–radian conversion | \(180^{\circ}=\pi\,\mathrm{rad}\) by definition | Feeding degrees into \(\sin\) inside a series, a derivative, or \(e^{i\theta}\) |
| Right-triangle ratios | Acute \(\theta\) in a right triangle; hypotenuse opposite the right angle | Taking “opposite” relative to the wrong angle |
| \(\sin^{2}\theta+\cos^{2}\theta=1\) | Real \(\theta\) | Using it to find a third side of a non-right triangle |
| \(a^{2}+b^{2}=c^{2}\) | Euclidean right triangle | Leaving out the right-angle hypothesis |
| Law of cosines | Euclidean triangle; \(\gamma\) included between sides \(a\) and \(b\) | Applying it with a non-included angle; \(\arccos\) of a value outside \([-1,1]\) |
| \(\sin\theta\approx\theta\) | \(\theta\) in radians, small enough for the cubic term you can tolerate | Using degrees in the approximation; using it at \(30^{\circ}\) |
| \(e^{j\theta}=\cos\theta+j\sin\theta\) | Principal branch; \(\theta\) in radians | Treating \(j\) and a current density as the same symbol without context |
| De Moivre | Integer \(n\), principal form | Using it as a side-length formula |

## **Checkable example**

An equilateral triangle has sides \(a=b=c=2\) and included angle \(\gamma=60^{\circ}\). The law of cosines says

\[
c^{2}=2^{2}+2^{2}-2\cdot 2\cdot 2\cdot\cos 60^{\circ}=4+4-8\cdot\frac{1}{2}=4.
\]

So \(c=2\), which matches the third side. The cosine was \(1/2\) because \(\gamma=60^{\circ}\), and the algebra used the included angle.

The right-angle reduction is the 3–4–5 triangle. With \(\gamma=90^{\circ}\), \(\cos\gamma=0\), so \(c^{2}=3^{2}+4^{2}=25\) and \(c=5\). The same numbers satisfy \(a^{2}+b^{2}=c^{2}\) because the cosine term is zero, which is exactly the hypothesis of the Pythagorean record.

Circle-identity check on the 5–12–13 triangle, already computed above, returns \(1\). De Moivre at \(\theta=30^{\circ}=\pi/6\) and \(n=2\):

\[
\left(\cos\frac{\pi}{6}+i\sin\frac{\pi}{6}\right)^{2}=\cos\frac{\pi}{3}+i\sin\frac{\pi}{3}=\frac{1}{2}+i\frac{\sqrt{3}}{2}.
\]

The left side is \(\big(\sqrt{3}/2+i/2\big)^{2}=3/4-1/4+i\sqrt{3}/2=1/2+i\sqrt{3}/2\). The integer-power hypothesis holds. This confirms the complex neighbor; it is not a second evaluation of the equilateral side.

## Closing a two-leg path

A planar path of \(30\,\mathrm{m}\) along the positive horizontal axis, then \(40\,\mathrm{m}\) along the positive vertical axis, ends at \((30,40)\,\mathrm{m}\). The straight-line return has length

\[
\sqrt{30^{2}+40^{2}}=\sqrt{900+1600}=\sqrt{2500}=50\,\mathrm{m},
\]

which is the Pythagorean relation with a right angle between the legs. The direction of the resultant from the start, measured from the horizontal axis toward the vertical, satisfies \(\tan\theta=40/30=4/3\), so \(\theta=\arctan(4/3)\approx 53.13^{\circ}\). Then \(50\cos\theta=50\cdot(30/50)=30\,\mathrm{m}\) and \(50\sin\theta=40\,\mathrm{m}\), which recovers the components. If the corner had been \(60^{\circ}\) rather than \(90^{\circ}\), the closing length would come from the law of cosines,

\[
c^{2}=30^{2}+40^{2}-2\cdot 30\cdot 40\cdot\cos 60^{\circ}=2500-1200=1300,
\]

so \(c=\sqrt{1300}\approx 36.06\,\mathrm{m}\). Using \(50\,\mathrm{m}\) there would be the right-angle formula on a \(60^{\circ}\) corner.

Sine and cosine are \(2\pi\)-periodic in radians (\(360^{\circ}\)). Shifting by a half turn flips the sign: \(\sin(\theta+\pi)=-\sin\theta\) and \(\cos(\theta+\pi)=-\cos\theta\). A component calculated on the wrong half-turn is a sign error of the entire projection, about a \(200\%\) relative error on that component, not a small-angle residual.

## Failure modes

- **Degree mode in a radian formula.** A phase of \(\pi/2\) entered as degrees is about \(1.57^{\circ}\), and \(\sin\) of that is about \(0.027\), not \(1\).
- **Small-angle drift.** A linkage at \(20^{\circ}\) is outside the \(5^{\circ}\) band. \(\sin 20^{\circ}\approx 0.342\) while \(20\pi/180\approx 0.349\), about a \(2\%\) relative gap. State the approximation or use the sine.
- **Included-angle mixup.** The angle in the law of cosines sits between the two sides you named \(a\) and \(b\). The angle opposite side \(c\) is that included angle; an angle at the other vertex is not.
- **Sign of cosine.** An obtuse included angle has negative cosine and a longer opposite side. Dropping the minus sign shortens the diagonal of a frame.
- **Identity versus side theorem.** \(\sin^{2}+\cos^{2}=1\) cannot recover a hypotenuse from two legs unless those legs are the opposite and adjacent sides of the same right triangle and you rebuild \(c\) from the ratios.
- **atan versus atan2.** A force in the second quadrant has negative horizontal component. Plain \(\arctan\) of the ratio returns a negative angle.
- **De Moivre used on a triangle.** Integer powers of \(\cos\theta+i\sin\theta\) rotate a unit complex number. They do not scale a drawing in metres.
- **Non-Euclidean or spherical excess.** A large triangle on the Earth does not obey the plane law of cosines. The attached formula states a Euclidean triangle.

## Limits and links

Plane trigonometry assumes a Euclidean triangle or a real angle on the circle. It does not by itself supply a small-angle error budget; that budget is the size of the term you dropped, in radians. Component sums still close only if every angle is measured from the same axis.

Prerequisite: [Algebra essentials](topic.html?id=algebra-essentials). Polar form and \(j\) versus \(i\) continue in [Complex numbers](topic.html?id=complex-numbers), and the engineering use of the same exponential is [AC phasors](topic.html?id=ac-phasors). Periodic sums of sines are [Fourier series](topic.html?id=fourier-series). Derivatives of sine and cosine start from [Limits and continuity](topic.html?id=limits-continuity) and [Derivatives](topic.html?id=derivatives).
