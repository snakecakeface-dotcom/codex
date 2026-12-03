# Harness integration (one-way)

Codex (`C:\code\codex`) is a consumer of `C:\code\engineering-harness`.  
**Do not modify the harness from this project.** Record needs here; implement bridge code only on the Codex side (or as a thin, separate adapter the harness owners may choose to adopt later).

## Goals

1. Articles teach with equations, tutorials, and worked examples.
2. Interactive numbers and plots come from harness tools so the AI assistant and the wiki share one auditable calculator.
3. Failures stay structured (`status: "rejected"`) — never silent substitution.

## What the harness already provides

| Capability | Where | Codex use |
|---|---|---|
| JSON tool schemas | `tool_schemas()` | Register tools with the AI assistant; document IDs on articles |
| Dispatch | `dispatch_tool(name, arguments)` | Worked-example “Run” actions; assistant arithmetic |
| Audit records | result `to_dict()` / dispatch JSON | Show method, assumptions, warnings beside examples |
| Equation catalog | `EQUATIONS.md`, `docs/wiki/equations.md` | Deep links / “implemented as” footnotes |
| Plotting helper | `engineering_harness.plotting` | Server-side curve generation |
| Prior-art notes | `docs/wiki/prior-art/` | Source trail for correlations |
| Learning notebooks | `learning/*.ipynb` | Seed material for wiki worked examples; linked read-only from Codex `notebooks.html` (see `docs/NOTEBOOKS.md`) |

## What Codex needs (feature requests — not implemented here)

### 1. Browser-reachable dispatch bridge

The MVP frontend is static HTML. To run live calculations from a page:

- A small **local HTTP service** (owned by Codex or a sibling adapter) that:
  - Accepts `POST /v1/dispatch` with `{ "name": "<tool>", "arguments": { ... } }`
  - Calls `dispatch_tool` in-process against an installed harness
  - Returns the audit JSON unchanged
  - Enables CORS for `http://localhost:*` during development
- **No harness source changes** required if the bridge lives outside the harness repo.

### 2. Plot artifact endpoint

- `POST /v1/plot` with tool name, base arguments, sweep axis, and output format (`svg` | `png`)
- Response: image bytes + JSON sidecar (units, series labels, tool name, git/version if available)
- Prefer reusing harness plotting — Codex should not re-code Colebrook/Churchill/etc. in JavaScript except for offline demos (as in the MVP).

### 3. Article ↔ tool binding

Front matter (future Markdown/CMS) should declare:

```yaml
harness_tools:
  - calculate_pressure_loss
  - churchill_friction_factor   # example names — use catalog truth
plot_recipes:
  - id: moody-demo
    tool: ...
    sweep: { argument: velocity, from: "0.1 m/s", to: "5 m/s", steps: 40 }
```

### 4. Catalog sync (read-only)

- Periodic **import** of `EQUATIONS.md` or JSON export into Codex’s search index
- Detect drift: article cites tool X but catalog no longer has it → editorial warning in CI on the Codex side

### 5. Domain gaps relevant to the wiki roadmap

Documented for harness maintainers; Codex will teach the theory regardless:

- Explicit **electrical** circuit tools (Ohm, series/parallel, simple KCL/KVL) if the assistant should compute them with the same audit pattern as fluids
- Any plot recipes the notebooks already demonstrate (ε–NTU curves, Rankine T–s, boiling HTC vs z) exposed via the plot API above

### 6. Citation identifiers

Optional stable IDs aligning wiki references with `docs/wiki/prior-art/*` (e.g. `prior-art:churchill-1977`) so the assistant can retrieve provenance.

## Explicit non-goals

- Editing harness correlations, tickets, or Rust crates from Codex PRs
- Duplicating CoolProp / friction solvers in the browser as the source of truth
- Writing into the harness `learning/` tree

## MVP status

The static site under `web/` shows **stubs** of dispatch payloads and **client-side demo plots** only. Wiring the bridge is the next integration milestone after the frontend shape is agreed.
