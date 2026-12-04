---
id: requirements-interfaces
title: Requirements and interfaces
domain: Systems
status: outline
blurb: Translate stakeholder needs into verifiable requirements and explicit interface
  agreements.
tags:
- requirements
- interfaces
methodologies:
- systems-engineering
requires:
- systems-engineering-overview
citations:
- cite.requirements-nasa
equations:
- eq.systems.npv_sum
- eq.systems.requirement_trace
- eq.systems.interface_count
- eq.systems.interface_n2
- eq.systems.requirement_volatility_count
---

# Requirements and interfaces

Requirements turn stakeholder expectations into statements that guide design and make acceptance assessable. A good requirement identifies a necessary capability or constraint, uses unambiguous terms, has a rationale and source, and can be verified by an agreed method. NASA’s systems-engineering guidance treats stakeholder expectations, technical requirements, logical decomposition, and design solutions as iterative and interdependent processes—not a one-way waterfall.

## Make each statement testable

Avoid vague statements such as “the pump shall be efficient” unless efficiency, conditions, and evidence are defined. A stronger form states the measurable variable and operating envelope: “At the specified duty point, the pump assembly shall deliver the required flow against the stated head.” This still needs values, tolerances, fluid properties, instrumentation, and a verification procedure. Identify whether compliance will be shown by test, analysis, inspection, or demonstration; plan evidence before design choices make it difficult to obtain.

Trace each requirement to its source and to derived lower-level requirements, design elements, and verification evidence. Check for conflicts, missing operating modes, feasibility, and unintended implementation constraints. A requirement set should cover nominal behavior, interfaces, environment, safety, maintainability, and abnormal conditions as appropriate.

## Interfaces are part of the design

An interface contract specifies what crosses a boundary: physical dimensions, loads, connectors, signal meanings, units, timing, protocols, fluid properties, responsibilities, and acceptable tolerances. For a sensor-to-controller interface, “temperature” is insufficient; define units, range, update rate, sign convention, fault indication, and behavior on loss of signal. Coordinate interface assumptions across teams and suppliers and control revisions so that compatible components remain compatible.

Changes require impact analysis across linked requirements and interfaces. Traceability helps discover affected tests and downstream elements, but a database link alone does not prove consistency or correctness. See the [systems-engineering overview](topic.html?id=systems-engineering-overview) and [verification and validation](topic.html?id=verification-validation).

**Related topics:** [Systems engineering](topic.html?id=systems-engineering-overview), [Verification and validation](topic.html?id=verification-validation).
