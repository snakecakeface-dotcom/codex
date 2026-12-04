---
id: reactors-intro
title: Chemical reactors intro
domain: Chemical
status: outline
blurb: Ideal CSTR/PFR sizing from rate laws and conversion targets.
tags:
- reactors
- kinetics
methodologies:
- conservation-laws
- transport-phenomena
requires:
- mass-balances
- energy-balances-process
equations:
- eq.chem.cstr_design
- eq.chem.pfr_design
- eq.chem.arrhenius
- eq.chem.damkohler
- eq.chem.ergun
- eq.chem.thiele_modulus
- eq.chem.effectiveness_factor
- eq.chem.residence_time_pfr
- eq.chem.weisz_prater
---

# Chemical reactors intro

Ideal reactor models convert a rate law into equipment volume for a desired conversion. The continuous stirred-tank reactor (CSTR) design equation [eq.chem.cstr_design] assumes perfect mixing so the exit concentration equals the tank concentration. The plug-flow reactor (PFR) integrates the reciprocal rate along conversion [eq.chem.pfr_design].

Temperature dependence often enters through an Arrhenius rate constant [eq.chem.arrhenius]. The Damköhler number [eq.chem.damkohler] compares residence time to reaction time and helps judge whether conversion is residence-limited or kinetics-limited.

## Related

See [mass balances](topic.html?id=mass-balances), [energy balances](topic.html?id=energy-balances-process), and [Fick diffusion](topic.html?id=fick-diffusion).
