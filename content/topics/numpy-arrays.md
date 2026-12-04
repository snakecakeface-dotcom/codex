---
id: numpy-arrays
title: NumPy arrays
domain: Coding
status: outline
blurb: Organize homogeneous numeric data for efficient, vectorized computation.
tags:
- numpy
methodologies:
- linear-algebra-methods
requires:
- python-functions-modules
- linear-algebra
citations:
- cite.topic-numpy-beginners
equations:
- eq.math.matrix_multiply
- eq.coding.complexity_matmul
- eq.coding.machine_epsilon_idea
- eq.coding.complexity_loop
- eq.coding.broadcast_shape
- eq.coding.astype_bytes
- eq.coding.cache_hit_rate
---

# NumPy arrays

NumPy’s central data structure, `ndarray`, stores homogeneous elements in a fixed rectangular shape and provides operations over entire arrays. Compared with Python lists, arrays are designed for efficient numerical work on large collections of values. An array’s `shape` gives its size along each axis, `ndim` counts axes, and `dtype` identifies the element type. Those attributes are part of the calculation’s meaning: shape mismatches often reveal that data were arranged or combined incorrectly.

## Indexing and operations

Indexing starts at zero. In a two-dimensional array, the first index selects a row and the second selects a column. Slices often return views sharing the original data rather than independent copies, so changes through a view can modify the source array. Element-wise operations apply to corresponding values; matrix multiplication is a distinct operation with linear-algebra semantics. Broadcasting lets compatible shapes interact without manually copying values, but it should be used only when the resulting alignment is intended.

## Checkable example

Represent three measurement locations, each with four sensor readings, in an array of shape `(3, 4)`. The mean along axis 1 produces one mean per location, so the result has three entries; the mean along axis 0 produces one mean per sensor, so it has four. Check those expected output shapes before interpreting the values. If a transposed input gives different results, inspect the data layout rather than changing the axis argument until the answer looks plausible.

## Scope and reliability

NumPy makes numerical operations concise but does not attach physical units to ordinary numeric arrays, and it will not decide whether an operation is scientifically meaningful. Integer and floating-point dtypes have different ranges and precision; conversion can lose information. Be explicit about missing values, overflow, and array copies when those matter. The official beginner guide covers arrays, attributes, indexing, and operations. Continue to [Matplotlib plotting](topic.html?id=matplotlib-plotting), [Pint units](topic.html?id=pint-units), and [linear algebra](topic.html?id=linear-algebra).

Array shape is not a substitute for semantic metadata: two arrays with identical dimensions can represent different quantities or axis order. Document the meaning and units of each axis, and use named variables or small helper functions to make transformations explicit. When performance matters, vectorize operations where it improves clarity, but benchmark representative data before assuming that a concise array expression is faster.

When combining arrays, check whether broadcasting aligns trailing dimensions as intended; a technically compatible shape can still pair the wrong observations. Use explicit reshaping or axis arguments when they improve readability, and test the output shape with a small hand-checkable array. This is particularly important when mixing vectors, batches, and multi-channel measurements in one calculation.
