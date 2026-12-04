---
id: electrical-power
title: Electrical power and energy
domain: Electrical
status: outline
blurb: Interpret instantaneous and average electrical power, sign, and energy transfer
  in circuits.
tags:
- power
methodologies:
- circuit-analysis
- conservation-laws
requires:
- ohms-law
equations:
- eq.elec.electrical_power
- eq.elec.ohms_law
- eq.math.rms
- eq.energy.electrical_energy
- eq.elec.three_phase_power
- eq.elec.power_factor
- eq.elec.transformer_ratio
- eq.elec.rms_sine
- eq.elec.power_triangle
- eq.elec.joule_heating
- eq.elec.power_factor_correction
citations:
- cite.electrical-aac-power
- cite.electrical-aac-ohms-law
---

# Electrical power and energy

## Rate of energy transfer

Electrical power tells how quickly energy is transferred. With the passive sign convention—current enters the terminal marked positive for voltage—the instantaneous power absorbed by an element is recorded in `eq.elec.electrical_power`. A positive value means the element absorbs energy at that instant; a negative value means it supplies energy to the rest of the network. The sign is meaningful only when the voltage polarity and current direction are explicit.

For a resistor obeying [Ohm's law](topic.html?id=charge-current-voltage), the power law can be expressed in forms involving resistance, voltage, or current. Use a form whose inputs are known, but do not apply a resistor-specific form to a general device. Energy over an interval is obtained by integrating instantaneous power; constant power over a duration gives energy equal to power multiplied by time. The SI units check is watts equal joules per second.

## Example

A 12 V source drives 0.5 A into a load under the passive convention. The load absorbs 6 W. If that operating point remains constant for 10 minutes, it receives 3600 J, or 1 Wh. For a source whose current reference enters its positive terminal while it delivers current, the computed power is negative: that is a sign convention result, not a negative physical energy store.

## AC power and measurement

For a sinusoidal voltage and current, instantaneous power varies through the cycle. Average power depends on their phase relationship; multiplying RMS voltage and RMS current gives apparent power, not necessarily real power. The power factor accounts for the phase relation in the sinusoidal steady-state case. Use RMS quantities for heating comparisons, and distinguish real, reactive, and apparent power when analyzing AC equipment.

## Limits and links

The ideal element convention ignores thermal limits, conversion losses, and transient energy storage. A capacitor or inductor may temporarily absorb power and later return it; average power over a cycle can differ from instantaneous power. For network sign checks use [Kirchhoff's laws](topic.html?id=kirchhoff-laws); for sinusoidal phase behavior see [AC phasors](topic.html?id=ac-phasors).

