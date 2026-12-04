---
id: python-functions-modules
title: Functions and modules
domain: Coding
status: outline
blurb: Package reusable operations behind clear interfaces and imports.
tags:
- python
methodologies:
- calculus-foundations
- computational-workflow
requires:
- python-basics
citations:
- cite.topic-python-modules
equations:
- eq.coding.complexity_matmul
- eq.coding.big_o_sort
- eq.math.matrix_multiply
- eq.coding.complexity_loop
- eq.coding.cache_hit_rate
---

# Functions and modules

A function gives a reusable name to a computation with inputs and, commonly, a returned result. Its parameters form an interface: callers supply arguments, while the implementation handles the calculation. A useful engineering function states what each input means, its units and valid range, and what the output represents. Prefer returning values over printing them so the result can be tested, combined, plotted, or passed to another function.

## Organizing code

A Python module is a file containing definitions that can be imported elsewhere. Put related, reusable functions in a module, and keep execution-specific input/output in a small driver. Imports make dependencies visible; importing a module is generally clearer than importing every name into the current namespace. A main guard lets a file act as both an importable module and a directly run script without executing its command-line behavior on import.

## Checkable example

Imagine a function that converts a temperature difference from degrees Celsius to kelvins. Give it one parameter whose name communicates that it is a difference, return the converted value, and test a zero difference and a nonzero difference. If the function instead handles absolute temperatures, document that distinct operation and account for offsets; the same arithmetic does not apply to both cases. This small distinction shows why interface meaning matters as much as function syntax.

## Maintainability and links

Keep functions focused, avoid hidden global state, and raise a clear error for inputs outside the documented domain. A module should not perform an expensive calculation or modify files merely because another module imports it. The Python tutorial explains definitions, modules, imports, packages, and execution as scripts. These practices make scientific code easier to test with [testing numerical code](topic.html?id=testing-numerical-code) and reuse in [NumPy arrays](topic.html?id=numpy-arrays), [SymPy](topic.html?id=sympy-symbolic), and [harness calls](topic.html?id=calling-engineering-harness).

Function signatures should make required inputs explicit and avoid mutable default values that persist across calls. Document side effects such as file access or random-number use. A pure function, whose output depends only on its inputs and that does not change external state, is especially easy to test and reuse. Keep package structure simple until the project’s imports and distribution needs justify additional packaging machinery.

Use docstrings to state purpose, parameter meaning, return values, units, and relevant exceptions. Names such as `flow_rate_m3_s` make unit expectations visible, while a generic `value` does not. Separate input parsing from the numerical kernel where possible: the kernel can then receive validated values and be tested without requiring files, a user interface, or the harness.
