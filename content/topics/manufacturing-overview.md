---
id: manufacturing-overview
title: Manufacturing overview
domain: Manufacturing
status: outline
blurb: Process families, tolerance stacks, and production system views.
tags:
- manufacturing
- overview
methodologies:
- manufacturing-process
- systems-engineering
requires:
- si-units
- algebra-essentials
citations:
- cite.civilmaterials.nist_am
equations:
- eq.mfg.mrr_turning
- eq.mfg.process_capability_cpk
- eq.mfg.tolerance_stack_rss
- eq.mfg.oee
- eq.mfg.mrr_milling
- eq.mfg.cycle_time
- eq.mfg.taylor_tool_life
- eq.mfg.feed_rate
- eq.mfg.surface_roughness_ra
- eq.mfg.scrap_cost
- eq.mfg.eoq
- eq.mfg.takt_time
---

# Manufacturing overview

Manufacturing transforms feedstock into products with specified geometry, properties, and quality. Process families include casting and molding, forming, machining, joining, additive fabrication, and surface treatment. Each has characteristic ranges of material compatibility, shape complexity, production rate, dimensional accuracy, tooling cost, and waste. The best route depends on both the product and its expected production system.

## From part to production

Start with functional requirements and critical characteristics, then select a feasible material-process combination. Consider tooling and setup, cycle time, changeover, inspection, worker safety, energy, supply chain, and end-of-life. A tolerance must be achievable and measurable; tightening it can increase process cost and scrap without improving function.

**Example.** A low-volume metal housing with an intricate internal passage might justify additive manufacture or a multipart casting, while a high-volume simple housing may favor a mold or die process. Compare total cost and inspection needs, not just machine time. A pilot run can expose variation and bottlenecks before volume commitment.

## Limits and links

Actual capability depends on equipment, material, operator, tooling, and controls. Process selection should be validated with representative production trials and a documented quality plan. See [Additive manufacturing intro](topic.html?id=additive-manufacturing-intro) and [Process capability](topic.html?id=process-capability).
