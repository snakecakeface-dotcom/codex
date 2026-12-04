---
id: data-center-investment-case
title: Data-center investment case
domain: Data Centers
status: outline
blurb: Assemble a decision-ready, evidence-based case for phased data-center infrastructure
  investment.
tags:
- data-centers
- investment-case
- project-development
- risk
methodologies:
- systems-engineering
- optimization-simulation
- risk-safety
- reliability-methods
- conservation-laws
requires:
- si-units
- systems-engineering-overview
- requirements-interfaces
- reliability-overview
- probability-statistics
- verification-validation
citations:
- cite.datacenter.nist-lcc
- cite.datacenter.doe-design-guide
equations:
- eq.systems.npv_sum
- eq.datacenter.pue
- eq.energy.capacity_factor
- eq.systems.spi
- eq.systems.estimate_at_completion
- eq.datacenter.cuf
- eq.systems.roi
- eq.datacenter.capex_per_mw
- eq.datacenter.tier_availability_idea
- eq.systems.earned_schedule_idea
---

# Data-center investment case

An investment case asks whether a defined project should proceed, what must be true for it to succeed, and what evidence is required before committing capital. It is not a forecast detached from engineering: demand, capacity, availability, energy and thermal performance, interfaces, permits, and delivery risks determine the cash flows. NIST Handbook 135 (`cite.datacenter.nist-lcc`) provides a lifecycle-costing framework; DOE's [Best Practices Guide for Energy-Efficient Data Center Design] (`cite.datacenter.doe-design-guide`) provides facility design context. This outline is a decision pathway, not a site-specific proposal or a claim of actual IRR, ROI, savings, or project viability. Link the [techno-economic analysis](topic.html?id=data-center-techno-economic-analysis), [option optimization](topic.html?id=data-center-option-optimization), and [data-center cooling and heat reuse pathway](topic.html?id=data-center-cooling-heat-reuse).

## Establish the commercial and service proposition

Describe the intended customer, computing service, capacity and ramp profile, location constraints, and evidence for demand. Identify offtake arrangements, contract duration and terms, service-level commitments, price or revenue mechanisms, credit and counterparty exposure, and any mismatch between contract obligations and physical capacity or availability. Treat uncontracted demand, renewals, utilization, and price as assumptions with explicit scenarios, not guaranteed revenue. State who owns and operates each asset and who bears construction, energy, water, performance, and outage risk.

Present the baseline and alternatives on comparable service and lifecycle boundaries. Explain why the preferred option is feasible and preferable under the decision criteria, including reliability, thermal envelope, energy, water, carbon, capacity, land, interconnection, and any heat-reuse sink demand. Include options to defer, stage, resize, or not proceed. Show the trade-offs and constraints, rather than relying on one efficiency or financial metric; the [option optimization](topic.html?id=data-center-option-optimization) topic describes Pareto and sensitivity analysis.

## Show capital, operations, and cash-flow basis

Provide a phased capital schedule linked to scope, design maturity, procurement, construction, commissioning, contingency basis, and expected payment timing. State exclusions and cost-estimate provenance. Include operating costs and resources: energy, water, maintenance, replacement, staffing and specialist support, insurance or other relevant obligations, and end-of-life costs or residual value where substantiated. Define operating responsibility, staffing coverage, training, spares, maintenance access, and supplier support in relation to the service and reliability commitments.

Present project cash flows with transparent timing, currency and price basis, financing and tax treatment if included, discount rate, study period, and explicit assumptions for utilization, demand, energy prices, construction schedule, replacement, and contract performance. Provide base and downside/upside scenarios and sensitivities that identify decision drivers, not just a headline result. Do not assert an actual IRR, ROI, savings, or cost benchmark without traceable site-specific inputs and reviewable calculations. Keep non-monetized impacts such as water availability, carbon exposure, land, and local constraints visible in the decision record. See [data-center techno-economic analysis](topic.html?id=data-center-techno-economic-analysis) for lifecycle boundary and estimate provenance.

## Risks, gates, and evidence

Track permitting and environmental review, utility capacity and interconnection, grid upgrade scope and schedule, local water and discharge conditions, construction logistics, equipment lead times, skilled labor, commissioning, operational reliability, cybersecurity or control interfaces where relevant, and local-partner responsibilities. Assign each risk an owner, evidence basis, trigger, mitigation, residual exposure, and decision consequence. Separate known commitments from assumptions awaiting confirmation; avoid treating utility discussions, preliminary permits, or partner interest as approvals or guarantees.

Use staged decision gates for feasibility, design, execution, and operations. Feasibility should establish demand evidence, site and utility screening, major constraints, credible alternatives, and an initial lifecycle model. Design gates should mature requirements, interfaces, hazard and reliability analyses, estimate basis, permits, contracts, and verification plans. Execution gates should control scope, schedule, procurement, construction quality, commissioning acceptance, and contingency use. Operations gates should verify service, energy and water metering, performance, maintenance readiness, incident response, and ongoing contract and compliance obligations. At each gate, identify the required evidence, independent review, unresolved exceptions, and authority to stop, proceed, or re-scope. Apply [verification and validation](topic.html?id=verification-validation), [reliability engineering](topic.html?id=reliability-overview), [engineering safety](topic.html?id=engineering-safety-overview), and [systems engineering](topic.html?id=systems-engineering-overview) across the lifecycle.
