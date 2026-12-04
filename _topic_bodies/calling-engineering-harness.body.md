# Calling the engineering harness

The engineering harness is a separate compute package. Codex calls it; Codex does not modify `C:\code\engineering-harness`. This article answers how a caller discovers a real tool name, how a knowledge-pack lookup differs from arithmetic, how arguments and units are checked, how an audit record is read, and how a Darcy–Weisbach hand evaluation is used as an independent check. It also states the failure modes that show up when a name is invented, a rejection is dropped, or a linear unit factor is applied to an offset temperature.

## What the boundary is

Harness integration is one-way. Articles and assistants in Codex may import results. They do not edit harness correlations, tickets, or crates, and they do not write into the harness `learning/` tree. Needs that the harness does not yet cover are recorded in Codex documentation. A later adapter, if the harness owners adopt one, stays outside that repo.

The capabilities already on the harness side are a short list:

| Capability | Entry point | What the caller uses it for |
|---|---|---|
| Tool schemas | `tool_schemas()` | Names and JSON argument schemas for registration and for articles |
| Dispatch | `dispatch_tool(name, arguments)` | One calculation, with the arguments the schema accepts |
| Audit record | result `to_dict()` or the dispatch JSON | Method, assumptions, and warnings kept beside the number |
| Equation notes | harness `EQUATIONS.md` and `docs/wiki/equations.md` | Footnotes that say which relation a tool implements |
| Plotting helper | `engineering_harness.plotting` | Server-side curves, when a plot is actually requested from the harness |
| Prior art | `docs/wiki/prior-art/` | Provenance trail for a correlation |
| Learning notebooks | `learning/*.ipynb` | Read-only seed material linked from Codex, not a tree Codex writes |

The local bridge page documents `tool_schemas()` and `dispatch_tool(name, arguments)`. The static site under `web/` shows stubs of dispatch payloads and client-side demo plots. A browser-reachable `POST /v1/dispatch` bridge is a Codex-side need: it would accept `{ "name": "<tool>", "arguments": { ... } }`, call `dispatch_tool` in-process, and return the audit JSON unchanged. That HTTP shape is not a second calculator. Until it is wired, a stub payload is a picture of a call, not a result.

## Pack lookup versus harness arithmetic

Codex also serves a read-only knowledge pack. `pack_server.py` exposes equation text, topics, and tool *names*. It does not evaluate the engineering formula. The implemented routes include `GET /v1/health`, `GET /v1/equations/{id}`, `GET /v1/search`, `GET /v1/agent/skeleton?q=`, and `GET /v1/harness_tools/{eq_id}`. The same operations are the MCP tools `lookup_equation`, `search_pack`, and `resolve_harness_tools`.

The agent path is fixed:

1. Retrieve with `search_pack` or `/v1/agent/skeleton?q=…`.
2. Cite `must_cite_equation_id` when it is present. A quantitative claim without that id fails closed.
3. If `resolve_harness_tools` reports `in_import: true`, call harness `dispatch_tool` for the number. Do not invent a substitute and label it a harness result.
4. Keep displayed mathematics aligned with the equation record’s `latex`.

`GET /v1/harness_tools/eq.fluids.darcy_weisbach_pressure` is how a caller learns the tool attached to that record. The record names `calculate_pressure_loss`. Any other friction-tool spelling is unused until that route, or `tool_schemas()`, lists it.

## Arguments, units, and status

Select the tool whose schema matches the question. Pass the exact name. Dimensional inputs use the unit form the schema accepts. After dispatch, read the audit. `status: ok` means the call was accepted and finished under the tool contract. `status: rejected` means the arguments failed that contract. A rejection is data: keys, units, and the rejection detail stay with the request. A missing number is not a zero, and it is not a license to retry under quieter assumptions.

Linear scale changes use a factor on the magnitude:

$$
x_{\mathrm{SI}}=x\cdot f
$$

[eq.coding.unit_conversion] applies when the unit is a pure scale. Feet to metres, centimetres to metres, and bar to pascal are in that class. Offset temperatures are outside the assumption: a Celsius reading is not kelvin times a factor. The audit and the Pint check below are where that mistake should surface, before the value is handed to a density or a viscosity that expects an absolute temperature.

Dimensional homogeneity is the companion check. Under quantity calculus the two sides of a relation must match:

$$
[L]=[R]
$$

[eq.coding.pint_dimensionality]. A pressure drop computed from density, velocity, and length has the dimensions of pressure. A call that adds a duration to a diameter fails this check even when every JSON type is a number.

## Darcy–Weisbach as the worked call

The major-loss record is the formula the pressure-loss tool is bound to. For incompressible flow, or density taken at one reference state, fully developed flow in a straight circular pipe, and a friction factor taken from a laminar or turbulent correlation that fits the regime:

$$
\Delta p = f\,\frac{L}{D}\,\frac{\rho V^{2}}{2}
$$

[eq.fluids.darcy_weisbach_pressure]. Here \(\Delta p\) is the frictional pressure drop, \(f\) is the Darcy friction factor, \(L\) and \(D\) are length and inner diameter, \(\rho\) is density, and \(V\) is the bulk mean velocity. Minor losses, fittings, and developing flow are outside this expression. The harness tool is responsible for evaluating it under those assumptions and for saying so in the audit. Codex does not re-code the friction correlation in the browser and then call the result a harness answer. Offline demo plots on the static site are labeled as demos for that reason.

**Checkable example.** Take \(f = 0.02\) as given (do not infer it), \(L = 10\,\mathrm{m}\), \(D = 0.05\,\mathrm{m}\), \(\rho = 1000\,\mathrm{kg\,m^{-3}}\), \(V = 2\,\mathrm{m\,s^{-1}}\). Then \(L/D = 200\) and \(\rho V^{2}/2 = 2000\,\mathrm{Pa}\), so \(\Delta p = 0.02 \times 200 \times 2000 = 8000\,\mathrm{Pa}\). A linear conversion with factor \(10^{5}\,\mathrm{Pa\,bar^{-1}}\) expresses the same drop as \(0.08\,\mathrm{bar}\). Dimensions match: \(f\) and \(L/D\) are dimensionless and \(\rho V^{2}\) is pressure, so \([L]=[R]\) holds. The harness step is separate. Resolve `calculate_pressure_loss`, send only schema-valid arguments, and keep the result only when the audit status is ok and the reported assumptions still match fully developed major loss. If a required key is absent, the expected status is `rejected`. That rejection is the check; a hand-written 8000 Pa must not be pasted over it.

A bridge test suite is scored only after the suite is defined:

$$
P=\frac{N_{\mathrm{pass}}}{N_{\mathrm{tests}}}
$$

[eq.coding.unit_test_pass_rate]. Nine passing cases and one deliberate rejection case that is asserted as rejected give \(N_{\mathrm{pass}}=10\) only when the rejection test expects `rejected`. Treating the rejection as a product failure drops the pass rate for the wrong reason.

## Sweeps, plots, and notebooks

A parameter sweep is a sequence of dispatches, each with its own audit. Two nested loops over cases are a coding pattern, not a harness law. The nested-loop bound is a neighbor of this workflow: \(T(n)=\Theta(n^{2})\) only when each inner iteration does constant work [eq.coding.complexity_loop]. A `dispatch_tool` call does not. Cost follows the tool, the property evaluation, and the number of audits stored.

Comparison-sort cost is also a neighbor. The bound \(T(n)=\Omega(n\log n)\) is a comparison-model statement about ordering [eq.coding.big_o_sort]. Dispatch does not sort its arguments. Citing it here only marks that it is attached to the topic and is not part of the call contract.

Plots that claim harness provenance should come from `engineering_harness.plotting` or from a future `POST /v1/plot` that returns image bytes plus a JSON sidecar (units, series labels, tool name, version when available). A client-side sketch of a Moody curve is a demo until that sidecar exists. Learning notebooks under harness `learning/` may be linked read-only; Codex does not add cells there to “fix” an example.

## How calls fail

| Failure | What you observe | What to keep |
|---|---|---|
| Invented tool name | No schema entry; dispatch cannot resolve the name | The `tool_schemas()` list or `/v1/harness_tools/{eq_id}` |
| Missing or mistyped key | `status: rejected` with a field detail | The rejected JSON, unchanged |
| Number stripped of units | Schema may reject, or a later quantity is silently wrong | The unit string the schema required |
| Offset temperature fed through \(x\cdot f\) | A kelvin value that is off by about 273 | The linear-conversion assumption, and a quantity type that distinguishes a difference |
| Scalar copied, audit dropped | A report with 8000 Pa and no \(f\), regime, or warning | `to_dict()` beside the inputs |
| Demo plot treated as the tool | A curve with no tool name or version | The sidecar, or an explicit demo label |
| Harness tree edited from Codex | A change that will not ship with the calculator reviewers run | A note in Codex docs describing the gap |

Silent substitution is the failure the boundary is built to prevent. If `in_import` is false or the tool is absent, the write-up says the number was not produced by the harness.

## A call from retrieval to audit

A quantitative paragraph in an article or an assistant reply is a sequence, not a single function call.

1. Ask the pack. `GET /v1/agent/skeleton?q=Darcy+pressure+drop` (or `search_pack`) returns the equation id to cite. The pack is file-backed under `knowledge/dist/` and served by `pack_server.py`. Default local port in the pack doc is 8787. `GET /v1/health` reports counts and a read-only flag.
2. Open the equation. `GET /v1/equations/eq.fluids.darcy_weisbach_pressure` returns the latex and the assumptions: incompressible flow or a single reference density, fully developed circular-pipe major loss, and a friction factor from a correlation that matches the regime.
3. Resolve tools. `GET /v1/harness_tools/eq.fluids.darcy_weisbach_pressure` is `resolve_harness_tools`. Use a listed name only when `in_import` is true. For this record the name is `calculate_pressure_loss`.
4. Read the schema with `tool_schemas()` before choosing argument keys. The envelope of a future HTTP bridge is `{ "name": "<tool>", "arguments": { ... } }`. The keys inside `arguments` come from that schema, not from a guess that “diameter” and “velocity” must be spelled a certain way.
5. Dispatch. `dispatch_tool("calculate_pressure_loss", arguments)` returns a record. Persist `to_dict()` with the request.
6. Compare the audit’s numeric field to a hand evaluation that uses the same \(f\), \(L\), \(D\), \(\rho\), and \(V\). A mismatch is a finding. Overwriting the audit with the hand value hides it.

`python tools/eval_agent_path.py` checks that this path cites an equation id and does not invent arithmetic when a harness tool is the intended evaluator. `--via-http` runs the same check against a live pack server. Those evals grade the caller. They do not grade the fluid model.

Catalog drift is a Codex-side check: an article that names a tool the catalog no longer lists should fail CI in Codex. The fix is to update the article or the binding, not to patch the harness repo from this tree.

## Two further numbers, and a rejection

Same assumptions, air-like density, still with \(f\) given rather than computed. \(f = 0.02\), \(L = 50\,\mathrm{m}\), \(D = 0.1\,\mathrm{m}\), \(\rho = 1.2\,\mathrm{kg\,m^{-3}}\), \(V = 10\,\mathrm{m\,s^{-1}}\).

- \(L/D = 500\).
- \(V^{2} = 100\), so \(\rho V^{2}/2 = 1.2 \times 50 = 60\,\mathrm{Pa}\).
- \(\Delta p = 0.02 \times 500 \times 60 = 600\,\mathrm{Pa}\).

That 600 Pa is major loss only. A bend, a valve, or an entrance is an extra term this record does not contain. If the duct is short compared with the entrance length, “fully developed” is the assumption that failed, and neither 600 Pa nor a successful tool status repairs it.

Rejection check, independent of those magnitudes. Dispatch with the tool name `calculate_pressure_loss` and an arguments object that omits a schema-required input. Expected status: `rejected`. Expected numeric pressure: absent. The stored artifact is the rejection body. Substituting 8000 Pa or 600 Pa because “the physics is obvious” breaks the contract the pass-rate test above is there to lock.

A second unit check on the 8000 Pa water case: the factor from pascal to kilopascal is \(10^{-3}\), so \(x = 8000\) and \(f = 10^{-3}\) give \(x_{\mathrm{SI}}\) only if the starting \(x\) is already the non-SI magnitude. Read the formula in the direction it is written. \(x_{\mathrm{SI}} = x \cdot f\) converts *into* SI. Reporting 8000 kPa from a factor applied backwards is a 1000-fold error with dimensions that still look like pressure, so [eq.coding.pint_dimensionality] will not catch it. Direction of \(f\) is part of the conversion, not a detail left to the label.

## Temperature and other traps at the boundary

Pint, or the harness quantity parser, should see a temperature *difference* and an absolute temperature as different kinds of input when the tool’s schema says so. The linear record refuses the offset case by assumption. Concrete trap: a stream table lists 20 °C. Multiplying by 1 and calling the result 20 K feeds a property routine a cryogenic state. The dimension check still passes, because both sides are temperature. Homogeneity is necessary and, for this mistake, silent.

What does get caught:

- Adding `"5 s"` to a diameter quantity. Time and length disagree, so \([L]=[R]\) fails closed.
- A relative error between two pressures is dimensionless. Comparing 8000 Pa with 600 Pa by subtracting after one of them was left in bar (0.08) produces a residual that is not a pressure error. Convert both with an explicit \(f\) first, then subtract.

Keep the registry or the harness unit table with the call. Two registries that both spell `m` but disagree about a custom unit will pass a local test and fail the audit. The reproducible bundle is registry plus arguments plus `to_dict()`.

## Tests that belong on the bridge

Define the suite before quoting a pass rate. A small bridge suite that matches this article:

| Case | Input idea | Expected |
|---|---|---|
| Water major loss | The 8000 Pa inputs, \(f\) supplied, schema-valid | `status: ok`, \(\Delta p = 8000\,\mathrm{Pa}\) within the tool’s stated rounding |
| Air major loss | The 600 Pa inputs | `status: ok`, \(\Delta p = 600\,\mathrm{Pa}\) on the same terms |
| Missing required key | Tool name correct, one required argument omitted | `status: rejected`, no pressure field to quote |
| Unknown tool | Name not in `tool_schemas()` | Resolution failure, not a zero loss |
| Offset temperature | 20 °C forced through a pure scale factor into a kelvin property | Rejected by the quantity parser, or excluded by the linear-conversion assumption |

If all five assertions are written and all five pass, \(N_{\mathrm{pass}} = 5\), \(N_{\mathrm{tests}} = 5\), and \(P = 1\). If the missing-key case returns a number and the test still counts as pass, \(P\) is measuring the wrong suite. The assumption on [eq.coding.unit_test_pass_rate] is that the suite is defined. An undefined smoke script that prints “ok” is not that suite.

Wall-clock time of those five cases is not the pass rate. Parallel dispatch changes the clock without changing \(P\). Callers who batch harness calls often treat “finished quickly” as “accepted.” Only the defined suite and the statuses decide \(P\).

## What stays on the Codex side

Feature requests that belong in Codex, not in a harness pull request, include the local HTTP dispatch bridge, a plot endpoint that reuses harness plotting, article front matter that names tools, and a read-only catalog import that warns when an article cites a tool the catalog no longer has. Electrical circuit tools and extra plot recipes are documented gaps for harness maintainers. Until those tools exist, the article teaches the relation and does not pretend `dispatch_tool` can evaluate it.

Reproducible calls store the tool name, the version context when the audit provides it, the exact arguments, the status, and the assumptions text. Downstream work that needs \(\Delta p\) as an input takes that whole record. A later mesh or cost model then has a source for the 8000 Pa other than a cell someone typed.

## Limits and links

The hand evaluation checks algebra under a stated \(f\). It does not choose a friction correlation, a roughness, or a Reynolds-number regime. Those limits live on the tool audit and on the fluid topics. The sort bound and the nested-loop bound cited above are neighbors of the call path; they do not describe `dispatch_tool`.

Continue with [JSON tool schemas](topic.html?id=json-tool-schemas), [Unit-safe quantities with Pint](topic.html?id=pint-units), and [Functions and modules](topic.html?id=python-functions-modules). The pressure-drop relation itself is developed under [Darcy–Weisbach](topic.html?id=darcy-weisbach), with regime context in [Reynolds number](topic.html?id=reynolds-number) and [Friction factor](topic.html?id=friction-factor).
