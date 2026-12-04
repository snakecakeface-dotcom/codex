---
id: json-tool-schemas
title: JSON tool schemas
domain: Coding
status: outline
blurb: Specify and validate machine-readable tool inputs and outputs.
tags:
- json
- tools
- AI
methodologies:
- computational-workflow
requires:
- python-functions-modules
citations:
- cite.topic-jsonschema-guide
equations:
- eq.fluids.darcy_weisbach_pressure
- eq.coding.unit_conversion
- eq.coding.json_schema_size
- eq.coding.unit_test_pass_rate
- eq.coding.json_bytes
---

# JSON tool schemas

JSON is a text format for structured data; a JSON document does not by itself explain what each field means or which values are acceptable. A JSON Schema describes constraints on such instances. In a tool interface, schemas make the boundary explicit: tool identity and description tell a caller what operation is offered, while the input schema declares argument structure, types, required fields, and value restrictions.

## Design for a predictable boundary

Start with an object schema and specify each argument’s type and meaning. Mark truly mandatory keys as required; use enumerations, numeric bounds, arrays, or nested objects only when they reflect the real contract. Distinguish a missing optional field from a present field with a null value. Include units and expected conventions in descriptions when a bare number would be ambiguous. A validator can reject malformed input before calculation, but documentation and an implementation must still agree on the actual behavior.

## Checkable example

Suppose a tool accepts a positive pipe diameter and a fluid name. Define the diameter as a numeric property constrained above zero, define the fluid as a string, and require both properties. A request with a negative diameter should fail validation; a request with a missing fluid should also fail. A positive diameter with an unsupported fluid name may pass the structural schema yet still be rejected by the tool at runtime. This illustrates why schema validity is not the same as successful computation.

## Limits and related topics

Schemas validate shape and declared constraints, not physical plausibility, authorization, or scientific validity. Errors should identify the offending field so callers can repair a request without guessing. For output records, state which fields are stable, what units apply, and how failure is represented; avoid making callers infer success from the presence of a number. The official JSON Schema guide explains schema instances, validation keywords, and validation against a schema. See [Python functions and modules](topic.html?id=python-functions-modules) for implementing a callable boundary and [calling the engineering harness](topic.html?id=calling-engineering-harness) for a concrete local interface.

Versioning matters when a schema is consumed by multiple callers. Tightening a constraint or renaming a field can break existing clients even if the new schema is internally valid. Document compatibility expectations, test representative valid and invalid instances, and provide actionable validation errors. A schema is part of a software interface, so changes should be reviewed alongside the implementation and its callers.

Tool schemas should describe inputs the implementation can actually accept, not aspirational constraints. Validate at the edge, then still perform domain-specific checks in the tool implementation. For engineering quantities, structural validation might establish that a field is numeric and present, while a separate unit parser and physical model check establish whether its value is usable.
