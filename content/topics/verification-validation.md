---
id: verification-validation
title: Verification and validation
domain: Systems
status: outline
blurb: Verification checks conformance to requirements; validation checks fitness
  for intended use.
tags:
- vv
- testing
methodologies:
- systems-engineering
- computational-workflow
requires:
- requirements-interfaces
- testing-numerical-code
citations:
- cite.requirements-nasa
equations:
- eq.comp.residual_norm
- eq.systems.vv_pass_rate
- eq.systems.requirement_trace
- eq.systems.test_escape_rate
- eq.systems.mttr_def
- eq.systems.coverage_matrix
- eq.systems.defect_density
---

# Verification and validation: two different questions

Verification asks, “Did we build the product right?” It checks whether specified requirements are satisfied. Validation asks, “Did we build the right product?” It checks whether the system, in its intended environment and use, meets stakeholder needs. Both use evidence, but their reference points differ: verification traces to requirements; validation traces to mission goals, operational scenarios, and user expectations.

## Plan evidence against the claim

Choose a method that can establish the claim: test measures behavior under controlled conditions; analysis uses a justified model or calculation; inspection examines a physical or documented attribute; demonstration shows operation in a representative setting. A dimensional requirement may be verified by inspection, while a response-time requirement usually needs a timed test or validated analysis. State the configuration, environment, instrumentation, tolerances, and pass/fail criteria before the activity so results are interpretable.

For a remote water-quality monitor, a bench test can verify that the instrument reports within its accuracy requirement over a specified range. That does not establish validation: users may need reliable alerts through intermittent connectivity, accessible maintenance, and usable data during storms. A field trial against those operational needs provides different evidence. NASA’s design guidance likewise links requirements and design iteration to validation against stakeholder expectations.

## Build the chain of evidence

Map each requirement to a verification method, procedure, result, and disposition. Verify components and interfaces before integration where practical, then test the integrated system; integration can reveal timing, environmental, or interface failures absent at lower levels. Validate prototypes and operational concepts with representative users and scenarios early enough to change the design. Record anomalies and deviations rather than silently treating them as passes.

## Limits

Passing tests only supports the tested configuration and conditions. A model-based analysis depends on model validity, input quality, and uncertainty; an unrepresentative demonstration can miss actual use conditions. Neither activity proves every possible behavior. Reassess when requirements, interfaces, software, suppliers, or operating environments change. See [requirements and interfaces](topic.html?id=requirements-interfaces) and [systems engineering](topic.html?id=systems-engineering-overview).

**Related topics:** [Requirements and interfaces](topic.html?id=requirements-interfaces), [Systems engineering](topic.html?id=systems-engineering-overview).
