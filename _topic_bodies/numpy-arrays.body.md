# NumPy arrays

NumPy’s `ndarray` stores a rectangular block of one element type and runs operations over the whole block. A Python list of lists can hold the same numbers and will not give you shape-aware arithmetic, views, or a contiguous typed buffer. This article answers how shape, dtype, and indexing define a result; how a matrix product differs from element-wise multiplication; how element count and byte size are computed; what the machine-epsilon statement is actually claiming; and where broadcasting and cache rates are easy to misread.

`shape` is the length of each axis. `ndim` is the number of axes. `dtype` is the element type. Those three are part of the meaning of the calculation. A wrong axis is a wrong engineering quantity that still prints with several decimals.

## Layout, indexing, and views

Indexing starts at zero. On a two-dimensional array the first index selects a row and the second a column, in the default layout. A slice often returns a view: a window onto the same buffer. Writing into the view writes the original. A copy is a separate buffer; use one when a later step must not mutate the source. The bug this causes looks like a function that “sometimes” changes its input, depending on whether the caller passed a slice.

Integer dtypes and floating dtypes do not share range or precision. Casting a float reduction to an integer dtype drops the fraction. Casting a wide integer through a narrow dtype wraps or saturates according to the cast rules, and the byte size changes. Missing data has to be an explicit policy. An ordinary float array will not invent a masked value for a blank cell in a file; a NaN that enters the mean will poison the mean unless you exclude it on purpose.

## A 3 by 4 block of readings

**Checkable example.** Three locations, four samples each:

$$
\begin{bmatrix} 1 & 2 & 3 & 4 \\ 5 & 6 & 7 & 8 \\ 9 & 10 & 11 & 12 \end{bmatrix}
$$

The array shape is `(3, 4)`. The mean along axis 1 is one value per location: \(2.5,\ 6.5,\ 10.5\), shape `(3,)`. The mean along axis 0 is one value per sample column: \(5,\ 6,\ 7,\ 8\), shape `(4,)`. A transpose swaps those interpretations. If a transposed load makes the “per location” mean suddenly have four entries, the axis index was left unchanged against a new layout. Fix the layout or the axis argument after you print `shape`, not after the plot “looks smoother.”

Element count of a dense rectangular array is the product of the axis lengths:

$$
N=\prod_i n_i
$$

[eq.coding.broadcast_shape]. Here \(N=3\times 4=12\). The assumption is a dense rectangular array. This product counts stored elements. It does not state NumPy’s broadcasting alignment rule; that rule is a neighbor of this size formula, and a compatible broadcast can pair the wrong samples while leaving \(N\) for each input unchanged.

Byte size of a dense contiguous array is

$$
B=N\cdot s
$$

[eq.coding.astype_bytes], with \(s\) the element size in bytes. For `float64`, \(s=8\), so the 12-element block is \(B=96\) bytes if it is contiguous and dense. A view does not allocate another 96 bytes. A copy does. A `float32` cast of the same logical array has \(s=4\) and \(B=48\), and it is a different precision, not a free compression of the same values.

## Matrix product versus element-wise work

The entry of a matrix product, when the inner dimensions match, is

$$
(AB)_{ij}=\sum_{k}A_{ik}B_{kj}
$$

[eq.math.matrix_multiply]. Take

$$
A=\begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix},\quad
B=\begin{bmatrix} 5 & 6 \\ 7 & 8 \end{bmatrix}.
$$

Then \((AB)_{00}=1\cdot 5+2\cdot 7=19\), \((AB)_{01}=1\cdot 6+2\cdot 8=22\), \((AB)_{10}=3\cdot 5+4\cdot 7=43\), \((AB)_{11}=3\cdot 6+4\cdot 8=50\). The product is \(\begin{bmatrix} 19 & 22 \\ 43 & 50 \end{bmatrix}\). Element-wise multiplication on the same arrays is \(\begin{bmatrix} 5 & 12 \\ 21 & 32 \end{bmatrix}\). Both calls succeed. They implement different mathematics. A stiffness or a coordinate transform needs the product. A per-channel scale needs the element-wise product.

Schoolbook multiplication of \(n\times n\) matrices does cubic work:

$$
T(n)=\Theta(n^{3})
$$

[eq.coding.complexity_matmul], under the schoolbook algorithm. Faster algorithms exist; this record does not describe them. A pair of nested Python loops over the rows and columns of one \(n\times n\) array, with constant work in the body, is a different bound:

$$
T(n)=\Theta(n^{2})
$$

[eq.coding.complexity_loop]. The assumption is constant work per inner iteration. A loop body that itself multiplies \(n\times n\) matrices is not constant work, and the quadratic record does not apply to that body. Use the record that matches the algorithm you actually run. Timing one laptop on one size is not the \(\Theta\) statement; it is a measurement on a cache hierarchy.

## Precision and cache

The machine-epsilon idea is the teaching statement that a small enough positive \(\varepsilon\) stops changing one when it is added:

$$
1+\varepsilon\neq 1\quad(\varepsilon\approx\varepsilon_{\mathrm{mach}})
$$

[eq.coding.machine_epsilon_idea]. The assumption is a floating-point model used as a teaching statement. It is not a formula for the gap between every pair of floats, and it is not a license to compare engineering results with `==` against a real that is not exactly representable. Values near 1 lose the bits below that scale. A residual of \(10^{-16}\) on a quantity of order 1 may be roundoff. The same residual on a quantity of order \(10^{-12}\) may be the whole answer. Scale the comparison to the quantity, in tests, rather than printing more digits.

Cache behavior on a defined window is a hit rate

$$
h=\frac{N_{\mathrm{hit}}}{N_{\mathrm{hit}}+N_{\mathrm{miss}}}
$$

[eq.coding.cache_hit_rate]. Eighty hits and twenty misses give \(h=0.8\). The assumption is a defined cache policy and window. A vectorized reduction that walks memory in contiguous order tends to raise hits relative to a Python loop that gathers scattered elements. The rate is still a property of that window, not a guarantee that a shorter expression is faster. Measure the array size you care about. A 96-byte block fits in any cache; the hit rate on that block does not predict a multi-gigabyte field.

## How array code fails

| Failure | Symptom | Check |
|---|---|---|
| Mean on the wrong axis | Three location-means become four numbers after a transpose | Print `shape` and the expected output length |
| View mutated later | An input array changes inside a function that only “read” a slice | Copy when the callee must own the data |
| Element-wise product used for \(AB\) | \(\begin{bmatrix} 5 & 12 \\ 21 & 32 \end{bmatrix}\) where the product should be \(\begin{bmatrix} 19 & 22 \\ 43 & 50 \end{bmatrix}\) | Compare one entry against [eq.math.matrix_multiply] |
| Broadcast pairs the wrong samples | Shapes are compatible and the values are nonsense | The size product will not catch this; it is the neighbor noted above |
| Dtype cast | A mean of 2.5 stored as an integer 2 | Check `dtype` before and after the cast, and \(B=N\cdot s\) |
| Equality on floats | A test fails on the last bit | Compare with a tolerance scaled to the magnitude |
| Hit rate quoted with no window | \(h=0.8\) from an unknown counter | State the policy window required by [eq.coding.cache_hit_rate] |
| Schoolbook \(\Theta(n^3)\) quoted for a library GEMM | The timing does not follow \(n^3\) | The record assumes the schoolbook algorithm |

Ordinary arrays do not carry physical units. A `(3, 4)` block of lengths in millimetres and a `(3, 4)` block of temperatures are indistinguishable to the multiply. Document the unit and the axis meaning beside the shape, or attach units at the boundary with a quantity library and convert to a bare array only where the numeric routine requires it.

## Limits and links

Shape is not semantics. Two arrays with shape `(3, 4)` can be different quantities or different axis orders. The element-count formula assumes a dense rectangle. The byte formula assumes a dense contiguous buffer. The cubic and quadratic bounds assume schoolbook multiplication and constant inner work. The epsilon statement is a teaching claim about addition near 1.

Plot the arrays in [Matplotlib plotting](topic.html?id=matplotlib-plotting). Attach units in [Unit-safe quantities with Pint](topic.html?id=pint-units). The product definition sits with [Linear algebra](topic.html?id=linear-algebra). Build the surrounding functions in [Functions and modules](topic.html?id=python-functions-modules), and lock shapes in [Testing numerical code](topic.html?id=testing-numerical-code).
