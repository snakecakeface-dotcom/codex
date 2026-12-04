---
id: calling-engineering-harness
title: Calling the engineering harness
domain: Coding
status: outline
blurb: Call engineering tools through validated arguments and inspect their audit
  results.
tags:
- harness
- API
methodologies:
- computational-workflow
requires:
- pint-units
- json-tool-schemas
- python-functions-modules
citations:
- cite.topic-harness-local
equations:
- eq.fluids.darcy_weisbach_pressure
- eq.coding.unit_conversion
- eq.coding.big_o_sort
- eq.coding.complexity_loop
- eq.coding.unit_test_pass_rate
- eq.coding.pint_dimensionality
---

# Calling the engineering harness

The engineering harness is a separate compute package exposed through a narrow tool interface. Codex calls it; it does not modify the harness implementation. The local bridge page lists `tool_schemas()` and `dispatch_tool(name, arguments)`, describes unit-aware quantities and audit results, and identifies plotting and learning resources. Treat that boundary as an API contract: discover the available tool names and parameter schemas rather than guessing names or relying on an unrelated version of the package.

## A disciplined call

Select a tool whose documented purpose matches the engineering question. Construct arguments that satisfy its schema, include units in the accepted string form for dimensional inputs, and dispatch by the exact tool name. Then inspect the returned audit record. A `status: ok` result indicates the call was accepted and completed according to the tool contract; `status: rejected` requires reading the rejection details and correcting the input rather than treating a missing result as zero. Keep the original request, tool identity, arguments, and audit output together when a calculation must be reproducible.

## Checkable workflow

For a calculation requiring a pipe diameter, flow rate, and fluid properties, first check the selected tool’s schema for required keys and accepted units. Send a deliberately simple, physically plausible case, then verify that the response reports the expected status and result fields. Independently check dimensions and order of magnitude before using that result downstream. If the input is rejected, compare the supplied keys and units with the schema and error details; do not silently retry with altered assumptions.

## Safety and boundaries

A valid API call does not establish that the physical model, correlation range, or input measurements are appropriate. Inspect assumptions and applicability limits in the tool’s documentation and retain the returned audit record. The bridge describes a read-only direction from Codex to the harness; feature requests belong in Codex documentation rather than edits to the external package. Learn [JSON tool schemas](topic.html?id=json-tool-schemas), [unit-safe quantities with Pint](topic.html?id=pint-units), and [Python functions and modules](topic.html?id=python-functions-modules) first.

Keep a clear boundary between requesting a computation and interpreting its engineering significance. The tool’s accepted units and validation rules are contract details; the underlying engineering applicability range is a separate concern. If a request involves an unsupported input or unavailable tool, report that limit rather than substituting a hand-coded approximation and presenting it as the harness result.

Treat each calculation as a traceable transaction: store the tool name and version context when available, exact arguments, returned status, and any returned audit metadata. Avoid copying only the final scalar into a report if the tool provides assumptions or warnings. This is especially important when results are used as inputs to downstream analyses, where an unnoticed rejection or unit conversion can propagate.
