# JSON tool schemas

JSON is a text format for structured data. A document can be syntactically valid and still omit a diameter, use a negative length, or leave a caller guessing the unit. A JSON Schema states constraints on instances: types, required keys, and value restrictions. In a tool interface the schema is the boundary. The tool name and description say what operation is offered. The input schema says which arguments exist. This article answers how to write that boundary, how validation differs from a successful engineering result, how to size and version a schema, and how a Darcy–Weisbach call should look when the schema is doing its job.

## What a tool schema has to say

Start from an object. Each argument gets a type and a meaning. Mark keys that the implementation cannot default as required. Use enumerations, numeric bounds, arrays, or nested objects when they match the real contract, not when they make the schema look thorough.

| Schema piece | What it constrains | What it leaves open |
|---|---|---|
| `type: object` and `properties` | Which keys exist and the type of each | Whether the combination is physically meaningful |
| `required` | Keys that must be present | Whether a present key is the right quantity |
| `minimum` / `exclusiveMinimum` | Numeric bounds you declare | Bounds you forgot, and units |
| `enum` | A closed set of labels, such as a fluid id the tool actually ships | Labels you hope to support later |
| `description` | The place to state units and sign conventions | Enforcement, unless another keyword encodes them |
| Output description | Which fields are stable, their units, and how failure is represented | The scientific adequacy of a number that appears |

Distinguish a missing optional key from a present null. In JSON those are different instances. If null means “use the default,” say so. If null is invalid, do not leave it to a validator keyword you never added.

A flat inventory of keys is a size proxy, not a quality score:

$$
N_{\mathrm{fields}}=|\{k:k\in\mathrm{schema}\}|
$$

[eq.coding.json_schema_size]. The assumption is a flat schema inventory. Nested `properties` inside a `geometry` object are not automatically extra counts under that proxy unless your inventory flattens them on purpose. A tool object with keys `diameter`, `length`, and `fluid` has \(N_{\mathrm{fields}}=3\). Adding a nested roughness object without updating the counting rule makes two teams report different sizes for one schema.

Payload size for mostly ASCII JSON is approximately the character count:

$$
B\approx N_{\mathrm{chars}}
$$

[eq.coding.json_bytes]. A 48-character ASCII arguments object is about 48 bytes. The assumption is a mostly ASCII payload. A description full of non-ASCII unit symbols or escaped Unicode can use more than one byte per character, and the proxy then runs low. Measure bytes when the transport limit matters; use the proxy only as a quick read of an ASCII fixture.

## Validation is not a result

A validator rejects instances that break declared constraints before any calculation. That is the point of the boundary. It does not establish physical plausibility, authorization, or that the correlation applies.

**Checkable example.** The input schema is a flat object. `diameter` is a number with exclusive minimum 0. `fluid` is a string. Both are required. Units are stated in the description: `diameter` is metres.

| Instance | Structural result | Computation |
|---|---|---|
| `{"diameter": -0.05, "fluid": "water"}` | Fails `exclusiveMinimum` | Must not run |
| `{"diameter": 0.05}` | Fails `required` (fluid missing) | Must not run |
| `{"diameter": 0.05, "fluid": "unobtanium"}` | Passes this schema | Runtime may still reject an unknown fluid |
| `{"diameter": 0.05, "fluid": "water", "length": 10}` | Passes if extra keys are allowed | Still needs the rest of a pressure model |

The negative diameter and the missing fluid are schema failures. The unknown fluid is the illustration that schema validity is not a successful computation. Error text should name the offending field. A caller can then repair the request without guessing which of three numbers was bad.

For outputs, state the stable fields, the units, and the failure representation. `status: ok` with a pressure in pascals is a different contract from a bare number whose absence might mean either failure or zero. `status: rejected` with a field path is a result the caller can store. Inferring success from “a number was present” hides rejections that were stuffed into a default.

## A pressure-drop schema and the formula it guards

The major-loss relation, under incompressible flow or a reference density, fully developed circular-pipe flow, and a friction factor from an appropriate correlation, is

$$
\Delta p = f\,\frac{L}{D}\,\frac{\rho V^{2}}{2}
$$

[eq.fluids.darcy_weisbach_pressure]. A schema for a tool that evaluates this relation has to name \(D\), \(L\), \(\rho\), \(V\), and \(f\) or a defined substitute the implementation really computes. This article does not invent those key strings. `tool_schemas()` on the harness is the source for the live names. The schema you publish must match that implementation. An aspirational required key that the function never reads is a false boundary.

Hand evaluation with \(f\) given, so the schema discussion stays independent of a friction correlation: \(f=0.02\), \(L=10\,\mathrm{m}\), \(D=0.05\,\mathrm{m}\), \(\rho=1000\,\mathrm{kg\,m^{-3}}\), \(V=2\,\mathrm{m\,s^{-1}}\). \(L/D=200\), \(\rho V^{2}/2=2000\,\mathrm{Pa}\), \(\Delta p=8000\,\mathrm{Pa}\). A schema that accepts those magnitudes and documents metres, kilograms, seconds, and a dimensionless Darcy \(f\) can sit in front of that arithmetic. A schema that accepts the same digits in millimetres without a conversion step will feed \(D=0.05\) where the caller meant 50 mm, and the loss will be wrong by the factor \(L/D\).

Linear conversion into SI is

$$
x_{\mathrm{SI}}=x\cdot f
$$

[eq.coding.unit_conversion], for scale units, not for offset temperatures. If the schema allows a bare number, the description’s unit is part of the contract and the implementation applies \(f\). Example: a caller sends diameter \(50\) with the description “millimetres,” and \(f=0.001\,\mathrm{m\,mm^{-1}}\), so \(D=0.05\,\mathrm{m}\), and the 8000 Pa case is recovered. If the description says millimetres and the code treats the number as metres, validation still passes. The test suite has to cover the conversion, not only the types.

## Versioning and tests

Tightening a minimum, renaming a field, or adding a required key breaks existing clients even when the new schema is internally valid. Review the schema with the implementation and with callers. Document whether a change is compatible.

$$
P=\frac{N_{\mathrm{pass}}}{N_{\mathrm{tests}}}
$$

[eq.coding.unit_test_pass_rate] on a defined suite. A suite that matches the table above might be four tests: negative diameter, missing fluid, unknown fluid rejected at runtime, and the 8000 Pa case when the implementation is in scope. Four passes give \(P=1\). Dropping the unknown-fluid test because it is “not a schema concern” leaves \(P\) silent on the exact gap this article is about. Keep that test beside the schema tests and label it as a runtime rejection.

Prefer fixtures that are small ASCII documents so [eq.coding.json_bytes] stays honest, and record \(N_{\mathrm{fields}}\) whenever the flat inventory changes so a review can see a required key appear. A growth from 3 keys to 8 keys is not automatically a better tool. It is a larger contract to version.

## How schemas fail in practice

| Failure | What you see | Why the schema did not save you |
|---|---|---|
| Unit only in a comment, not in the description or the conversion | 8000 Pa becomes 8 Pa or \(8\times10^{6}\) Pa | Types were numbers; \(f\) was applied with the wrong direction or not at all |
| `required` omitted for a key the solver assumes | A default of 0 flows into \(D\) or \(f\) | Missing and zero were treated as the same instance |
| Extra properties forbidden, and a client sends a harmless note field | Valid engineering call rejected | The schema is stricter than the implementation |
| Nested object added, flat field count unchanged | Review thinks the contract is stable | [eq.coding.json_schema_size] was applied outside its flat-inventory assumption |
| Non-ASCII descriptions compared with the byte proxy | Transport budget looks fine, payload exceeds it | [eq.coding.json_bytes] assumes mostly ASCII |
| Offset temperature converted by \(x\cdot f\) | Property call at 20 K instead of about 293 K | The linear-conversion assumption excludes this case; dimensions still match |
| Output is a bare number | Caller treats a missing field as zero loss | Failure was not a documented status |
| Schema updated, fixtures not updated | \(P\) drops or, worse, fixtures assert the old wrong shape | The suite was defined against a previous contract |

Validate at the edge, then still run domain checks in the tool. Structural validation can require a positive diameter. The tool can still reject a fluid it cannot evaluate, a regime outside the friction correlation, or a combination that violates the fully developed major-loss assumptions. Return those as the same class of structured rejection, with the field or the assumption named.

## Limits and links

A schema is a software interface. It versions with the function behind it. It does not select a friction factor, a roughness, or an equation of state. Those limits belong to the implementation and to the audit record it returns.

Implement the callable side in [Functions and modules](topic.html?id=python-functions-modules). The harness call that consumes a real schema is [Calling the engineering harness](topic.html?id=calling-engineering-harness). Units at the boundary are [Unit-safe quantities with Pint](topic.html?id=pint-units), and the pressure relation is [Darcy–Weisbach](topic.html?id=darcy-weisbach). Regression checks on the fixtures live with [Testing numerical code](topic.html?id=testing-numerical-code).
