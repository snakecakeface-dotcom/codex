---
id: systems-engineering-overview
title: Systems engineering overview
domain: Systems
status: outline
blurb: Lifecycle processes turn stakeholder needs into integrated, verified systems.
tags:
- systems
- overview
methodologies:
- systems-engineering
requires:
- si-units
citations:
- cite.requirements-nasa
equations:
- eq.systems.npv_sum
- eq.systems.earned_value_cpi
- eq.systems.requirement_trace
- eq.systems.vv_pass_rate
- eq.systems.interface_count
- eq.systems.spi
- eq.systems.estimate_at_completion
- eq.systems.earned_schedule_idea
---

# Systems engineering across a lifecycle

Systems engineering coordinates the technical work needed to deliver a system that meets stakeholder needs within constraints. It is valuable when a solution combines interacting hardware, software, people, facilities, operations, and suppliers. The system boundary and intended use must be explicit: a component can meet its own specification while the integrated system fails its mission.

## From need to verified product

The work begins by eliciting stakeholder expectations, mission objectives, constraints, and measures of success. Engineers translate these into technical requirements, decompose the system into functions and elements, define interfaces, evaluate architectures, and integrate a design. NASA describes these design processes as iterative and recursive: proposed architecture, concept of operations, and derived requirements are repeatedly checked for consistency and validated against stakeholder expectations.

As an example, a remote water-monitoring system needs more than a sensor. The team must define what decisions the data support; specify sampling, accuracy, uptime, communications, power, enclosure, maintenance, and cybersecurity needs; allocate functions across sensing, telemetry, and software; then test the integrated chain under realistic conditions. See [requirements and interfaces](topic.html?id=requirements-interfaces) for testable statements and boundary contracts.

Verification asks whether each requirement is met by the realized product; validation asks whether the system fulfills intended use and stakeholder needs. Both should inform design early, not be left to a final acceptance event. Technical risk, schedule, cost, configuration, and change management provide cross-cutting control of the work.

## Iteration, evidence, and limits

Decomposition and integration occur at multiple levels. Lower-level requirements inherit constraints from their parent and create new verification obligations. When assumptions change, trace impacts through interfaces, analyses, and tests. A baseline is a controlled reference, not proof that the design is correct.

Systems engineering does not prescribe one lifecycle model or guarantee success. Scale process rigor to technical novelty, consequence, complexity, and project context. Record rationale and evidence, include operations and maintenance perspectives, and revisit decisions as new information arrives. See [verification and validation](topic.html?id=verification-validation) for the evidence distinction.

**Related topics:** [Requirements and interfaces](topic.html?id=requirements-interfaces), [Verification and validation](topic.html?id=verification-validation).
