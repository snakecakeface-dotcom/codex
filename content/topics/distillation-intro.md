---
id: distillation-intro
title: Distillation intro
domain: Petrochemical
status: outline
blurb: Use vapor–liquid equilibrium and staged contact to separate volatile mixtures.
tags:
- distillation
- vle
methodologies:
- transport-phenomena
- property-models
requires:
- petrochemical-overview
- ideal-gas
- mass-balances
citations:
- cite.petroleum-eia
equations:
- eq.petro.raoult_law
- eq.petro.relative_volatility
- eq.petro.fenske
- eq.petro.k_value
- eq.petro.material_balance_column
- eq.petro.antoine
- eq.chem.henry_law
- eq.petro.reflux_ratio
- eq.petro.tray_efficiency
- eq.petro.rachford_rice
- eq.petro.heat_of_vaporization_balance
- eq.petro.wallace_ideal_stage
- eq.petro.mccabe_thiele_step
- eq.petro.underwood_min_reflux
- eq.petro.k_factor_wilson
---

# Distillation: volatility, contact, and energy

Distillation separates a liquid mixture by repeatedly contacting vapor and liquid so that the phases exchange components. At a given pressure, vapor–liquid equilibrium (VLE) describes the compositions that can coexist. For a binary mixture in which component A is more volatile than B, equilibrium vapor is generally richer in A than the contacting liquid. A column uses this difference across trays or packing: rising vapor meets descending liquid, while a reboiler supplies vapor and a condenser removes overhead heat and product.

## A staged picture

Consider a binary feed with 40 mol% A and 60 mol% B. If equilibrium data at the operating pressure show the vapor above a feed stage is richer in A than the liquid, repeated vapor-liquid contacts can enrich the overhead in A and leave the bottom richer in B. This direction-of-change argument is a check, not a design calculation: purity depends on feed state, reflux, boil-up, pressure, number and efficiency of stages, and heat losses. Reflux returns part of condensed overhead liquid to the column, increasing internal contact and often improving separation at the cost of additional reboiler and condenser duties.

The total and component material balances must close around the column and its products; see [mass balances](topic.html?id=mass-balances). Energy balances matter because vaporization and condensation require substantial heat transfer. For preliminary intuition, a relative-volatility picture is useful, but accurate work requires appropriate mixture thermodynamics and validated VLE data rather than assuming ideal behavior.

## Design boundaries

Azeotropes, close-boiling mixtures, nonideal liquid phases, pressure sensitivity, heat integration, flooding, weeping, foaming, and maldistribution can change achievable performance. A conventional column may be unsuitable for thermally sensitive materials or mixtures with difficult phase behavior. Distillation is also energy intensive; alternative separations or heat-pump and heat-integration schemes may be preferable. This introduction supplies the mental model, not stage sizing, relief design, or operating limits.

**Related topics:** [Petrochemical overview](topic.html?id=petrochemical-overview), [Mass balances](topic.html?id=mass-balances).
