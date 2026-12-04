---
id: additive-manufacturing-intro
title: Additive manufacturing intro
domain: Manufacturing
status: outline
path: articles/additive-manufacturing-intro.html
blurb: Processes, materials, DfAM, design/sim tools, medical/safety, multi-laser, gas flow, cost, and adoption.
tags:
- additive
- 3d-printing
- dfam
- powder-bed
- generative-design
methodologies:
- manufacturing-process
- constitutive-relations
- techno-economic-analysis
- optimization-simulation
- risk-safety
requires:
- manufacturing-overview
- materials-overview
equations:
- eq.mfg.build_rate_am
- eq.mfg.layer_time_am
- eq.mfg.am_volumetric_energy_density
- eq.mfg.am_min_wall_guideline
- eq.mfg.am_powder_escape_diameter
- eq.mfg.am_self_support_angle
- eq.mfg.surface_roughness_ra
- eq.mfg.cpk_def
- eq.mfg.am_multilaser_productivity
concepts:
- concept.mfg.dfam_constraints
- concept.mfg.am_powder_control
- concept.mfg.am_design_sim_stack
citations:
- cite.iso-astm-52900
- cite.civilmaterials.nist_additive_metals
- cite.am-design-guidelines-metal
- cite.nasa-am-propulsion
- cite.abs-am-requirements
- cite.wikipedia-additive
- cite.am-design-software-survey
- cite.laserbeamfoam
sources:
- title: ISO/ASTM 52900 — AM vocabulary
  url: https://www.iso.org/standard/74514.html
  note: Seven process categories
- title: NIST — Additive manufacturing of metals
  url: https://www.nist.gov/programs-projects/additive-manufacturing-metals
  note: Metrology and qualification
- title: NASA — AM for propulsion systems
  url: https://ntrs.nasa.gov/api/citations/20190030462/downloads/20190030462.pdf
  note: Roughness, heat treat, finishing
---

# Additive manufacturing intro

Additive manufacturing (AM) builds geometry by adding material according to a digital model, usually layer by layer. It is **not one process**. Feedstock, energy source, resolution, density, surface, anisotropy, and post-processing differ by category. ISO/ASTM 52900 is the vocabulary standard that names the seven families used below. NIST’s metal-AM metrology work exists because “print it” is not a complete manufacturing specification: process settings create microstructure, which creates properties, which must be measured and controlled.

This article answers, in engineering terms: which processes exist; which materials they use and why; what minimum walls, features, thick-to-thin transitions, and powder-removal openings are typically allowed; how powder is made and controlled; what design and generative tools exist (including open source); how FEA/CFD/build simulation differ for AM; medical and powder-safety special cases; why multi-laser systems help and hurt; why chamber gas flow and spatter matter even in argon; what post-processing does; when AM wins or loses on cost; who uses it; and what is still hard.

## Process families (ISO/ASTM 52900)

| Category | Idea | Typical feedstocks | Typical use |
|---|---|---|---|
| **Powder bed fusion (PBF)** | Thermal energy fuses selected regions of a powder bed (laser LB-PBF / electron beam EB-PBF) | Metal, polymer, some ceramic powders | End-use metal parts, tooling, aerospace brackets, medical implants |
| **Directed energy deposition (DED)** | Focused energy melts powder or wire as it is deposited | Metal powder or wire | Repair, large near-net shapes, multi-material cladding |
| **Material extrusion (MEX)** | Material pushed through a nozzle (FDM/FFF polymers; some metal-bound filament) | Thermoplastics, filled polymers, bound metal/ceramic | Prototypes, fixtures, low-load polymer parts |
| **Vat photopolymerization (VPP)** | Light cures liquid photopolymer in a vat (SLA/DLP/LCD) | Photopolymer resins | High-detail prototypes, molds, dental/hearing patterns |
| **Binder jetting (BJT)** | Liquid binder joins powder; later densification/sintering | Metal, sand, ceramic powders | Sand molds/cores, some sintered metal |
| **Material jetting (MJT)** | Droplets of material deposited | Photopolymers, wax | Multi-material prototypes, investment patterns |
| **Sheet lamination (SHL)** | Sheets bonded/cut into layers | Paper, polymer, metal foil | Large, low-detail forms; niche metal UAM |

Metal production for regulated hardware is dominated by **LB-PBF**, **EB-PBF**, and **DED** (ABS and aerospace practice). Polymers and resins dominate product-design iteration. Build rate for hatch-based metal PBF is often estimated as scan speed × hatch × layer height [eq.mfg.build_rate_am]; layer time for a slice is approximately slice area / (speed × hatch) [eq.mfg.layer_time_am]. Laser PBF process windows are commonly discussed with volumetric energy density $E=P/(v\,h\,t)$ [eq.mfg.am_volumetric_energy_density] — a useful grouping, not a complete physics model.

## Materials by process — properties, limits, fit

### Laser / electron powder-bed fusion (metals)

**Common alloys:** Ti-6Al-4V, AlSi10Mg / AlSi7Mg, 316L / 17-4PH stainless, Inconel 718 / 625, CoCr, some copper alloys, tool steels (H13, Maraging).

| Alloy family | Why people choose it | Main AM limits |
|---|---|---|
| **Ti-6Al-4V** | High specific strength; implants, aero structures | As-built martensitic microstructure needs heat treat; residual stress; expensive powder; watch interstitial O/N pickup |
| **AlSi10Mg** | Light, good thermal conductivity, cast-like chemistry suited to PBF | Lower high-temp strength; porosity/hot tears if window is wrong; corrosion depends on temper and environment |
| **316L / 17-4PH** | Corrosion + strength; tooling, fluid hardware | 17-4 needs precipitation harden; surface finish drives fatigue |
| **IN718 / 625** | High-temp strength / corrosion (turbine, oil & gas) | Hard to machine after build; expensive; crack-sensitive if parameters/geometry wrong |
| **CoCr** | Wear + biocompatibility (dental, implants) | Hard; finishing intensive |
| **Cu alloys** | Thermal/electrical conductivity | High reflectivity/conductivity makes laser fusion hard; often needs green/blue lasers or special parameters |

**Properties to expect (order-of-magnitude, after proper heat treatment / HIP where specified):** tensile strength and yield can meet or exceed wrought/cast allowables for well-qualified parameter sets, but **anisotropy**, **surface-driven fatigue**, and **defect populations** dominate real design allowables. Do not copy a datasheet from one machine/powder lot into another without a qualification bridge (NIST framing).

### Directed energy deposition

Wire or powder Ti, Ni, steels, aluminum (harder). Excellent for **repair** and **large** features; poorer fine-feature resolution than PBF; larger melt pools → coarser microstructure unless remelted/heat-treated.

### Polymers (MEX) and resins (VPP / MJT)

ABS, PLA, nylon, PETG, ULTEM/PEEK (high-temp MEX), fiber-filled composites; photopolymers for detail. Limits: temperature, UV aging, moisture, creep of amorphous polymers, anisotropy from roads/layers. Best for fixtures, ducts, packaging prototypes — not primary structure unless qualified engineering polymers and process controls are in place.

### Binder jetting

Sand (foundry), ceramics, some metals after sinter/infiltration. Limits: shrinkage, density, and dimensional control through sinter; green strength. Best when you need many cavities/cores or sintered metal without a laser melt pool.

## Design limits — walls, features, transitions, powder removal

Numbers below are **typical OEM / service-bureau guidelines for metal LB-PBF**, not universal physics. Always confirm on the target machine, alloy, layer thickness, and parameter set [cite.am-design-guidelines-metal].

### Solid (non-porous) walls and features

- **Practical minimum solid wall:** about **0.4–0.8 mm** for reliable handling and post-processing; some guides quote process resolution down to **0.1–0.2 mm**, but those walls are fragile [eq.mfg.am_min_wall_guideline].
- **Pins / posts:** about **≥ 0.5–1.0 mm** diameter; keep tall pins short or braced.
- **Height:width aspect:** keep tall thin features under roughly **8:1** or reinforce (recoater risk).
- **Small holes:** roughly **0.5–1 mm** can print, but expect undersize and roughness; plan to ream/drill critical holes.
- **Horizontal round holes without supports:** often reliable up to about **5–8 mm**; larger roofs need teardrop/diamond sections or supports.
- **Self-supporting overhangs:** aim for **≥ 45°** from horizontal [eq.mfg.am_self_support_angle]; **30–45°** may build but with poor downskin; **&lt; 30°** usually needs supports.
- **Lettering / engraving:** strokes about **≥ 0.5 mm**, prefer vertical or up-facing faces.

### Porous / lattice structures

- Treat **strut diameter** like a mini-wall: practical minima often **~0.3–0.5 mm** depending on orientation and alloy; thinner struts survive the melt pool poorly and break in powder removal / HIP / finishing.
- **Cell openness** matters more than CAD beauty: every cell needs a clear path to an escape opening. Fine foams trap powder even when nominal openings exist.
- Porous medical lattices are qualified as a system (strut size, porosity %, orientation, cleaning, sterilization) — not as “any lattice.”

### Thick-to-thin transitions

Rapid thickness changes concentrate residual stress and show as warpage, surface lines, or cracks where separately growing walls merge. Prefer:

- gradual tapers,
- generous fillets at junctions,
- avoid sudden mass dumps next to thin skins,
- support or orient so large solid volumes do not fight thin features during the recoater pass.

### Powder removal openings

Enclosed cavities fill with unmelted powder. Provide **escape holes ≥ ~3 mm**, preferably **~5 mm**, and **at least two** openings per closed volume so powder can flow and gas can vent [eq.mfg.am_powder_escape_diameter]. Internal channels for conformal cooling should similarly be **≥ ~3 mm** (inlet and outlet), with generous bend radii; dead-ends trap powder. Internal supports you cannot reach cannot be removed — design them out.

**Checkable example.** A hollow manifold with one Ø2 mm vent will usually retain powder in corners. Redesign to two Ø5 mm ports at opposite ends, teardrop channel roofs, and no unsupported flat ceilings &gt; ~1 mm — then verify empty mass after depowdering.

## How powder is made and controlled

Metal AM powder is typically made by **gas atomization** (argon/nitrogen) or **plasma / electrode inert gas atomization** variants; some specialty routes exist. Melt chemistry, atomizing gas, and cooling set **particle size distribution (PSD)**, **morphology** (ideally near-spherical), **satellites**, and **internal porosity**. Post-atomization **sieving / classification** cuts the size band (common LB-PBF bands are on the order of **15–45 µm** or **15–63 µm**; DED powders are often coarser).

**Essential controls** (aligned with classification practice such as ABS AM requirements):

1. Material grade and chemistry (including O, N, H for Ti).
2. Atomization process and gas / environment.
3. Classification / sieving route.
4. PSD and morphology.
5. Flowability / apparent density.
6. Intended process (LB-PBF vs EB-PBF vs DED — not interchangeable without data).
7. **Reuse policy:** blend ratios, max reuse cycles, sieving between builds, moisture control, contamination checks.

Powder is a **process input**, not a commodity SKU. Changing lot, PSD, or reuse blend can move the melt-pool window even if the alloy name is unchanged.

## Surface roughness, fatigue, creep, corrosion — with numbers

### Surface roughness

As-built metal PBF surfaces are rough compared with machining. Order-of-magnitude **Ra**:

- Often **~5–25 µm** on better upskins / optimized faces; **~10–40+ µm** on sides and downskins; literature also reports wider bands (**~13–70 µm**) depending on alloy, orientation, and parameters [cite.nasa-am-propulsion].
- Heat treatment alone **does not** substantially smooth the surface; partially melted particles remain. Sand blast / bead blast may drop Ra into the mid-teens µm; machining, polishing, or abrasive flow can reach **&lt; 1–2 µm** where accessible.
- Fatigue life is often governed by **surface + near-surface defects**, not bulk UTS. Specify finishing on fatigue-critical surfaces.

Arithmetic roughness for a profile is defined by [eq.mfg.surface_roughness_ra]; AM adds the practical complication that Ra varies strongly by face orientation.

### Creep

AM Ni alloys (e.g. IN718) and high-temp Ti can be used in creep regimes **only with heat-treatment / HIP and allowables built from AM material**, not from wrought handbooks by default. Columnar grains and build-direction anisotropy can help or hurt creep depending on load direction. Treat creep as a **qualification property**, not a brochure claim.

### Corrosion

Corrosion resistance tracks alloy chemistry **and** surface condition / heat-treat state. As-built roughness and crevices increase local attack risk; polished or machined surfaces behave closer to wrought. For stainless and Ni alloys, verify heat tint / oxide from heat treat is acceptable or removed. Do not assume “316L printed = 316L bar” in chlorides without testing.

## Post-processing

Typical metal PBF chain:

1. **Depowder** (vacuum, vibration, blast in controlled booths).
2. **Stress relief** (often while still on the build plate) to cut distortion before cut-off.
3. **Part removal / support removal** (bandsaw, wire EDM, machining, hand finishing).
4. **Hot isostatic pressing (HIP)** when internal porosity must be closed for fatigue/pressure (order-of-magnitude HIP: roughly **100–200 MPa** argon at alloy-dependent high temperature — confirm the alloy schedule).
5. **Solution / age / anneal** per alloy (e.g. Ti-6Al-4V anneal or HIP+heat treat; 17-4PH age; IN718 solution+age).
6. **Surface engineering:** shot peen, tumble, abrasive blast, CNC machine critical faces, abrasive flow / slurry hone for channels, chemical mill, electropolish.
7. **NDE / metrology:** CT for internal channels, dye penetrant, dimensional scan, tensile coupons from same build.

HIP densifies and can improve fatigue; it does **not** fix wrong chemistry, severe lack-of-fusion on free surfaces, or trapped powder you never removed. Polishing improves Ra and fatigue but cannot reach sealed lattice interiors.

## Cost, when to use, when not to

**AM tends to win when** geometry is complex (internal channels, topology-optimized shapes, part consolidation), volumes are low-to-medium, tooling would dominate lead time/cost, or repair/DED restores expensive hardware.

**AM tends to lose when** the part is simple and high volume (casting, forging, stamping, CNC from billet), tight as-printed tolerances/surfaces are required everywhere, powder + machine time + post-process + qualification exceed a conventional route, or you lack inspection access for critical internals.

Rough cost structure: **machine time ∝ build height and scan area**, powder cost (buy + recycle loss), labor for supports/depowder/finish, heat treat/HIP, NDE, and scrap/requalification. A topology-optimized bracket that consolidates an assembly can still be cheaper than five machined parts — or more expensive if every face needs CNC and CT.

## Who uses it, who does not, and why

**Heavy users:** aerospace and space (brackets, injectors, heat exchangers), medical (implants, instruments), energy / oil & gas (prototypes, some IN625/718 hardware), tooling (conformal-cooled molds), automotive motorsport and low-volume performance, defense repair (DED).

**Cautious / non-users for primary structure:** high-volume automotive body/powertrain commodity parts; cost-sensitive consumer products; applications that need certified wrought allowables without an AM qualification program; shops without powder-handling, inerting, and NDE infrastructure.

## Design tools — Rhino/Grasshopper, generative design, where to get them

AM geometry often needs lattices, conformal channels, topology-optimized solids, and graded thickness that classical solid CAD (B-rep only) struggles with. A practical stack is CAD → generative/lattice tool → mesh/implicit export → build prep (supports, slices) → optional process simulation [concept.mfg.am_design_sim_stack].

| Tool class | Examples | Strengths | Limitations | Where |
|---|---|---|---|---|
| **Parametric freeform + visual programming** | Rhino + Grasshopper (+ plugins: Crystallon, Intralattice, Axolotl, etc.) | Fast lattices, Voronoi, morphing skins; designers iterate visually | Not a full PLM/PDM system; manufacturability rules often manual; mesh quality downstream can explode | Commercial (Rhino); Grasshopper ships with Rhino |
| **Implicit / engineering AM CAD** | nTopology (nTop), some OEM modules | Implicit lattices, field-driven thickness, FEA coupling, scalable cellular solids | License cost; learning curve; still need OEM build prep | Vendor websites / enterprise license |
| **Topology / generative in mainstream CAD** | Fusion Generative Design, SolidWorks Topology, PTC Creo Generative, ANSYS Discovery / optiSLang workflows | Load-case driven mass cut; familiar CAD ecosystem | Outputs often need heavy cleanup for PBF (overhangs, powder escape, thin walls); “organic” shapes ≠ automatically printable | CAD vendor subscriptions |
| **Build prep / nesting** | Materialise Magics, Autodesk Netfabb, OEM slicers (EOS, SLM Solutions, Renishaw, GE, etc.), PrusaSlicer / Cura (polymers) | Supports, orientation, hatch/slice, machine-specific | Magics/Netfabb are commercial; free slicers are weak for metal PBF qualification | OEM portals; Materialise/Autodesk |
| **Open source CAD / mesh** | FreeCAD, Blender, OpenSCAD, CadQuery, gmsh | Free; scriptable; good for education and simple parts | Weak native metal-AM lattice + TO + PBF support stacks; you assemble the pipeline yourself | GitHub / project sites |
| **Open source topology opt.** | TopOpt research codes, ToPy, some FEniCS/deal.II examples | Learn TO math; publishable workflows | Research-grade UI; AM constraints (overhang, minimum length) often missing or experimental | Academic GitHub / papers |

**Limitations shared across generative tools:** optimized meshes ignore powder removal, support access, recoater collisions, anisotropy, and fatigue surface finish unless you encode those constraints. Always run a DfAM check (walls, escape holes, overhangs) after optimization — not before only.

## Online communities

Useful places (not endorsements): **r/3Dprinting**, **r/AdditiveManufacturing**, **r/metalprinting**; **Discord/Slack** groups around specific machines; **LinkedIn** AM professional groups; **ASTM/ISO** AM committees and Additive Manufacturing Center of Excellence materials; **SME** Additive Manufacturing Community; university AM lab forums; OEM user groups (EOS, SLM, Renishaw, Concept Laser/GE, Trumpf); medical: **ASTM F42**, implant OEM forums, regulatory workshops (FDA technical considerations for AM devices). For open tools: FreeCAD/Blender forums and GitHub discussions on CadQuery / OpenFOAM AM solvers.

## Modeling in FEA and CFD — how AM differs

### Structural FEA (part performance)

Same continuum FEA as for machined/cast parts **after** you choose properties — but inputs differ:

- **Anisotropic / orthotropic** elastic–plastic data by build orientation (or use knockdown factors from coupons).
- **As-built surface** and near-surface defects matter for fatigue; polished FEA models over-predict life.
- **Lattices** need either homogenized continuum models or explicit strut meshes (costly).
- Residual stress from the build can be imported from process simulation or relaxed after stress-relief/HIP assumptions.

### CFD (flow through AM parts)

Conformal cooling, manifolds, heat exchangers: mesh the **as-designed** channels carefully (rough walls raise ΔP). AM differs from drilled/machined channels because Ra is higher and teardrop/diamond roofs change hydraulic diameter. Use roughness-aware wall models or empirical friction factors; validate with flow bench when pressure drop is critical.

### Process / “build” modeling (melt pool, stress, distortion)

Separate from product FEA:

| Fidelity | What it answers | Tools (examples) |
|---|---|---|
| **Part-scale thermomechanics** | Distortion, residual stress, recoater crash risk, support strategy | Netfabb Simulation, Amphyon, Simufact Additive, ANSYS Additive, OEM packages |
| **Melt-pool / multi-physics CFD** | Keyhole, spatter, plume, lack-of-fusion risk | FLOW-3D, OpenFOAM-based solvers (e.g. laserbeamFoam research toolkit) |
| **Analytical / reduced** | Quick melt-pool size estimates | Eagar–Tsai-type models |

Product FEA asks “will the bracket survive loads?” Build simulation asks “will this orientation warp off the plate or crack during cool-down?” They are complementary; do not substitute one for the other.

## Medical special considerations

Implants and instruments add regulatory and biological constraints on top of DfAM:

- **Patient-matched vs standard sizes** — design control, traceability of CAD → build → implant ID.
- **Biocompatible alloys/resins** only (Ti-6Al-4V ELI, CoCr, specific polymers); powder chemistry and reuse limits are tighter.
- **Porous osseointegration lattices** — strut size, porosity, and cleaning validation; trapped powder is a patient hazard.
- **Cleaning / sterilization** — every internal surface must be reachable; validate residual powder and process aids.
- **Surface** — as-built may be desired for bone ingrowth or finished for articulating/fatigue surfaces; specify intentionally.
- **Standards / regulators** — ASTM F42 AM standards family; FDA guidance on technical considerations for AM medical devices; ISO 13485 quality systems.
- **Post-process** — HIP/heat treat must be validated for the implant family; NDE (often CT) for critical implants.

## Safety — process and powders

Metal PBF is an industrial process with real hazards:

- **Powder:** fine metal powders can be **flammable/combustible** (especially Al, Ti); keep inert handling, grounding, dust collection rated for metal dust, no ignition sources. Avoid uncontrolled vacuuming.
- **Inert atmosphere:** argon (or nitrogen on some steels) chambers create **asphyxiation** risk in poorly ventilated rooms; O₂ monitors and procedures matter.
- **Lasers / electron beams:** Class 4 laser safety, interlocks, eyewear; EB systems add vacuum and X-ray considerations per OEM.
- **Hot parts / plates, sharp supports:** burns and cuts during breakout.
- **Fumes / condensates:** filter changes and maintenance under OEM procedures; do not bypass gas-flow filters.
- **Chemical post-process:** etchants, solvents, HIP high pressure/temperature — separate industrial hygiene controls.

Polymer/resin AM adds VOC/isocyanate and UV-curable resin skin/eye hazards — different MSDS, same rule: follow OEM and local regs.

## Multi-laser / multi-beam systems

**How they help.** Several lasers scanning different regions of a large bed raise effective area rate. Idealized productivity scales toward the number of beams if work can be partitioned without interference:

$$
\dot{V}_{\mathrm{eff}}\lesssim N_{\mathrm{laser}}\,v\,w\,h
$$

[eq.mfg.am_multilaser_productivity] — an upper-bound idea; real gains are lower.

**How they limit / complicate.**

- **Calibration:** beams must share a common coordinate and focus map or seams show as property/geometry defects.
- **Thermal coupling:** nearby lasers heat each other’s zones → parameter maps differ from single-laser quals.
- **Gas-flow interaction:** more melt pools → more spatter/soot load; plume from one laser can attenuate another.
- **Software complexity:** scan-vector assignment, overlap stitching, and in-situ monitoring per beam.
- **Qualification:** multi-laser allowables are not automatically equal to single-laser allowables.

## Why gas flow and weld spatter matter (even in an argon chamber)

The chamber being full of argon only prevents bulk oxidation. It does **not** remove local process by-products:

1. The melt pool ejects **spatter** (hot droplets) and a metal **vapor plume**.
2. Condensed nanoparticles / soot can **attenuate or scatter the laser**, changing effective energy density mid-build.
3. Spatter landing ahead of the laser can create **inclusions, lack-of-fusion, or rough upskins**.
4. Cross-flow argon is designed to **sweep plume and spatter downstream** of the scan path into filters — direction and velocity matter relative to scan vectors.
5. Bad flow (recirculation, dead zones, clogged filters) correlates with defect bands and “random” porosity even when $E=P/(vht)$ looks fine on paper.
6. Multi-laser machines amplify this: plumes collide; gas system capacity becomes a first-order process parameter, not a facilities afterthought.

So argon chemistry and gas **dynamics** are both required for stable LB-PBF.

## Future and open challenges

Active problem areas: **wider aluminum and copper process windows**; **higher productivity** (multi-laser, larger beds) without losing quality; **in-situ monitoring** tied to accept/reject; **powder reuse economics** without property drift; **standardized allowables** across machines; **surface and fatigue** without expensive finishing; **sustainable powder supply**; **DfAM-aware generative tools** (supports, powder escape, anisotropy encoded, not bolted on); and **validated multi-physics** melt-pool/gas-flow models usable outside research labs.

## Limits and links

Guideline numbers move with machine, alloy, layer thickness, and parameter set. Capability should be shown with process qualification, witness coupons, and statistical process thinking ([eq.mfg.cpk_def], [Process capability](topic.html?id=process-capability)). See [Manufacturing overview](topic.html?id=manufacturing-overview) and [Materials overview](topic.html?id=materials-overview).
