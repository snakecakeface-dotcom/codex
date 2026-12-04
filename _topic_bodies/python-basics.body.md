# Python basics

Python names refer to objects. Integers, floats, strings, and booleans are the values most engineering scripts start with. Lists and tuples hold ordered items. Dictionaries map keys to values. This article answers how expressions and control flow encode a check, how floating results should be compared, what a hash table’s load factor is claiming, and which attached formulas are about arrays or scanners rather than the language core. Syntax that runs is not the same as a calculation in the right units.

The official tutorial is the language reference for expressions, types, and control flow. The notes below are the engineering layer on top of that tutorial: units, tolerances, and the cost bounds that show up as soon as a script touches a table of measurements.

## Names, collections, and branches

An expression produces a value. An assignment binds that value to a name. `if` and `elif` select a branch from comparisons and Boolean operators. `for` walks an iterable. `while` repeats while a condition stays true, so the condition needs a visible way to become false. Prefer iterating the items themselves when you do not need the index.

A list is the right container for a sequence you will grow or reorder. A tuple is the right container for a fixed record, such as a point. A dictionary is the right container when the lookup key is an identifier, a tag, or a rounded bin, not a position. Choosing a list of pairs and scanning it is correct and slow in a way you should recognize once the table is large. Choosing a dictionary makes the key explicit.

Dynamic typing will run an expression that is the wrong engineering operation. A length in millimetres compared with a threshold in metres is a Boolean result. It is the wrong Boolean. Names that carry the unit (`length_mm`, `minimum_mm`) make that mismatch visible in the comparison itself.

## A threshold on three lengths

**Checkable example.** `lengths_mm = [12, 8, 15]` and `minimum_mm = 10`. A loop that flags values strictly below the minimum flags only `8`, at index 1. The list length is 3. Both branches occur: 12 and 15 are at or above the threshold, 8 is below. Expected flags: one failure.

The same numbers with `minimum_m = 0.01` and a comparison of each millimetre value against `0.01` flag nothing, because 8, 12, and 15 are all greater than 0.01. The code runs. The unit mix is the defect. Convert first. A linear scale into SI, applied to the millimetre magnitudes with factor \(0.001\), yields metres \(0.012,\ 0.008,\ 0.015\). Against \(0.01\,\mathrm{m}\) the middle value is still the only failure. The flag returns. The conversion belongs in the code, not in the reader’s head.

If a reference length for the short item is \(8.0\,\mathrm{mm}\) and a computed length is \(8.2\,\mathrm{mm}\), the relative error needs a nonzero reference:

$$
e_{\mathrm{rel}}=\frac{\lvert x-\hat{x}\rvert}{\lvert x\rvert}
$$

[eq.coding.relative_error]. With \(x=8.0\) and \(\hat{x}=8.2\), \(e_{\mathrm{rel}}=0.025\). The assumption is \(x\neq 0\). A reference of zero is outside the formula; use an absolute tolerance there and say so.

Three estimates against three references use RMSE when the units match:

$$
\mathrm{RMSE}=\sqrt{\frac{1}{n}\sum_{i=1}^{n}(y_i-\hat{y}_i)^{2}}
$$

[eq.coding.rmse]. Let the references be \(12,\ 8,\ 15\) and the estimates \(12,\ 8.2,\ 15\). One nonzero residual, \(0.2\). Mean square is \(0.04/3\). \(\mathrm{RMSE}=\sqrt{0.04/3}\approx 0.115\,\mathrm{mm}\). Relative error described the one bad point against its own reference. RMSE describes the set. Report both with their units, or with the statement that relative error is dimensionless.

## Dictionaries and ordering

A hash table with \(n\) stored keys and a static slot count \(m\) has load factor

$$
\alpha=\frac{n}{m}
$$

[eq.coding.hash_load_factor]. Eight keys in sixteen slots give \(\alpha=0.5\). Under simple uniform hashing the average lookup cost is

$$
T_{\mathrm{lookup}}=O(1+\alpha)
$$

[eq.coding.big_o_hash]. At \(\alpha=0.5\) that is \(O(1.5)\), a constant-time claim with a load penalty, not a promise about one unlucky key. The static-\(m\) assumption fails if the table resizes and you keep quoting the old \(m\). Python’s dict resizes; if you need this formula, state the \(m\) you assumed. The practical engineering use is to recognize that repeated scans of a list of pairs are a different algorithm from a dict lookup, and to put identifiers in a dict when you actually look them up.

Comparison sorting has a lower bound in the comparison model:

$$
T(n)=\Omega(n\log n)
$$

[eq.coding.big_o_sort]. For \(n=8\), \(n\log_2 n = 24\). That is a lower-bound idea, not a prediction that a given `sorted` call performs 24 comparisons. Algorithms that are not comparison sorts sit outside the assumption. Use the bound to avoid promising a linear comparison sort of a large sample, not to timestamp a script.

## Scanning text

A naive scan of a text of length \(n\) for a pattern of length \(m\) is

$$
T(n,m)=O(nm)
$$

[eq.coding.regex_backtrack_idea]. The assumption is the naive algorithm. A pattern of length 3 over a 100-character log line is \(O(300)\) work under that algorithm. The record is a naive scan bound. Catastrophic backtracking on a carefully hostile pattern is a different failure mode; this \(O(nm)\) expression does not measure it. The practical rule in a data loader is still simple: compiled patterns and anchors on structured lines, and a test with a long line that must finish. Log parsers that hang are a workflow failure even when the average line is short.

Array element count is a neighbor of this language article. \(N=\prod_i n_i\) counts elements of a dense rectangular array [eq.coding.broadcast_shape]. A Python list has a length, not that product, unless you built a rectangular numeric block on purpose. The formula is attached here as a neighbor of list-of-lists code that is about to become an array.

## Environments and structure

A virtual environment keeps this script’s packages off another project’s packages. Record how to recreate it. Keep inputs (the list of lengths, the path to a file) separate from the loop so the next dataset does not require an edit in the branch condition. Comments should say why a threshold is 10 mm or why a factor is \(0.001\), not restate that a loop is a loop.

Exceptions belong at the boundary where external text becomes a number. A failed parse is a message that names the field. A bare exception on a stack of conversions is hard to tie back to the 8 mm item. Small scripts can still separate “read,” “convert,” “decide,” and “report.” Functions are the next step once any of those pieces is reused; until then, names and a single path through the file are enough.

| Failure | Observable result | What to change |
|---|---|---|
| Threshold in metres, data in millimetres | No flags on `[12, 8, 15]` versus `0.01` | Convert, then compare; the checkable case expects one flag |
| Relative error with \(x=0\) | Division by zero | Outside [eq.coding.relative_error]; use an absolute check |
| RMSE across mixed units | A single “error” that is not a length | [eq.coding.rmse] assumes comparable units |
| Load factor with a resized table | \(\alpha\) quoted from the original \(m\) | The record assumes static \(m\) |
| Lower bound read as a timer | A claim that sorting eight items takes 24 steps | [eq.coding.big_o_sort] is a comparison-model bound |
| Naive-scan bound read as backtracking cost | A hang that \(O(nm)\) did not predict | The assumption is the naive algorithm |
| List-of-lists treated as \(N=\prod n_i\) | A ragged table with no single \(n_i\) | That product is the dense-array neighbor |

## Limits and links

Python will evaluate the expression you wrote. Floats are finite precision, so equality against a computed decimal is a weak test. The pass or fail of a threshold check should be asserted on a hand-worked list, including one value on each side, before the script is pointed at a plant export.

Continue in [Functions and modules](topic.html?id=python-functions-modules) once an operation is reused. Numeric blocks are [NumPy arrays](topic.html?id=numpy-arrays). Unit objects are [Unit-safe quantities with Pint](topic.html?id=pint-units). Tolerances on the RMSE and the relative error are [Testing numerical code](topic.html?id=testing-numerical-code).
