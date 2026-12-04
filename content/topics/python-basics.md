---
id: python-basics
title: Python basics
domain: Coding
status: outline
blurb: Use Python values, expressions, data structures, and control flow to express
  calculations.
tags:
- python
methodologies:
- computational-workflow
requires:
- algebra-essentials
citations:
- cite.topic-python-tutorial
equations:
- eq.coding.relative_error
- eq.coding.rmse
- eq.coding.big_o_sort
- eq.coding.hash_load_factor
- eq.coding.big_o_hash
- eq.coding.broadcast_shape
- eq.coding.regex_backtrack_idea
---

# Python basics

Python is a general-purpose language used for scripts, analysis, and engineering workflows. A variable name refers to an object; values have types that determine available operations. Integers represent whole numbers, floating-point values approximate real numbers, strings hold text, and booleans represent true or false conditions. Lists and tuples collect ordered values, while dictionaries associate keys with values. Learning which structure expresses the data clearly is more important than memorizing syntax.

## Expressions and control flow

An expression computes a value; an assignment binds that value to a name. Comparisons and Boolean logic support decisions with `if` and `elif`. `for` loops iterate over items in a sequence or other iterable, while `while` loops continue as long as a condition remains true. Prefer direct iteration when possible, and make loop termination conditions clear. Use functions for reusable operations as described in [functions and modules](topic.html?id=python-functions-modules).

## Checkable example

Suppose a list contains three measured lengths in millimetres. A loop can inspect each value and flag any measurement below a chosen minimum. Check the list length and units before interpreting the flags; comparing the numeric values to a threshold expressed in metres would be a logic error even if the code runs. A small hand-worked input with one value below and one above the threshold makes a useful check that both branches execute as intended.

## Errors and limits

Python’s dynamic typing is convenient, but an expression that is syntactically valid may still encode the wrong engineering operation. Floating-point arithmetic has finite precision, and equality comparisons on computed decimal values may not behave as exact arithmetic suggests. Validate external input, handle expected exceptions at clear boundaries, and use descriptive names and comments for assumptions rather than narrating obvious syntax. The official Python tutorial is a programmer-oriented introduction to expressions, data types, control flow, and core language features.

For numeric arrays, see [NumPy](topic.html?id=numpy-arrays); for units, see [Pint](topic.html?id=pint-units).

Use a virtual environment to keep project dependencies separate, and record how to recreate the environment for collaborators. Name values according to their engineering meaning rather than short symbols that only make sense locally. When a calculation is unfamiliar, split it into small expressions and inspect intermediate values with units; this is easier to debug than one long expression with hidden assumptions.

Use comments to explain why a threshold, conversion, or approximation is chosen, not to restate the operation. Keep inputs separate from calculations so the same program can be applied to another dataset without editing source code. For larger workflows, add tests for the underlying functions and keep interactive exploration separate from repeatable production steps.
