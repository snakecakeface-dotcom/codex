---
id: radioactivity-decay
title: Radioactivity and decay
domain: Nuclear
status: outline
blurb: Relate unstable nuclides, decay constant, activity, and half-life in a simple
  radioactive-decay model.
tags:
- nuclear
- ODE
methodologies:
- lumped-dynamics
- conservation-laws
equations:
- eq.nuclear.exponential_decay
- eq.nuclear.half_life
- eq.nuclear.activity
- eq.nuclear.decay_chain_bateman_idea
- eq.nuclear.decay_constant_half
citations:
- cite.nuclear-nrc-radioactive-decay
requires:
- atomic-nucleus
- ordinary-differential-equations
---

# Radioactivity and decay

## What changes in a decay?

Radioactive decay is a spontaneous transformation of an unstable nuclide into daughter products, with emission of particles or photons in many decay modes. The NRC glossary notes that each isotope in a decay sequence can transform until a stable, less energetic product is reached. Nuclide identity matters: different isotopes of one element can have different stability and decay rates. This follows the [atomic nucleus](topic.html?id=atomic-nucleus) vocabulary of proton and neutron counts.

## Inventory, activity, and half-life

For one species with a constant decay probability per unit time, the number of undecayed nuclei follows the first-order relation in `eq.nuclear.exponential_decay`. The decay constant has units of inverse time. Activity is the rate of disintegrations and is measured in becquerels, where one becquerel is one event per second; for a single nuclide it is proportional to the remaining inventory. Half-life is the time required for that ideal inventory or activity to fall to half its initial value. It characterizes the nuclide, not the starting amount.

## Checkable example

If a sample begins with 800 radioactive nuclei and one half-life passes under the single-species model, about 400 remain on average; after a second half-life, about 200 remain. Individual nuclei decay at random, so a small sample fluctuates around this expectation. A macroscopic sample is usually well represented by the smooth exponential approximation. The half-life alone does not give the activity unless the nuclide's decay constant and inventory are known.

## Limits and applications

Real materials may contain multiple radionuclides, daughter ingrowth, branching decay paths, or changing production and removal. Then coupled balances are needed rather than a single exponential. Activity also does not equal dose: radiation type, energy, geometry, shielding, and exposure determine consequences. In reactor fuel, decay of fission products continues after shutdown and contributes to [decay heat](topic.html?id=decay-heat-intro). Use this simple model for first-order intuition, not radiological safety calculations.

