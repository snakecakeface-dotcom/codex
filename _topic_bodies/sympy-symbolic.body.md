# Symbolic math with SymPy

SymPy keeps expressions as symbols and exact numbers until you ask for a float. It can differentiate, integrate, solve, and rewrite. That is how you check an algebra step before a numerical function hard-codes it. A simplified expression is still only as relevant as the model you typed. This article answers how to build symbols with the assumptions you need, how a derivative matches the limit definition and the chain rule, how a quadratic discriminant and a Newton update use those derivatives, and how an operation count describes expression size rather than physical truth.

Python’s `=` assigns a name. It does not write an equation. SymPy equality is an expression you construct with its equality type. Printing two expressions on one line does not assert that they are identical.

## Symbols and the form you asked for

Create symbols once and reuse those objects. Two separately constructed symbols can print as `t` and still be different objects, so a substitution into one does not touch the other. State assumptions when the later rewrite needs them: real, positive, integer. A square root of a symbol that is not known to be nonnegative can keep a form you did not expect. Inspect it.

Simplification is a family of transforms. Expanding, factoring, and collecting do different jobs. Ask for the one that matches the question, then read the result. A shorter expression can hide a cancelled factor and a restricted domain. Compare values at a test point before and after the rewrite, at a generic point and near a point where a denominator vanishes.

The size proxy for “how large is this expression” is an operation count under a defined metric:

$$
C=\mathrm{count\_ops}(expr)
$$

[eq.coding.sympy_subs_count]. In SymPy 1.14, `count_ops` on `x + x` is 1, on `(x + 1)**3` is 2, and on the expanded polynomial \(x^3 + 3x^2 + 3x + 1\) is 7. Expansion raised the count and did not change the function on the reals. Use \(C\) to notice an explosion of terms, not to decide that the expanded form is truer. The assumption is that you have defined which `count_ops` metric you mean. Quoting 7 from a different computer-algebra count is a different metric.

## Derivative, chain rule, and a polynomial motion

Where \(f\) is defined in a neighborhood of \(x\) (one-sided at an endpoint), the derivative is the limit

$$
f'(x) = \lim_{\Delta x \to 0} \frac{f(x+\Delta x)-f(x)}{\Delta x}
$$

[eq.math.derivative_limit]. SymPy’s `diff` implements differentiation rules that agree with this limit where the limit exists. It will also emit a formal derivative at a point where you later discover the limit does not exist. The check is yours: look at the expression you differentiate.

For a composition of differentiable functions,

$$
(f\circ g)'(x)=f'(g(x))\,g'(x)
$$

[eq.math.chain_rule]. **Checkable example.** Let displacement be \(s = 3 t^{2}\), with \(t\) in seconds and the coefficient \(3\) carrying \(\mathrm{m\,s^{-2}}\) so that \(s\) is in metres. One derivative is velocity \(v = 6 t\). At \(t = 2\,\mathrm{s}\), \(v = 12\,\mathrm{m\,s^{-1}}\). A second derivative is acceleration \(a = 6\,\mathrm{m\,s^{-2}}\). Integrate \(6 t\) and the antiderivative is \(3 t^{2} + C\). The original displacement is recovered when \(C = 0\) for this choice of constant. That is the symbolic check: differentiate, evaluate at a point you can do by hand, integrate, and match the constant.

Chain-rule check on the same motion. Let \(t = 2 u\). Then \(ds/du = (ds/dt)\,(dt/du) = (6 t)(2) = 12 t\). At \(u = 1\), \(t = 2\), so \(ds/du = 24\). Substituting \(t = 2 u\) first gives \(s = 3 (2 u)^{2} = 12 u^{2}\), and \(ds/du = 24 u\), which is also 24 at \(u = 1\). The two orders agree. If they do not, the symbols you substituted are not the symbols you differentiated.

Keep coefficients exact. Writing `0.1` where you mean `1/10` introduces a float into an otherwise exact tree and weakens cancellation. Substitute numbers after the symbolic derivative looks right, not before.

## Quadratics and a Newton step

For real coefficients \(a\), \(b\), and \(c\), the discriminant of \(a x^{2} + b x + c\) is

$$
\Delta=b^{2}-4ac
$$

[eq.math.quadratic_mean_root]. Take \(a=1\), \(b=-5\), \(c=6\). Then \(\Delta = 25 - 24 = 1\). The roots are \((5 \pm 1)/2\), so \(x=3\) and \(x=2\). Both satisfy \(x^{2} - 5x + 6 = 0\). A negative discriminant under the real-coefficient assumption means the real quadratic formula does not yield two real roots; a solver that returns a complex pair is answering a wider question, and the calling code has to say whether complex roots are admissible. \(\Delta=0\) is the repeated root. Check that case too: \(a=1\), \(b=-2\), \(c=1\) gives \(\Delta=0\) and root \(1\).

A scalar Newton update, where the derivative at the current guess is nonzero, is

$$
x_{k+1}=x_k-\frac{f(x_k)}{f'(x_k)}
$$

[eq.coding.newton_raphson]. For \(f(x)=x^{2}-2\) and \(f'(x)=2x\), start at \(x_0=1\). Then \(x_1 = 1 - (1-2)/2 = 1.5\). The derivative at the start is \(2\), not zero, so the assumption holds at this step. The root near \(1.414\) is not reached in one update; the checkable claim is the first update, \(1.5\), not the exact square root. If a guess lands where \(f'=0\), the formula does not apply. Symbolic differentiation is how you see that singularity before the loop divides by it.

Solver output can be conditional: a solution for some parameter values, a piecewise expression, or several branches. Apply initial conditions and the sign constraints from the model before picking a branch. A formally correct negative length is not the branch you ship.

## Evaluation and domain

Exact expressions become floats only at the end, on a grid you chose. Near a cancellation or a root of a denominator, sample tighter and compare with an independent numerical derivative or with the limit definition at one point. A simplified expression and the original can disagree slightly in float space and agree exactly in rationals. Decide which comparison you are making.

Unknowns that never received a value should be visible in the printed expression. A leftover symbol in a “numeric” array means a substitution targeted the wrong object. Count substitutions you intended against symbols still free. The operation count [eq.coding.sympy_subs_count] will stay large when a substitution did not fire and an expansion then distributes over the unsubstitued term.

| Failure | What you see | Check |
|---|---|---|
| Two symbols both printing as `t` | Substitution changes one derivative and not the other | Reuse one symbol object |
| Float written too early | `count_ops` and cancellation get worse; exact root becomes `1.999999` | Keep `Rational` until evaluation |
| Formal derivative at a kink or a hole | A smooth-looking expression, a limit that does not exist | [eq.math.derivative_limit]’s neighborhood assumption |
| Chain rule with \(t\) and \(u\) mixed up | \(24\) versus \(12\) at the check point | The \(u=1\), \(t=2\) evaluation above |
| Negative discriminant treated as two real roots | A later `sqrt` of a negative in real mode | [eq.math.quadratic_mean_root] with real coefficients |
| Newton step quoted as the root | \(1.5\) reported as \(\sqrt{2}\) | The update is one iteration |
| \(f'=0\) at the guess | Division failure or a huge step | The record assumes \(f'\neq 0\) near the root |
| Branch chosen by shortest formula | A negative physical length | Apply the condition before simplifying further |

## Limits and links

Symbolic software manipulates the expression you built under the assumptions on those symbols. It does not supply missing physics, and a lower operation count is not a verification. Evaluate the checkable motion, the discriminant, and the first Newton update by hand once; those three numbers (\(v=12\), \(\Delta=1\), \(x_1=1.5\)) catch a large class of API mistakes.

The derivative’s meaning is developed in [Derivatives](topic.html?id=derivatives). Numerical arrays and the evaluated grid are [NumPy arrays](topic.html?id=numpy-arrays). Lock the same points in [Testing numerical code](topic.html?id=testing-numerical-code). The functions that wrap `diff` and `subs` follow [Functions and modules](topic.html?id=python-functions-modules).
