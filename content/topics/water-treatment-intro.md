---
id: water-treatment-intro
title: Water treatment intro
domain: Environmental
status: outline
blurb: Treatment trains turn variable source water or wastewater into water fit for
  a defined use or discharge.
tags:
- water
- treatment
methodologies:
- transport-phenomena
- conservation-laws
requires:
- environmental-engineering-overview
- mass-balances
citations:
- cite.water-treatment-epa
equations:
- eq.env.reactor_hrt
- eq.chemical.mass_balance
- eq.env.removal_efficiency
- eq.env.bod_removal
- eq.env.hrt_cstr
- eq.env.weir_discharge
- eq.enviro.thod_removal
- eq.enviro.adc_load
- eq.chem.henry_law
- eq.enviro.dilution_ratio
- eq.enviro.streeter_phelps_idea
- eq.enviro.settling_velocity_stokes
- eq.enviro.bod5_idea
- eq.enviro.removal_first_order_reactor
---

# Water treatment: design a train around its endpoint

Treatment is a sequence of physical, chemical, and biological operations chosen for the incoming water and the quality required at the outlet. Drinking-water treatment protects consumers; wastewater treatment protects receiving waters and supports reuse. These goals overlap in engineering methods but are not interchangeable standards. EPA notes that drinking-water rules establish limits for regulated contaminants, while municipal wastewater permits set discharge limits and conditions.

## Drinking water and wastewater

A conventional surface-water drinking-water train may use screening, coagulation and flocculation to aggregate fine particles, sedimentation to remove settleable floc, filtration to capture remaining particles, and disinfection to control pathogens. Source-water quality determines whether this sequence is adequate; dissolved contaminants may need adsorption, ion exchange, membranes, or other treatment. Operators also manage disinfectant residuals, by-products, corrosion, and distribution-system integrity.

Municipal wastewater treatment typically starts with preliminary removal of screenings and grit, followed by primary solids separation and biological treatment. Secondary clarification separates biomass from treated water; additional nutrient removal, filtration, or disinfection may be needed for the permit or reuse target. Sludge and screenings are residual streams requiring their own handling. Collection systems are part of the treatment system: infiltration and wet-weather peak flows can disrupt process performance and contribute to overflows.

## A checkable selection example

Suppose raw water has visible turbidity but testing shows no evidence yet about dissolved contaminants. A settling/filtration train may address particles, but turbidity alone cannot establish that the water is microbiologically safe or chemically compliant. The design sequence is: characterize the source, define the finished-water criteria, conduct treatability testing, select barriers, and set monitoring and response plans. A simple material balance can track solids capture across stages; see [mass balances](topic.html?id=mass-balances). For wastewater, compare influent and effluent loads on the same time basis and include sludge rather than declaring removed mass to have disappeared.

## Boundaries

Treatment performance varies with temperature, flow, pH, competing constituents, equipment condition, and operator practice. Pilot data and regulatory review may be necessary. A unit-process diagram is not a substitute for a site-specific design, validated operating envelope, or applicable drinking-water and discharge requirements.

**Related topics:** [Environmental engineering](topic.html?id=environmental-engineering-overview), [Mass balances](topic.html?id=mass-balances).
