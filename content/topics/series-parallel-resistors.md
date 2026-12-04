---
id: series-parallel-resistors
title: Series and parallel resistors
domain: Electrical
status: outline
blurb: Reduce ideal resistor networks by recognizing series and parallel connections,
  and use dividers as checkable applications.
tags:
- circuits
methodologies:
- network-analogy
- circuit-analysis
requires:
- ohms-law
equations:
- eq.elec.resistor_combinations
- eq.elec.ohms_law
- eq.elec.series_resistors
- eq.elec.parallel_resistors
citations:
- cite.electrical-aac-series-resistors
- cite.electrical-aac-parallel-resistors
- cite.electrical-aac-ohms-law
---

# Series and parallel resistors

## Recognize the topology

Components are in series when the same current must pass through each, with no branching node between them. Their voltage drops add. Components are in parallel when both terminals connect to the same two nodes, so their voltages match and branch currents add. These definitions are topological: a drawing's visual alignment does not decide whether elements are series or parallel. Use [Kirchhoff's laws](topic.html?id=kirchhoff-laws) when the connection is not a simple reduction.

For ideal resistors, the equivalent combinations are recorded in `eq.elec.resistor_combinations`. Series resistances add directly; parallel conductances add. This is why an added series resistor increases total resistance, while an added parallel branch decreases it. After reducing a network, use [Ohm's law](topic.html?id=charge-current-voltage) to recover currents or drops.

## Worked check: divider

Connect 2 kΩ and 3 kΩ resistors in series across an ideal 10 V source. The same current, 2 mA, flows through each; their drops are 4 V and 6 V. They sum to the source voltage, and the larger resistor receives the larger share. Put the two resistors in parallel instead: the equivalent is 1.2 kΩ, lower than either branch. Both checks catch common topology and arithmetic mistakes.

## Limits and practice

Equivalent resistance preserves terminal behavior for the network being reduced, not every internal branch value. Resistors are assumed linear and their values independent of temperature and power; real components have tolerance and thermal ratings. Divider formulas also assume the output is unloaded, or that the load has been included in the equivalent network. For larger networks, label nodes and write equations rather than forcing a misleading series/parallel interpretation. The same analysis ideas extend to AC impedances in [impedance](topic.html?id=impedance).

