---
id: si-units
title: SI units and dimensions
domain: Mathematics
status: outline
blurb: Use the International System of Units consistently and reason about physical
  dimensions.
tags:
- units
- dimensions
methodologies:
- calculus-foundations
- dimensional-analysis
requires: []
citations:
- cite.topic-si-units-nist
equations:
- eq.math.buckingham_pi
- eq.math.si_coherent
- eq.mech.density_def
- eq.mech.pressure_def
- eq.coding.pint_dimensionality
---

# SI units and dimensions

A measured physical quantity is a numerical value paired with a unit. The number alone is incomplete: a length of 2 metres and a duration of 2 seconds have different meanings despite sharing the same numeral. SI provides an internationally agreed system built from seven base units and derived units, with definitions anchored in fixed values of defining constants. NIST’s SI guide covers the base and derived units, prefixes, and conventions for writing quantity values.

## Base, derived, and dimensional meaning

The metre, kilogram, second, ampere, kelvin, mole, and candela are the SI base units. Derived units combine them; for example, velocity uses length per time, while force combines mass, length, and time. A unit is a convention for expressing a quantity, while a dimension describes its physical kind. Changing unit scale changes the numerical value but does not change the underlying dimension. Prefixes such as kilo- and milli- scale a unit by powers of ten; they do not create new dimensions.

## Checkable conversion

To convert a speed of 72 kilometres per hour to metres per second, replace kilometres by 1,000 metres and hours by 3,600 seconds. The result is 20 metres per second. A useful check is that the distance-unit and time-unit factors cancel in the intended directions; converting kilometres to metres must increase the numerical distance factor, while converting per hour to per second divides by 3,600. Keep units attached at each step instead of converting only the final number.

## Common traps and connections

Do not confuse mass with weight, temperature interval with absolute temperature, or a unit symbol with an abbreviation that takes plural forms. Unit consistency cannot detect every modeling mistake, but it quickly exposes many impossible operations and equations. For scale-model reasoning, continue to [dimensional analysis](topic.html?id=dimensional-analysis); for automatic unit checking in Python, see [Pint](topic.html?id=pint-units). In data tables and plots, record units in labels and metadata so a later reader can interpret the values without guessing.

Write a space between the numerical value and unit symbol, preserve capitalization because symbols are case-sensitive, and avoid appending an “s” to a unit symbol in the plural. Express a compound unit clearly enough that its numerator and denominator cannot be misread. These conventions are especially valuable when values move between spreadsheets, code, plots, and reports, where context is easily lost.

Do not use a unit prefix to make an already ambiguous quantity appear precise; reported precision should reflect the measurement and uncertainty. For compound values, verify each conversion factor independently and check the final dimension against the intended quantity. NIST’s guidance is a useful reference when communicating formal SI symbols and unit formatting across disciplines.
