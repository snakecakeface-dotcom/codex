---
id: testing-numerical-code
title: Testing numerical code
domain: Coding
status: outline
blurb: Test scientific software against mathematical properties, tolerances, and independent
  evidence.
tags:
- testing
- pytest
methodologies:
- numerical-approximation
requires:
- python-functions-modules
- numerical-methods
citations:
- cite.topic-pytest-docs
equations:
- eq.coding.relative_error
- eq.coding.machine_epsilon_idea
- eq.coding.newton_raphson
- eq.coding.floating_ulp
- eq.comp.condition_number
- eq.coding.unit_test_pass_rate
- eq.coding.test_suite_duration
---

# Testing numerical code

Numerical software can produce plausible answers despite defects in formulas, indexing, units, boundary handling, or floating-point assumptions. Tests make expected behavior explicit and help detect regressions when code changes. A useful test suite combines small examples with general properties and independent reference values; no single test style establishes that a model is correct.

## Exact checks and tolerances

Use exact equality for discrete results or exactly representable values when appropriate. For floating-point calculations, compare with a documented tolerance because rounding and algorithmic error make exact equality unreliable. Choose absolute tolerance for errors that matter near zero and relative tolerance when acceptable error should scale with the result magnitude. Set tolerances from the application’s accuracy requirement and expected numerical error, not merely wide enough to make a failing test pass.

## Checkable test design

For a function that converts a length from centimetres to metres, test a known conversion, zero, and an invalid or unsupported input if the interface defines one. For a numerical solver, test a case with a known solution, refine the grid and check the expected trend, and verify a conservation or symmetry property when the model implies it. Parameterize tests over several inputs so boundary cases are not forgotten. Keep fixtures and setup simple, and ensure tests are deterministic unless variation is itself under test.

## What tests cannot prove

A test checks selected behavior under selected conditions. A published reference may use different conventions, units, or approximations; document these before comparing. Avoid regression tests that merely freeze a questionable output. Separate software verification (did the code implement its intended method?) from validation (does the method represent reality well enough for its use?). pytest supports ordinary assertions, test discovery, parametrization, and fixtures. Link results to [Python functions and modules](topic.html?id=python-functions-modules), [probability and statistics](topic.html?id=probability-statistics), and [Git basics](topic.html?id=git-basics).

Property-based checks can test invariants across many inputs, such as monotonicity or conservation, while metamorphic checks compare outputs after a transformation that should preserve or predictably change the result. These approaches are helpful when no exact answer is known for every input. Keep failures reproducible by reporting parameters and random seeds, and retain the smallest failing case so the defect can be investigated.

Test failure messages should show expected and actual values, units, and relevant parameters. Separate unit tests for small functions from integration tests that exercise file, database, or tool boundaries. Run tests with warnings visible and include edge cases such as empty arrays, zero denominators, or extreme magnitudes when the documented domain permits them. This turns numerical reliability into a routine practice rather than a final check.
