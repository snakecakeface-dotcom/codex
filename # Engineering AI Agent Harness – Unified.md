# Engineering AI Agent Harness – Unified Playbook

**Executive blueprint:** The goal is a modular AI-powered engineering agent platform that can take high-level requirements (often in NL) and incrementally produce validated designs, simulations, and analyses across CAD, equation-based, system-level, CFD/FEA and optimization domains. Target users include multidisciplinary engineering teams (mechanical, aerospace, electronics, materials, etc.) and data scientists. Key use cases range from concept design (NL-to-parameterized CAD) through system modelling (NL-to-SystemModel) to multiphysics simulation (NL-to-OpenFOAM/MOOSE workflows) and optimization. The agent must handle well-defined tasks (e.g. generating parametric CAD from text, configuring a CFD case) and steer ambiguous tasks via interactive clarification (human-in-the-loop). *Scope boundaries:* pure generative outputs must be verified; safety-critical decisions (safety, manufacturability, final signoff) remain human-controlled. The system is **not** a black-box: all code, models, tool calls and data must be auditable. Critical design principles include *tool-specific plugins*, *retrieval-augmented grounding*, *iterative verify-check loops*, and *fine-grained traceability*. The agent must never arbitrarily invent new physics, misuse specifications, or modify core requirements without explicit user approval.

## Capability taxonomy and domain/tool matrix

- **Generative CAD:** Models solids/surfaces parametric or explicit. E.g. **FreeCAD** (open source, Python API, B-Rep CAD, parametric feature tree, LGPL license), **OpenSCAD** (script-based CSG geometry, open), **CadQuery/build123d** (Python API on OCCT, OpenCascade-based, open), **Onshape/FeatureScript** (commercial cloud CAD, JS-like API, parametric), **SolidWorks/Fusion 360** (commercial, APIs via COM/Python/C#, feature tree), **Rhino/Grasshopper** (commercial scripting, NURBS CAD), **Blender** (mesh-based, open, Python API). **Geometry libraries:** *OpenCascade* (kernel, C++/pythonOCC), *trimesh* (Python mesh), *manifold3d*, *libigl* (C++ geometry). **Interchange:** *ezdxf* (DXF), *IfcOpenShell* (IFC), *OpenUSD* (unified scene description). *Differentiation:* Native parametric CAD models (feature tree) vs meshes/point clouds. Tools like *meshio*, *PyVista/VTK* handle mesh conversion (including OpenFOAM meshes).

- **Equations & Scientific Computing:** Symbolic and numeric math libraries: **SymPy** (open-source Python CAS, BSD license), **Wolfram Mathematica** (proprietary), **Maple** (proprietary), **SageMath** (GPL open math environment), **Math.js** (JS math library with symbolic support). Units libraries: **Pint** (Python, BSD, units/dimensions), **Unyt** (JOSS, extends NumPy with units), **astropy.units** (Python, Astropy project). **Modelica tools:** Modelica standard (equation-based modeling) with compilers like **OpenModelica** (open source, GPL-like OSMC-PL), **Dymola** (commercial), **Modelica libraries** for domains. **Optimization/solver**: **CasADi** (open symbolic ODE/optimization, MIT license), **OpenTURNS** (stochastic modeling), **PySR/Operon/AI-Feynman** (symbolic regression for discovering equations), *FEniCS*, *FiPy* (PDE/FE solvers). **Benchmarks/datasets:** *AI Feynman datasets* (symbolic discovery), *PDEBench* (ML vs PDE tasks, NeurIPS’22), *MathBench/PhysBench/SciBench* (LLM reasoning benchmarks in math/physics), *NIST Reference Tables* for constants, units, etc.

- **System/MBSE modeling:** **SysML** (v1 and emerging v2 standard) with tools like *Cameo*, *Capella*, *Papyrus*, *SysON* (open-source SysMLv2), **Modelica/OpenModelica** for system-of-equations, **MATLAB/Simulink/Simscape** (proprietary block/diagram modeling), **Scilab/Xcos** (open alternative), **GT-SUITE/GT-THERM**, **Simcenter/Amesim**, **EcosimPro**, **SimulationX** (multi-domain). **MBSE elements:** requirements, block (BDD), internal (IBD), parametric (constraint) diagrams, activities, state-machines. **FMI/FMU** (model exchange standard), **SSP** (System Structure Parametrization). *Data exchange:* ReqIF, AP242 (CAD/PLM), OSLC/ReqIF for requirements. Interfaces: **Python APIs** (Simulink Engine API, OpenModelica OM Python, Capella via MBSE-XML or pycapella), **MATLAB Engine**, **Co-simulation** (FMI client/server). 

- **CFD / Multiphysics (OpenFOAM/MOOSE):** **OpenFOAM** (GPL, C++, text-based case files). **MOOSE** (INL, C++, input files in .i “Hierarchical Input Text”). Meshing tools: **gmsh** (open, geometry/mesh), **snappyHexMesh** (OpenFOAM native), CAD->mesh via *salome*, *tetgen*. Solvers: all OpenFOAM solvers (laminar/turbulence, etc.), MOOSE physics modules. *Pre/post:* ParaView, VisIt, Python analysis. Multi-fidelity: surrogate models (like **pymoo**, **Ax/BoTorch** for multiobjective search). Frameworks like **LangGraph/Parsl** to parallelize, **MPI frameworks** (Dask, Parsl). Known LLM projects: *MetaOpenFOAM*, *OpenFOAMGPT*, *ChatCFD*, *Foam-Agent 2.0*, *SwarmFoam*. *MOOSE agents:* *MooseAgent*, *MOOSEnger*, *AutoMOOSE*. *Benchmarks:* *FoamBench* (CFD LLM eval). *Integrations:* Python bindings (PyFoam), **MOAB** meshes, **Ansys**/STAR-CCM (commercial) not directly AI-integrated.

- **Cross-domain orchestration:** Requirements linking (UML SysML/ReqIF), traceability (Jira/Polarion integration). Data provenance: ontologies (e.g. PROV-O), or domain KR like FMI, **SSP**, **OSLC**. *Optimization/Design space*: integration of **BoTorch/Ax**, **pymoo**, **Dakota**. *Manufacturability checkers* (e.g. CAD analysis). *Safety and standards:* ISO 26262 (automotive), FMEA principles. *Digital twin:* real-time data connectivity via MQTT, OPC-UA for sensor data linking to simulation. These aspects are largely systems-integration rather than single tools, requiring custom pipelines and logging (e.g. MLflow for metrics, Data Version Control). 

In summary, each tool/library must be catalogued with its *domain*, *artifact type* (e.g. “`.step` CAD, `.i` input, `Brep` file, Python module”), *automation interface* (CLI/API/RPA), *licenses*, *data formats*, *MVP operations*, etc. For example, OpenFOAM (GPL3, case directory of text files and mesh, CLI and C++ API, typically run via shell scripts or PyFoam; basic operations: create blockMeshDict, set BCs, run `simpleFoam` etc., validation by `foamCheckMesh`). 

## Evidence-based project/resource catalogue

**CAD/Geometry:** *Text2CAD* (Khan et al 2024, NeurIPS) – parametric CAD from text, dataset of 170K models. *CAD-Recode* (Rukhovich et al 2024/25, arXiv) – reverse-engineer parametric CAD from point clouds using LLMs. *CAD-Assistant* (Mallis et al 2024, arXiv) – a VLLM agent using FreeCAD API to solve CAD tasks. *SkexGen* (S. X. Xu et al 2022, ICML) – transformer to generate sketch/extrude sequences. *BrepGen* (X. Xu et al 2024, TOG) – diffusion model to generate Boundary-Representation CAD. *SolidGen* (Xu et al 2022) – autoregressive B-Rep generative model. *ShapeGPT* (Yin et al 2025) – LLM generating “shape tokens” (point cloud/building blocks) from NL/image. *DeepCAD* (Wu et al 2021) – dataset of 174K CAD/steps from Fusion 360. *Text2Shape* (research): mapping text to 3D shapes (mesh, part-aware); *SkexGen* (ICML 2022); *BrepGen* (SigGraph 2024) all available code on GitHub. *Diff tools:* OCC, CGAL for geometry editing. *Meta-tools:* *Speckle* (MIT, open data exchange for AEC).

**Equations/ML:** *SymPy* (PeerJCS 2017) – symbolic Python CAS, BSD licensed. *SageMath* (GPL) – combines many math libraries. *Math.js* – JS math library (symbolic parser, units). *Pint*, *Unyt* – units libraries (BSD, JOSS 2018). *Modelica* (45+ libs) with *OpenModelica* (GPL/OSMC-PL), *CasADi* (LGPL) for optimization, *PySR*, *Operon* (MIT) for symbolic regression. *Feynman datasets* (100 equations ground truth). *PDEBench* (Takamoto et al 2022, NeurIPS) – benchmark suite of 11 PDEs with data/code. *NIST digital library* – constants, material properties. *Units standards:* SI, NIST. *Benchmarks:* *SciBench* (scientific computing tasks for LLMs), *MathBench* (math problem solving). *CasADi* (optimized ODE/PDE solving).

**System modeling:** *SysML v2/KerML* (OMG standard, SysML v2 draft 2025) – languages for architecture. *Capella* (open-source MBSE, Arcadia method). *SysON* – web-based SysML v2 (by MBSE Association). *Cameo Systems* (No Magic, MagicDraw). *Simulink/Simscape* (MathWorks, proprietary, block diagrams). *GT-SUITE* (Gamma Technologies, proprietary). *Scilab/Xcos* (open, Simulink-like). *Amesim*, *EcosimPro*, *SimulationX* (commercial multi-physics). *FMI 2.0/3.0* support: *OpenModelica*, *Dymola*, *Simulink FMUs*. *SSP (System Structure Parametrization)* – draft standard for “systems-of-systems” projects. *Capella/KerML* mapping: Capella’s internal model vs SysML v2 artifacts (Arcadia’s notion of operational/integration architecture). *API’s:* *MATLAB Engine API*, *OpenModelica Python API*, *Simscape.* *Repositories:* Modelica libraries (Modelica Standard Library v4.0, FMI Library, etc). *MBSE datasets:* SysML sample models (SOS Benchmark).

**CFD/Multiphysics:** *OpenFOAM* (v12, GPL) – source code, user guide. *pyFoam* (Python wrappers). *OpenFOAM plus:* pre/post tools (ParaView, EnSight). *MOOSE* (current v?) – INL code, extensive modules. *MOOSE Stochastic Tools* – random sampling plugin. *CFD/FE frameworks:* *FEniCS*, *deal.II*, *SOFA* for FEA. *Mesh tools:* Gmsh (C++, MIT), snappyHexMesh (OF), *netgen*. *Meta-projects:* *MetaOpenFOAM* (CPMS/2024, multi-agent, LangChain), *OpenFOAMGPT* (2019, local GPT agent), *ChatCFD* (Fan et al 2025), *Foam-Agent* (Yue et al 2025), *SwarmFoam* (2026). *MOOSE Agents:* *MOOSEnger* (INL 2026), *MooseAgent* (China 2025), *AutoMOOSE* (Argonne 2026), *MOOSE-Copilot* (ACL 2026, interactive assistant). *Optimization:* *Dakota*, *pymoo*, *BoTorch/Ax* for tuning. *Benchmark:* *FoamBench* (CFD LLM), *MeshBench* (mesh generation). *Repositories:* OpenFOAM wiki, foam-extend, archives; MOOSE docs, Git repos for apps (phase-field, thermal hydraulics). *Licenses:* FVM solvers (OpenFOAM GPL), MOOSE (BSD 3?).

**Orchestration:** *LangChain* (MIT, Python LLM workflows), *LangGraph* (LangChain component for directed workflows). *Parsl* (Python parallel scripting, Apache). *Metagpt* (multi-agent generator by Shanghaitech). *MCP (Model Context Protocol)* and *Foyer* (??). *Workflow engines:* *Airflow*, *Argo Workflows* (HPC pipelines). *CoPilot frameworks:* *Haystack* (RAG for doc QA). *Knowledge bases:* *LangSmith* for logging LLM runs. *Vector DBs:* *Chroma*, *Milvus*, *Pinecone* for document embedding. *Graph DBs:* *Neo4j*, *Arangodb* for knowledge graphs. *Memory frameworks:* *Retrieval plugins in LangChain*. *Engineering knowledge:* Standards (ISO/IEC 42010, ISO 10303 STEP, etc.) should feed RAG. *Avoiding hallucination:* keep strict schema, ground in code (e.g. restrict LLM to syntax trees). 

Each item above should be cited with references (papers, official docs, repos). Many specifics (e.g. license, interface, known limitations) come from official docs or papers; cite license from official site when possible. *Unverified leads:* Terms like “CADTalk” or “CFDagent” were not found; either ignore or mark as rumor. We focus on well-documented projects only.

 This schematic (adapted from LangChain docs) illustrates two agentic patterns. On the left, **workflows** are fixed sequences of steps (e.g. *prompt chaining*, *parallel tasks*, or *multi-agent orchestration* in a predetermined order). On the right, an **agent** dynamically plans: an LLM call generates a tool **action**, receives tool output and *feedback*, and loops. In our architecture, agent workflows (dynamic tool use) are combined with retrieval-augmented steps and verification checks.

## Unified agent architecture

A robust engineering agent uses **multi-agent orchestration** (each specialist agent handles a subtask) within a **planner/executor** loop. Inspired by MetaOpenFOAM/MetaGPT and AutoMOOSE, we assume roles like *Requirement Analyst*, *System Architect*, *CAD Designer*, *Mesher*, *Simulator*, *Optimizer*, *Verifier*. A top-level *Controller* oversees state and sequences: it issues tasks (e.g. “generate CAD skeleton”) to sub-agents and integrates results. We recommend a *planner that builds a task graph (DAG)* from requirements, and a *contextual tool router* that chooses sub-agents based on state (LangChain/Metagpt style). Tools (CAD API, solver CLI) are invoked via *MCP-like tool adapters* exposed as functions to LLMs. A *stateful memory* (knowledge graph) holds IR artifacts and links (e.g. “component X output port flows to component Y input”). *Checkpoints*: after each major stage (e.g. CAD->mesh->solve), run checks (schema, units, mesh quality) and *checkpoint* the system state for traceability and rollback. *Human-in-the-loop*: design reviews and approval gates interrupt automation (e.g. final review before manufacturing) – like in MOOSEnger’s interactive pipeline. Logging and observability are crucial: use LangGraph, LangSmith or custom logs to record each LLM prompt, tool call, and result.

## Canonical engineering IR

We propose a **JSON-schema based IR** unifying domains. Each IR object has a **type** (Requirement, SystemBlock, Geometry, Equation, Mesh, Experiment, Objective, Constraint, etc.) with versioned attributes. For example, a *Component* has `{id, type, ports: [{name, type}], params: {...}, geometryRef, eqnsRef}`. *Ports/connectors* carry type signatures (flow, signal, power) and units. *Geometry* entries reference CAD files or parametric ops (e.g. a list of OpenCASCADE operations), plus bounding box. *Equations* use a symbolic AST (e.g. Sympy JSON) with declared units (e.g. “p: Pressure [Pa]”) and attach to component contexts. *Mesh* objects reference volume/surface meshes (with meshID, refinement, regions). *Solvers* field encapsulates OpenFOAMCase or MOOSE input file (string or structured). *Experiments* contain initial/boundary conditions as typed fields. *Objectives/Constraints* list metric formulas (e.g. stress < limit). *Uncertainty* entries use standard names (e.g. “Normal(μ,σ)”) and link to parameters. *Provenance* fields point to source snippet or versioned baseline (e.g. a Git commit for CAD file) with citation (Stanford’s PROV model).

This IR maps to native tools: e.g. a **SysML block** becomes an IR SystemBlock; **Requirement doc** parsed into IR Requirements; a Modelica `.mo` file corresponds to IR Equations/Parameters. *Lossy vs lossless*: Converting SysML diagrams to IR is lossy (diagrams lose semantics) but IR->diagram can be 1:1. Converting CAD to mesh is lossy (detail lost) whereas mesh->CAD (via reconstruct) is nearly impossible. We maintain both parametric and mesh artifacts in IR to support roundtrips.

*Example:* For a simple thermal-electrical node (heatsink with a resistor), IR might have one Block “Heatsink” with ports “Tin, Tout, Uin, Uout”; equations linking thermal resistance to geometry; Geometry as extrude(…), Mesh with two zones (solid/fluid); a Simulation Experiment linking electrical input to thermal solve; Objective “maximize heat flux subject to T<100°C”. This IR can generate a Simulink flow or MOOSE input via mapping: SysML ports → Modelica connectors; Equations → Modelica + test parameters; Geometry → FreeCAD script; Mesh → Gmsh; solver choice via metadata (e.g. “use OpenFOAM incompressible”); and FMI encapsulation for co-simulation. (Full schema in Appendix.)

## RAG and engineering knowledge architecture

We build a hybrid knowledge base: **vector and structured**. **Document ingestion:** source code (API defs, CAD feature scripts), manuals (PDFs via OCR), benchmarks, standards (STEP, SI), and *component libraries* (e.g. Spring, Bolt specs). Preprocessing uses parsers/AST for code (extract classes/interfaces), NLP for text (requirement extraction). Chunking: split by function/class for code, section for docs, ensure unit consistency. Build a **knowledge graph** of entities: CAD features, equations, materials, solver settings, linking by semantic roles (e.g. “Material X has conductivity Y”).

**Vector store:** embed chunks with models fine-tuned on technical text (e.g. code-aware LLMs); tag with type (doc vs code vs forum). Use Milvus/Weaviate for similarity search, respecting versioning. **Lexical store:** Elasticsearch for exact specs, code search. At query time, retrieve relevant docs by keywords and vector similarity, then feed into LLM. e.g. for “oxygen diffusion coefficient”, get NIST tables via text query. **Avoiding hallucinations:** Employ validator agents: after each LLM output, check for out-of-vocabulary terms or out-of-range values (via units check using Pint/Unyt). E.g. if LLM writes “copper density = 8e6 g/m^3”, unit-checker flags it as wrong dimension (should be kg/m^3). For new components, check against known DB (CAD name similarity check). Document provenance: every retrieved snippet carries a citation link (like [67]) that the LLM can embed. Use fine-grained control: do not allow generation of undocumented symbols – restrict generation to known variable names from IR schema.

Indexing recipes: e.g. CAD patterns (text and geometry) go to vector+spatial index (FAISS+embeddings). Equations and code go to graph DB (Neo4j linking funcs/eqns). Benchmarks (like PDEBench) loaded with metadata (equation type, domain). All retrieval should respect *access rights* (some docs internal).

## Model generation and execution loop

**1. Requirement analysis:** Agent parses NL requirements (via RAG on requirement docs) into IR Goals/Constraints. If ambiguity, ask clarifying questions.  
**2. Representation selection:** Decide toolchain per subgoal: e.g. for geometry tasks use CAD agent; for fluid flow use OpenFOAM agent.  
**3. Component/library retrieval:** Pull verified IR patterns: e.g. "cylinder with holes" from CAD library; "Ohm’s law" equation from physics library.  
**4. IR construction:** Populate IR slots. E.g. define Block “Pipe” with diameter param, port “flow_in”.  
**5. Artifact generation:** For each domain:  
- *CAD adapter:* call FreeCAD/Onshape API to create parts/drawings (script-generated), validate with constraints solver (CGAL?).  
- *SysML adapter:* via SysML v2 tooling or Capella plugin generate block diagrams.  
- *Equation adapter:* use SymPy or Modelica templates to generate equations, check units (Astropy).  
- *OpenFOAM adapter:* write case files (blockMesh, setFields etc) and run `checkMesh` for topology.  
- *MOOSE adapter:* write .i input files, run lightweight “-dryrun” to validate syntax.  
**6. Simulation:** Execute solver calls (serial or HPC via Parsl).  
**7. Diagnosis and iteration:** If failure (non-convergence, poor mesh), use error parser: e.g. in OpenFOAM catch boundary mismatch, trigger repair agent; in MOOSE use built-in error locator. Iterate repairs (up to limit). If solution obtained, run analytics (stress, flow fields).  
**8. Validation:** Compare results to analytical formula or experimental data (if available). Compute error metrics and uncertainty (using tools like BoTorch for Bayesian error bars). If objectives not met, modify design variables (automated loop or user intervention).  
**9. Reporting:** Produce human-readable report linking results to requirements, citing tools and data used (provenance trail).  
**Stop conditions:** Either all constraints satisfied with high confidence and no errors, or human oversight triggers termination. At each major step impose *confidence gates*: e.g. if LLM uncertainty high or tool outputs inconclusive, ask for review.

## Domain adapters (implementation sketches)

- **CAD adapter:** Interface to FreeCAD/CadQuery: methods `createSketch`, `extrude`, `applyConstraint`. Minimal: instantiate document, apply sequential features. Version-check FreeCAD compatibility. Provide operations: create primitives (cube, cylinder, hole), Boolean, constraints. For Onshape: use REST API (OAuth, JSON FeatureScript). Input: IR geometry (primitives + params). Output: parametric model file and exported STEP. Validate: ensure no self-intersecting geometry (meshing check, [77] extruded sample).  
- **Equation adapter:** Use SymPy or Modelica: input IR equations (structure) → Python code. Capabilities: symbolic simplification, ODE solver auto-generation. Validate: unit-check (Pint). If transformation fails, split equations or ask user. For Modelica, use OM API to compile test model.  
- **SysML adapter:** Use OpenMBEE or SysON: input IR components/diagrams, output SysML v2 models. Check consistency (all ports connected). Provide traceability links (SysML tag referencing requirement ID).  
- **OpenFOAM adapter:** Tools: Python bindings (PyFoam) or CLI wrappers. Required ops: generate blockMeshDict from IR geometry (coordinate param), set BCs from IR (sliding wall, velocity inlet), run snappyHexMesh if needed (geometry file), set fvSolution. Provide template dictionaries to fill. On errors, diagnostics agent identifies issue (e.g. missing face).  
- **MOOSE adapter:** Plugins for each physics: Input writer agent maps IR blocks to MOOSE objects (Kernels, BCs). Offer plugin for common physics (heat conduction, Navier-Stokes, elasticity). Provide grammar for .i files. Validation: use syntax grammar pre-check and MOOSE runtime as oracle.  
- **Meshing adapter:** If CAD present, call Gmsh (via Python) to mesh volumes, output .msh for OpenFOAM or .vtk. If only geometry, use snappyHexMesh (requires solid mesh as input). After mesh, compute quality metrics (skew, aspect), refine if needed.  
- **Optimization adapter:** Connect to BoTorch/Ax or pymoo: expose IR parameters as search space, objectives from simulation outputs. Handle error cases (failed evaluation) gracefully.  
- **FMI/SSP adapter:** When co-simulation needed: export SysML or Simulink to FMU (or use existing FMU libraries) and coordinate simulation (via e.g. PyFMI). Ensure trace of units across FMUs.

For each, document operations (e.g. Python pseudo-code) and test suite (unit tests feeding synthetic IR to ensure correct output). Limitations: GUI-only functions (e.g. solid modeling interactive) must be done via RPA or skipped. Always allow manual user handoff at integration points.

## Validation and safety

Perform *syntactic checks* (JSON schema validation), *dimensional analysis*, *unit consistency* (using Pint) at each IR step. *Topology checks:* mesh connectivity, CAD manifoldness (use OCC BRep checks). *Physics invariants:* energy conservation, sign of quantities (e.g. positive mass) – catch via assertions. *Solver checks:* convergence flags (tolerances), check residuals. *Model equivalence:* if both FEA and analytical model exist (one-d problems), compare results. *Requirements coverage:* track which requirements have corresponding IR nodes. *Traceability:* ensure each decision/tool invocation cites source (e.g. LLM prompt, retrieved doc) for audit. *Manufacturability:* simple check (features sizes above tool limits, via CAD analyzing). *Security:* vet any fetched code/scripts (e.g. only run known libraries, sandbox shell calls; disallow inline Python from LLM without review). *Prompt injection:* sanitize retrieved documentation and code examples, remove malicious content. *Risk tiers:* e.g. Tier 1 (safe, purely software modeling), Tier 2 (design affecting safety-critical systems), Tier 3 (automation of physical actuation). For Tier ≥2, require human sign-off at key checkpoints. For network/cloud execution, ensure isolated containers, secrets (API keys) are encrypted, job queue for HPC to throttle resource usage.

## Benchmark program

**Existing datasets:** Use *NL-to-SysML* tasks from SysML literature or practice examples; *NL-to-system model* (use iACE or INCOSE examples); *NL-to-equations* (DeepMath dataset, symbolic reg tasks); *NL-to-CAD* (Text2CAD annotated tasks); *CAD-to-mesh-to-CFD* (e.g. Flow around a wing: compare LLM-generated OpenFOAM case to reference). *MOOSE multiphysics:* queries like “simulate heat diffusion in a 2D rod with insulated boundaries” with reference solutions. *Change impact:* e.g. change spec “increase height by 10%” and evaluate propagation. *Hidden tests:* keep a set of engineering problems secret (classified by domain and difficulty). *Metrics:* execution success rate (pass/ fail of solver runs), simulation accuracy (L2 error vs known solution), compliance with requirements (binary), number of iterations to converge, human effort saved, and *fidelity score* (like ChatCFD’s physical fidelity). Use *expert review* of final designs for plausibility. Ensure test chains are version-pinned and isolated to avoid leaked answers (no internet retrieval on hidden cases).

## Recommended implementations

**Open-source-first stack:**  
- *Reasoning models:* use local or open models (e.g. **Gemma 2.0** or **LLaVA-Next** if available) to avoid vendor lock-in.  
- *Orchestration:* **LangGraph** (open) + **Parsl** (open HPC).  
- *Containerization:* Docker/Singularity images per tool (FreeCAD, OpenFOAM, MOOSE).  
- *Vector DB:* Milvus/Chroma (open), *Knowledge graph:* Neo4j or Apache Jena.  
- *Integrations:* Python ecosystem (PySympy, PyVista, pint, astropy).  
- *UI:* web front-end with Streamlit or custom React dashboard (embedding agent logs).  

**Commercial-enhanced stack:**  
- Use **Onshape FeatureScript** for cloud CAD (well-supported, native parallel update).  
- **Simulink/Simscape** for control systems (leveraging MathWorks toolchain).  
- **LangChain Cloud** or **Anthropic QAs** for RAG knowledge (if needed).  
- **Data governance:** keep all data (CAD, docs) in internal repository (Git/Git-LFS) with IAM.

Tradeoffs: Open-source avoids licensing fees and fosters auditability, but may lack polished UIs. Commercial tools have support and specialized components (e.g. GT-THERM for engine cycles) but cost money and may limit automation (e.g. no headless CAD).

*Compute:* Multi-GPU for LLM calls; CPU clusters for simulations (use Parsl to submit to SLURM). Model serving on-premise if confidentiality is needed.

## MVP-to-production roadmap

**Phase 1 (MVP):**  
- **Deliverables:** Agent that handles a narrow use-case end-to-end. *Example slice:* NL → CAD parametric sketch → blockMesh → simple OpenFOAM laminar flow → results plot. User story: “Design a rectangular channel of width W to achieve flow rate Q; generate geometry, mesh, simulate, return velocity field and compliance with Q.”  
- **Scope:** No heavy editing of IR; fixed engineering profile (e.g. thermal-fluid only).  
- **Effort:** ~3-6 months for core team (engineer+ML dev) to integrate CAD API, basic RAG (wiki+ChatGPT), OpenFOAM wrapper (blockMesh, icoFoam).  
- **Risks:** LLM hallucinating CAD commands; mesh generation issues. Mitigate by using fixed templates and pre- and post-checks.  
- **Acceptance tests:** Pre-defined tasks (simple extrude, known solution with one solver). Output must meet tolerance and have trace logs.  
- **Backlog:** Integrate more tools (MOOSE), add feedback loops.

**Phase 2:**  
- Expand domains (add system modelling, MOOSE, multi-objective optimization).  
- Develop IR schema and persistent memory, incorporate MOOSEnger-like harness.  
- Start automating verification (unit checks, simple statistical validation).  
- Start building UI for user to view agent steps and results.

**Phase 3 (beta):**  
- More robust RAG: ingest internal docs, standard libraries.  
- Parallel/distributed execution via Parsl/LangGraph.  
- Multi-agent orchestration matured (task decomposition via LLM).  
- Pilot deployment on a real engineering project (e.g. design of a heat exchanger from spec).  
- Security audits.

**Phase 4 (production):**  
- Full cross-domain support.  
- Expand bench tasks (CE/FEA loops, digital twin integration).  
- Monitoring, user management, scaling (Kubernetes/HPC).  
- Certification for safety-critical use if needed (documented processes).

Backlog: Data management, more benchmarks, advanced UI, alternative LLMs.

## Agent instructions and tool manifest

*System role:* The AI agent is an **Engineering Orchestrator**, not a generic chatbot. It must *always* ground answers in actual tools and data. It should follow **Structured RAG principles**: retrieve engineering docs and cite them, use deterministic functions for heavy-lifting. It should ask clarifying questions if spec is underspecified. Do not hallucinate any equations, feature names, or compliance claims. Only propose values within realistic bounds (check with known data). Always output final designs in the agreed IR JSON and generate Markdown reports referencing sources. 

*Tool usage:* The tool registry (machine-readable manifest) lists tools like:
```
- tool: "FreeCAD"
  type: "CAD kernel"
  interface: "Python API"
  commands: ["openDocument", "addBox", "extrude", "setConstraint"]
  version: "0.20"
  license: "LGPL"
  input_format: "JSON/CAD-IR"
  output_format: ".fcstd + STEP"
- tool: "OpenFOAM"
  type: "CFD solver"
  interface: "CLI, Python wrappers"
  commands: ["blockMesh", "snappyHexMesh", "simpleFoam"]
  version: "12"
  license: "GPLv3"
  ...
```
The agent should select tools by matching IR tasks to tool capabilities. E.g. geometry editing uses CAD tools, equations use Sympy/Modelica.

*Clarification rules:* Always restate ambiguous requirements (e.g. “By 1.5 m/s inlet? which outlet condition?”) and pause for user input if critical info is missing.

*Output requirements:* Every answer must be accompanied by evidence. When reporting results, include the source of each numeric or design element (e.g. “conductivity of aluminum (Al) is 205 W/m·K, from [relevant ref]”). If using code-generated values, include code provenance (commit hash).

*No-fabrication:* Never invent a standard or a tool that does not exist. If a needed tool is not in registry, propose using generic Python or ask user. Never pretend the agent has physical actuators to change the real world; all actions produce digital artifacts.

*Escalation:* If an IR transformation fails repeatedly or confidence is low, switch to human in loop: “Unable to finalize design automatically, requesting expert review on [issue]”.

**Appendix:** Include **decision tables** for tool selection (e.g. if problem type = thermal, use MOOSE or Simscape), **glossary** of terms (LLM, RAG, MCP, etc.), and **reading list** of references (the above citations plus key papers on LLM agents, MBSE standards, OpenFOAM manuals). 

**Cutoff:** All information is current as of late 2026 (sources up to Nov 2026 have been consulted). Any speculative products or future claims are clearly marked as “conceptual” unless validated by citations. 

I think this is an excellent project. I'd approach it as building a Thermal-Hydraulics Engineering Equation Compendium: a structured technical reference covering the fundamental physics, engineering relationships, empirical correlations, design equations and numerical methods used in thermal-hydraulic analysis.

Given the breadth of thermal engineering, CFD, heat exchangers and system-level modelling, I'd make this substantially more comprehensive than a conventional heat-transfer formula sheet.

The important thing is to build a taxonomy first, so that we can systematically expand each subject without missing entire areas of the discipline.
Thermal-Hydraulics Engineering Equation Compendium
1. Proposed classification
I'd divide the subject into 16 major categories.
A. Fluid mechanics and conservation laws
Continuity, momentum, Navier–Stokes, Bernoulli, vorticity and integral control-volume equations.B. Thermodynamics and energy
First and second laws, enthalpy, entropy, internal energy, specific heats and thermodynamic processes.C. Heat conduction
Fourier's law, heat diffusion, thermal resistance, contact resistance and transient conduction.D. Convection and fluid heat transfer
Newton's law of cooling, boundary layers, Nusselt, Reynolds and Prandtl correlations.E. Thermal radiation
Stefan–Boltzmann, emissivity, view factors, radiation networks and participating media.F. Internal flows and pressure losses
Darcy–Weisbach, friction factors, minor losses, pipe networks and hydraulic diameter.G. Pumps, fans and turbomachinery
Pump power, head, affinity laws, system curves, efficiency and cavitation.H. Heat exchangers
LMTD, ε-NTU, overall heat transfer coefficients, effectiveness, pressure drop and sizing.I. Two-phase flow and boiling
Flow regimes, void fraction, quality, boiling curves, critical heat flux and condensation.J. Compressible flow
Mach number, isentropic flow, choking, Fanno flow, Rayleigh flow and shock waves.K. Porous media and compact heat exchangers
Darcy, Forchheimer, permeability, packed beds, fin efficiency and porous heat transfer.L. Fluid properties and equations of state
Ideal gases, real gases, property derivatives, viscosity, conductivity and equations of state.M. Transient thermal-hydraulics
Lumped capacitance, thermal time constants, transient energy balances and hydraulic transients.N. Nuclear thermal-hydraulics
Fuel rod heat transfer, coolant channels, subchannel analysis, reactor energy balances and CHF.O. Dimensional analysis and similarity
Buckingham Pi theorem, dimensionless groups, scaling laws and similitude.P. Numerical methods and CFD
Discretisation, finite volume methods, stability, convergence, turbulence models and numerical heat transfer.
2. Core equation master list
Here is the first-pass equation inventory. This is the foundation we can expand into individual equation records.
A. Fluid mechanics and conservation laws
Foundational physics
ID	Equation	Description
FM-001	\(\dot m=\rho A V\)	Mass flow rate
FM-002	\(\nabla\cdot(\rho\mathbf{u})+\frac{\partial\rho}{\partial t}=0\)	Differential continuity
FM-003	\(\dot m_1=\dot m_2\)	Steady mass conservation
FM-004	\(\sum \mathbf F=\frac{d}{dt}\int_{CV}\rho\mathbf u\,dV+\int_{CS}\rho\mathbf u(\mathbf u\cdot\mathbf n)dA\)	Integral momentum
FM-005	\(\rho\frac{D\mathbf u}{Dt}=-\nabla p+\rho\mathbf g+\nabla\cdot\boldsymbol\tau\)	Navier–Stokes momentum
FM-006	\(p+\frac12\rho V^2+\rho gz=\text{constant}\)	Bernoulli equation
FM-007	\(q=\frac12\rho V^2\)	Dynamic pressure
FM-008	\(Re=\frac{\rho VD}{\mu}\)	Reynolds number
FM-009	\(D/Dt=\partial/\partial t+\mathbf u\cdot\nabla\)	Material derivative
FM-010	\(\omega=\nabla\times\mathbf u\)	Vorticity
FM-011	\(\tau=\mu\frac{du}{dy}\)	Newton's law of viscosity
FM-012	\(\nu=\mu/\rho\)	Kinematic viscosity
Additional subjects: boundary-layer theory, potential flow, stream functions, circulation, turbulent kinetic energy and momentum integral equations.
B. Thermodynamics and energy
ID	Equation	Description
TH-001	\(Q-W=\Delta U\)	First law, closed system
TH-002	\(\dot Q-\dot W=\frac{dE_{CV}}{dt}+\sum\dot m h_{\text{out}}-\sum\dot m h_{\text{in}}\)	Steady-flow energy framework
TH-003	\(h=u+pv\)	Specific enthalpy
TH-004	\(du=c_vdT\)	Ideal-gas internal energy
TH-005	\(dh=c_pdT\)	Ideal-gas enthalpy
TH-006	\(c_p-c_v=R\)	Mayer's relation
TH-007	\(pv=RT\)	Ideal gas law
TH-008	\(ds=\frac{\delta q_{\rm rev}}{T}\)	Entropy definition
TH-009	\(\Delta S_{\rm universe}\geq0\)	Second law
TH-010	\(\eta=W_{\rm useful}/Q_{\rm input}\)	Thermal efficiency
TH-011	\(COP=Q_{\rm useful}/W_{\rm input}\)	Coefficient of performance
TH-012	\(\Delta h=c_p\Delta T\)	Sensible enthalpy change
C. Heat conduction
ID	Equation	Description
HC-001	\(q''=-k\nabla T\)	Fourier's law
HC-002	\(\dot Q=-kA\frac{dT}{dx}\)	One-dimensional conduction
HC-003	\(\frac{\partial T}{\partial t}=\alpha\nabla^2T\)	Heat diffusion
HC-004	\(\alpha=\frac{k}{\rho c_p}\)	Thermal diffusivity
HC-005	\(R_{\rm cond}=\frac{L}{kA}\)	Plane-wall resistance
HC-006	\(R_{\rm cyl}=\frac{\ln(r_o/r_i)}{2\pi kL}\)	Cylindrical resistance
HC-007	\(R_{\rm sph}=\frac{1}{4\pi k}\left(\frac1{r_i}-\frac1{r_o}\right)\)	Spherical resistance
HC-008	\(\dot Q=\frac{\Delta T}{R_{\rm th}}\)	Thermal resistance method
HC-009	\(Bi=\frac{hL_c}{k}\)	Biot number
HC-010	\(Fo=\frac{\alpha t}{L_c^2}\)	Fourier number
HC-011	\(\dot Q=h_cA_c(T_1-T_2)\)	Contact conductance
HC-012	\(\eta_f=\frac{\dot Q_f}{\dot Q_{f,\max}}\)	Fin efficiency
Further topics include multilayer walls, critical insulation radius, semi-infinite solids and analytical transient conduction solutions.
D. Convection and heat transfer correlations
ID	Equation	Description
CV-001	\(\dot Q=hA(T_s-T_\infty)\)	Newton's cooling law
CV-002	\(Nu=\frac{hL}{k}\)	Nusselt number
CV-003	\(Pr=\frac{\mu c_p}{k}\)	Prandtl number
CV-004	\(Gr=\frac{g\beta\Delta TL^3}{\nu^2}\)	Grashof number
CV-005	\(Ra=GrPr\)	Rayleigh number
CV-006	\(Nu=f(Re,Pr)\)	Forced convection correlation
CV-007	\(Nu=CRe^mPr^n\)	Generic power-law correlation
CV-008	\(h=\frac{Nu\,k}{L}\)	Heat transfer coefficient
CV-009	\(Pe=RePr\)	Peclet number
CV-010	\(St=\frac{Nu}{RePr}\)	Stanton number
Specific correlations to catalogue separately:
- Dittus–Boelter
- Sieder–Tate
- Gnielinski
- Colburn j-factor
- Churchill–Bernstein
- Hilpert
- Zukauskas
- Natural convection over vertical plates
- Natural convection in enclosures
E. Thermal radiation
ID	Equation	Description
RD-001	\(E_b=\sigma T^4\)	Blackbody emissive power
RD-002	\(\dot Q=\epsilon\sigma A(T_s^4-T_{\rm sur}^4)\)	Simplified radiation exchange
RD-003	\(\alpha+\rho_r+\tau_r=1\)	Radiation energy balance
RD-004	\(J=\epsilon E_b+(1-\epsilon)G\)	Radiosity
RD-005	\(\dot Q_{12}=\sigma A_1F_{12}(T_1^4-T_2^4)\)	Blackbody exchange
RD-006	\(A_1F_{12}=A_2F_{21}\)	Reciprocity relation
F. Internal flows and pressure losses
Essential engineering design
ID	Equation	Description
FL-001	\(\Delta p=f\frac{L}{D}\frac{\rho V^2}{2}\)	Darcy–Weisbach
FL-002	\(\Delta p=K\frac{\rho V^2}{2}\)	Minor losses
FL-003	\(f=64/Re\)	Laminar pipe friction
FL-004	\(\frac1{\sqrt f}=-2\log_{10}\left(\frac{\epsilon/D}{3.7}+\frac{2.51}{Re\sqrt f}\right)\)	Colebrook–White
FL-005	\(V=\sqrt{\frac{2\Delta p}{\rho}}\)	Ideal velocity from pressure difference
FL-006	\(D_h=\frac{4A}{P_w}\)	Hydraulic diameter
FL-007	\(\Delta p=\rho g\Delta z\)	Hydrostatic pressure
FL-008	\(P_{\rm hydraulic}=\Delta p\dot V\)	Hydraulic power
FL-009	\(\Delta p=f\frac{L}{D_h}\frac{\rho V^2}{2}\)	Duct friction
FL-010	\(f=f(Re,\epsilon/D)\)	General friction relationship
We should also include Moody chart relationships, equivalent lengths, series/parallel pipe networks and local loss coefficients.
G. Pumps and turbomachinery
ID	Equation	Description
PU-001	\(P_h=\rho g\dot V H\)	Hydraulic pump power
PU-002	\(\eta_p=P_h/P_{\rm shaft}\)	Pump efficiency
PU-003	\(H=\Delta p/(\rho g)\)	Pump head
PU-004	\(NPSH_a=\frac{p_{s,\rm abs}-p_v}{\rho g}+\frac{V_s^2}{2g}\)	Available NPSH at suction section
PU-005	\(\dot V_1/\dot V_2=N_1/N_2\)	Affinity law: flow
PU-006	\(H_1/H_2=(N_1/N_2)^2\)	Affinity law: head
PU-007	\(P_1/P_2=(N_1/N_2)^3\)	Affinity law: power
PU-008	\(H_{\rm sys}=H_{\rm static}+K\dot V^2\)	System curve
H. Heat exchangers
Major engineering discipline
ID	Equation	Description
HX-001	\(\dot Q=\dot m c_p(T_{\rm out}-T_{\rm in})\)	Fluid energy balance
HX-002	\(\dot Q=UA\Delta T_{lm}\)	LMTD method
HX-003	\(\Delta T_{lm}=\frac{\Delta T_1-\Delta T_2}{\ln(\Delta T_1/\Delta T_2)}\)	Log mean temperature difference
HX-004	\(\dot Q=\epsilon C_{\min}(T_{h,i}-T_{c,i})\)	Effectiveness method
HX-005	\(NTU=\frac{UA}{C_{\min}}\)	Number of transfer units
HX-006	\(C=\dot m c_p\)	Heat capacity rate
HX-007	\(C_r=C_{\min}/C_{\max}\)	Capacity ratio
HX-008	\(\frac1U=\frac1{h_i}+R_{f,i}+\cdots+\frac1{h_o}\)	Overall resistance, simplified planar basis
HX-009	\(\dot Q=UAF\Delta T_{lm}\)	Corrected LMTD
HX-010	\(\eta_o=1-\frac{A_f}{A_t}(1-\eta_f)\)	Overall surface efficiency
We will eventually need separate sections for:
- Parallel-flow and counterflow exchangers.
- Shell-and-tube exchangers.
- Plate heat exchangers.
- Plate-fin heat exchangers.
- Compact exchangers.
- Pin-fin and offset-strip-fin exchangers.
- Regenerative heat exchangers.
I. Two-phase flow and boiling
ID	Equation	Description
TP-001	\(x=\frac{m_v}{m_l+m_v}\)	Vapour quality
TP-002	\(\alpha=\frac{A_v}{A_v+A_l}\)	Void fraction
TP-003	\(\rho_m=\alpha\rho_v+(1-\alpha)\rho_l\)	Homogeneous mixture density
TP-004	\(h=h_f+xh_{fg}\)	Saturated mixture enthalpy
TP-005	\(h_{fg}=h_g-h_f\)	Latent heat
TP-006	\(\dot Q=\dot m h_{fg}\)	Latent heat transfer
TP-007	\(q''=h_{tp}(T_w-T_{\rm sat})\)	Boiling heat flux representation
TP-008	\(\dot m_v=\dot Q/h_{fg}\)	Vapour generation rate
Further correlations and models:
- Lockhart–Martinelli parameter.
- Friedel pressure-drop correlation.
- Chisholm parameter.
- Zuber critical heat flux.
- Rohsenow nucleate boiling.
- Chen boiling correlation.
- Shah condensation correlation.
- Drift-flux models.
- Homogeneous equilibrium models.
J. Compressible flow
ID	Equation	Description
CF-001	\(M=V/a\)	Mach number
CF-002	\(a=\sqrt{\gamma RT}\)	Speed of sound, ideal gas
CF-003	\(p/\rho^\gamma=\text{constant}\)	Isentropic relationship
CF-004	\(\frac{T_0}{T}=1+\frac{\gamma-1}{2}M^2\)	Stagnation temperature
CF-005	\(\frac{p_0}{p}=(1+\frac{\gamma-1}{2}M^2)^{\gamma/(\gamma-1)}\)	Stagnation pressure
CF-006	\(\dot m=\rho AV\)	Compressible mass flow
CF-007	\(\dot m/A=p_0\sqrt{\frac{\gamma}{RT_0}}\left(\frac{2}{\gamma+1}\right)^{\frac{\gamma+1}{2(\gamma-1)}}\)	Choked mass flux
K. Porous media and compact surfaces
ID	Equation	Description
PM-001	\(\Delta p/L=\mu V/K\)	Darcy's law
PM-002	\(\Delta p/L=\mu V/K+\rho\beta V^2\)	Darcy–Forchheimer
PM-003	\(K\)	Permeability
PM-004	\(j=StPr^{2/3}\)	Colburn heat transfer factor
PM-005	\(f=2\Delta pD_h/(\rho V^2L)\)	Darcy friction factor
PM-006	\(\eta_f=\tanh(mL_c)/(mL_c)\)	Straight fin efficiency
L. Fluid properties and equations of state
ID	Equation	Description
FP-001	\(p=\rho RT\)	Ideal gas
FP-002	\(Z=pv/(RT)\)	Compressibility factor
FP-003	\(pv=ZRT\)	Real gas relationship
FP-004	\(\nu=\mu/\rho\)	Kinematic viscosity
FP-005	\(Pr=\mu c_p/k\)	Prandtl number
FP-006	\(\beta=-\frac1\rho(\partial\rho/\partial T)_p\)	Volumetric expansion coefficient
FP-007	\(c_p=(\partial h/\partial T)_p\)	Specific heat at constant pressure
FP-008	\(c_v=(\partial u/\partial T)_v\)	Specific heat at constant volume
M. Transient thermal-hydraulics
ID	Equation	Description
TR-001	\(mc_p\frac{dT}{dt}=\dot Q_{\rm in}-\dot Q_{\rm out}\)	Lumped energy balance
TR-002	\(T(t)=T_\infty+(T_0-T_\infty)e^{-t/\tau}\)	First-order thermal response
TR-003	\(\tau=\frac{\rho Vc_p}{hA}\)	Lumped thermal time constant
TR-004	\(Bi=hL_c/k\)	Lumped capacitance validity
TR-005	\(\frac{\partial p}{\partial t}+\rho a^2\nabla\cdot\mathbf u=0\)	Simplified compressible pressure transient
TR-006	\(\Delta p=\rho a\Delta V\)	Joukowsky water-hammer equation
N. Nuclear thermal-hydraulics
This deserves its own substantial collection, particularly for reactor performance analysis.
ID	Equation	Description
NH-001	\(q'=\dot Q/L\)	Linear heat rate
NH-002	\(q''=q'/P_h\)	Surface heat flux
NH-003	\(\Delta T_f=q'R_f'\)	Fuel temperature rise using linear resistance
NH-004	\(\Delta T_c=\dot Q/(\dot m c_p)\)	Coolant temperature rise
NH-005	\(DNBR=CHF/q''_{\rm actual}\)	Departure from nucleate boiling ratio
NH-006	\(P=\int_V q'''dV\)	Total volumetric heat generation
NH-007	\(\dot m=\rho VA\)	Channel mass flow
NH-008	\(q'''=E_f\Sigma_f\phi\)	Fission heating representation
Additional topics:
- Fuel-cladding-coolant thermal resistance.
- Radial and axial power distributions.
- Subchannel mixing and crossflow.
- Spacer grid pressure losses.
- Critical heat flux correlations.
- Flow instability.
- Natural circulation.
- Reactor coolant inventory and energy balance.
O. Dimensional analysis and similarity
ID	Equation	Description
DA-001	\(Re=\rho VL/\mu\)	Reynolds number
DA-002	\(Pr=\nu/\alpha\)	Prandtl number
DA-003	\(Nu=hL/k\)	Nusselt number
DA-004	\(Gr=g\beta\Delta TL^3/\nu^2\)	Grashof number
DA-005	\(Pe=VL/\alpha\)	Peclet number
DA-006	\(We=\rho V^2L/\sigma\)	Weber number
DA-007	\(Eu=\Delta p/(\rho V^2)\)	Euler number
DA-008	\(Fr=V/\sqrt{gL}\)	Froude number
DA-009	\(\Pi_1,\Pi_2,\ldots=\text{dimensionless groups}\)	Buckingham Pi theorem
P. Numerical methods and CFD
This category is somewhat different: it includes the mathematical equations and numerical formulations used to solve the physical equations.
ID	Equation	Description
CFD-001	\(\nabla\cdot\mathbf u=0\)	Incompressible continuity
CFD-002	\(\frac{\partial\mathbf u}{\partial t}+\mathbf u\cdot\nabla\mathbf u=-\frac1\rho\nabla p+\nu\nabla^2\mathbf u\)	Incompressible Navier–Stokes
CFD-003	\(\frac{\partial T}{\partial t}+\mathbf u\cdot\nabla T=\alpha\nabla^2T\)	Advection-diffusion equation
CFD-004	\(CFL=\frac{u\Delta t}{\Delta x}\)	Courant number
CFD-005	\(Pe=\frac{u\Delta x}{\alpha}\)	Cell Peclet number
CFD-006	\(R=\frac{\phi_P-\phi_{P,0}}{\phi_{\rm scale}}\)	Normalised residual representation
CFD-007	\(\frac{Dk}{Dt}=P_k-\epsilon+\text{diffusion}\)	Turbulent kinetic energy equation
CFD-008	\(\mu_t=\rho C_\mu k^2/\epsilon\)	Standard k-epsilon eddy viscosity
We should expand this section into finite volume discretisation, interpolation schemes, pressure-velocity coupling, turbulence closures, wall functions and numerical stability.
3. How I propose we document each equation
The equation inventory is only the index. The real value will come from consistently documenting every equation.

I'd use the following template for every individual equation.
Example equation record
Worked example
FM-008 — Reynolds number
Classification: Fluid mechanics → Dimensionless groups → Internal flow

Equation
\[
Re=\frac{\rho VD}{\mu}
\]
Purpose

Characterises the relative importance of inertial forces and viscous forces in a flowing fluid.

Variables
Symbol	Meaning	SI unit
\(\rho\)	Fluid density	kg/m³
\(V\)	Mean fluid velocity	m/s
\(D\)	Characteristic diameter	m
\(\mu\)	Dynamic viscosity	Pa·s
Assumptions and applicability
- Characteristic length must be appropriate to the geometry.
- Velocity is representative of the flow.
- Fluid properties should be evaluated at an appropriate reference temperature.
- For internal pipe flow, use pipe diameter.
Worked example

Water flows through a 25 mm diameter pipe at 1.5 m/s.

Assume:
\[
\rho=998\;kg/m^3
\]
\[
\mu=1.002\times10^{-3}\;Pa\cdot s
\]
Substituting:
\[
Re=\frac{998(1.5)(0.025)}
{1.002\times10^{-3}}
\]
RESULT
37,300
Reynolds number — turbulent flow regime expected in a conventional pipe.
Engineering interpretation

The Reynolds number indicates that inertial forces dominate viscous forces. For a conventional circular pipe, this is within the turbulent regime.

Related equations
- Darcy–Weisbach equation
- Colebrook–White equation
- Prandtl number
- Nusselt number
- Gnielinski correlation
References

Appropriate textbooks, standards, research papers and correlation-specific validity ranges.
4. Additional classification dimensions
I would not organise the compendium solely by subject. Each equation should also carry searchable metadata.
Classification	Examples
Physics	Conservation, momentum, heat transfer
Application	Pipes, reactors, heat exchangers
Mathematical type	Algebraic, differential, integral
Flow regime	Laminar, turbulent, transitional
Flow phase	Single-phase, two-phase
Time dependence	Steady, transient
Geometry	Planar, cylindrical, spherical, duct
Equation origin	Fundamental law, empirical correlation, approximation
Complexity	Basic, intermediate, advanced
Usage	Design, rating, validation, optimisation
Units	SI, dimensionless, other
An especially important distinction is between:
1. Fundamental equations — conservation laws and governing equations.
2. Derived equations — analytical solutions based on fundamental equations.
3. Constitutive relationships — equations describing material behaviour.
4. Empirical correlations — experimentally derived relationships.
5. Engineering approximations — simplified models used in practical calculations.
These should never be treated as interchangeable. For example, Fourier's law is a constitutive relationship, whereas the heat diffusion equation follows from combining it with energy conservation.
5. Proposed scope and expansion
The initial list is a starting index, not an exhaustive catalogue. There are hundreds of additional useful correlations, geometry-specific equations and specialist models to capture.

I'd suggest building this in layers:
1. Layer 1 — Fundamental equations
   
   Conservation of mass, momentum and energy, thermodynamics, conduction, convection and radiation.
2. Layer 2 — Engineering calculations
   
   Pressure losses, pipe sizing, pumps, heat exchangers, thermal resistance networks and system balances.
3. Layer 3 — Empirical correlations
   
   Friction, heat transfer, boiling, condensation, turbulence and specialised geometries.
4. Layer 4 — Specialist thermal-hydraulics
   
   Nuclear engineering, compressible flow, two-phase flow, porous media and transient analysis.
5. Layer 5 — Numerical and computational methods
   
   CFD, numerical solutions, discretisation, convergence and coupled multiphysics.
6. Layer 6 — Worked engineering problems
   
   Integrated calculations combining multiple equations to solve realistic engineering problems.
6. A few things I'd add to make this genuinely useful
Three features would make this much more than a reference book:
- Equation dependencies: show which equations feed into other equations. For example, Reynolds number → friction factor → pressure drop → pump power.
- Validity ranges: document the Reynolds number, Prandtl number, geometry and other limitations of empirical correlations.
- Computational implementation: eventually include Python implementations, unit handling, input validation and test cases for every equation.
For example, we could build a complete worked design problem involving a water cooling loop, calculate its pressure losses, select a pump, size a heat exchanger and evaluate the thermal performance.
7. One important decision before we expand
There are two possible directions for the overall compendium:
What should the scope be?
Comprehensive thermal-hydraulics

Everything from fundamental fluid mechanics and heat transfer through nuclear thermal-hydraulics, turbomachinery, two-phase flow and CFD.
Nuclear thermal-hydraulics focused

Prioritise reactor performance, coolant systems, heat exchangers, fuel rods, boiling, pressure losses and transient behaviour.
Thermal engineering focused

Prioritise heat exchangers, thermal management, cooling systems, electronics cooling, batteries and industrial thermal systems.
How should we ultimately maintain it?
Technical reference compendium

A structured reference with equation records, derivations, assumptions and worked examples.
Structured equation database

An extensible dataset with unique IDs, categories, metadata, relationships and computational implementations.
Both

A structured database as the source of truth, with a polished technical reference generated from it.
Set direction
My recommendation is the comprehensive scope and both output formats. That gives us a lasting engineering resource rather than a collection of disconnected formulas.
For the thermal-hydraulics equation compendium, use scope: comprehensive. Preferred output: both. Let's develop the complete master equation catalogue systematically.
Excellent. We'll treat this as a long-term engineering reference project, with two interconnected deliverables:
1. The Thermal-Hydraulics Equation Database: the structured source of truth, with unique equation IDs, classifications, metadata, dependencies, validity ranges and computational implementations.
2. The Thermal-Hydraulics Engineering Compendium: a readable technical reference generated from the database, containing explanations, derivations, assumptions, worked examples and engineering applications.
We'll use a comprehensive scope, covering classical thermal-fluid sciences through advanced industrial, nuclear and computational thermal-hydraulics.
Thermal-Hydraulics Engineering Equation Compendium
Project established
Master catalogue v0.1
1. Master taxonomy
I propose expanding the initial 16 categories into 24 primary engineering disciplines. This gives us a more useful classification and avoids hiding specialist subjects inside overly broad categories.
ID	Discipline	Principal subjects
FM	Fluid mechanics	Conservation, momentum, flow kinematics
TH	Thermodynamics	Energy, entropy, thermodynamic cycles
FP	Fluid properties	Equations of state, transport properties
HC	Heat conduction	Steady and transient conduction
CV	Convection	Forced and natural convection
RD	Thermal radiation	Surface exchange, participating media
IF	Internal flow	Pipe and duct flow
EX	External flow	Boundary layers, bluff bodies
HL	Hydraulic networks	Pipe networks, flow distribution
PU	Pumps and turbomachinery	Pumps, fans, compressors
HX	Heat exchangers	Rating, sizing, optimisation
FN	Extended surfaces	Fins, pin fins, compact surfaces
TP	Two-phase flow	Boiling, condensation, flow regimes
CF	Compressible flow	Gas dynamics, choking, shocks
PM	Porous media	Packed beds, porous structures
MC	Multicomponent flow	Mixtures, species transport
TR	Transient systems	Thermal and hydraulic transients
NC	Natural circulation	Buoyancy-driven flow
NH	Nuclear thermal-hydraulics	Fuel, coolant channels, reactor systems
CH	Combustion and reacting flows	Combustion, chemical heat release
MA	Mass transfer	Diffusion, convection, evaporation
DA	Dimensional analysis	Similarity and dimensionless groups
NM	Numerical methods	Numerical solution techniques
CFD	Computational fluid dynamics	Governing equations, turbulence, multiphysics
This will be our permanent top-level classification.
2. Database architecture
Every equation will have a unique identifier and a consistent data structure.

For example:
Equation record: FM-008
Reynolds number
Fundamental dimensionless relationship
\[
Re=\frac{\rho VD}{\mu}
\]
Database field	Value
ID	FM-008
Discipline	Fluid mechanics
Subdiscipline	Dimensional analysis
Equation type	Algebraic
Physical principle	Inertial / viscous force ratio
Application	Internal and external flows
Dimensions	Dimensionless
Dependencies	Density, velocity, length, viscosity
Computational function	reynolds_number()
Validation	Dimensional consistency
Documentation	Derivation, assumptions, examples
The full database will additionally capture:
- Equation variants and alternative formulations.
- Variable definitions and SI units.
- Dimensional consistency.
- Boundary and initial conditions where applicable.
- Assumptions and simplifications.
- Validity ranges and limitations.
- Experimental sources and references.
- Related equations and dependency relationships.
- Python implementation and automated test cases.
One important distinction: an equation and a correlation will be separate records. For example, the Reynolds number is a dimensionless definition; the Gnielinski correlation is an empirical heat-transfer relationship that uses it.
3. Master catalogue — Volume I: Governing physics
We should start with the equations from which most other thermal-hydraulic relationships are derived.

These are the foundations of the entire discipline.
3.1 Fluid mechanics — FM
Priority 1 — Fundamental
A. Fluid kinematics
ID	Equation	Description
FM-001	\(\mathbf V=d\mathbf r/dt\)	Fluid particle velocity
FM-002	\(\mathbf a=D\mathbf V/Dt\)	Material acceleration
FM-003	\(\frac D{Dt}=\frac{\partial}{\partial t}+\mathbf V\cdot\nabla\)	Material derivative
FM-004	\(\boldsymbol\omega=\nabla\times\mathbf V\)	Vorticity
FM-005	\(\boldsymbol\Omega=\boldsymbol\omega/2\)	Local angular velocity
FM-006	\(\theta=\nabla\cdot\mathbf V\)	Volumetric strain rate
FM-007	\(\dot\gamma\)	Shear strain rate
FM-008	\(\mathbf V=\nabla\phi\)	Irrotational potential flow
FM-009	\(\nabla^2\phi=0\)	Laplace equation for incompressible potential flow
B. Conservation of mass
ID	Equation	Description
FM-010	\(\dot m=\rho AV\)	Mass flow rate
FM-011	\(\dot V=AV\)	Volumetric flow rate
FM-012	\(\rho A V=\text{constant}\)	Steady one-dimensional continuity
FM-013	\(\frac{\partial\rho}{\partial t}+\nabla\cdot(\rho\mathbf V)=0\)	Differential continuity
FM-014	\(\frac{d}{dt}\int_{CV}\rho\,dV+\oint_{CS}\rho\mathbf V\cdot\mathbf n\,dA=0\)	Integral continuity
FM-015	\(\nabla\cdot\mathbf V=0\)	Incompressible continuity
FM-016	\(\rho_1A_1V_1=\rho_2A_2V_2\)	One-dimensional mass balance
C. Conservation of momentum
ID	Equation	Description
FM-017	\(\sum\mathbf F=m\mathbf a\)	Newton's second law
FM-018	\(\sum\mathbf F=\frac{d}{dt}\int_{CV}\rho\mathbf V\,dV+\oint_{CS}\rho\mathbf V(\mathbf V\cdot\mathbf n)dA\)	Integral momentum
FM-019	\(\rho\frac{D\mathbf V}{Dt}=\nabla\cdot\boldsymbol\sigma+\rho\mathbf g\)	General momentum equation
FM-020	\(\boldsymbol\sigma=-p\mathbf I+\boldsymbol\tau\)	Stress decomposition
FM-021	\(\rho\frac{D\mathbf V}{Dt}=-\nabla p+\nabla\cdot\boldsymbol\tau+\rho\mathbf g\)	Momentum equation using pressure and viscous stress
FM-022	\(\rho\frac{D\mathbf V}{Dt}=-\nabla p+\mu\nabla^2\mathbf V+\rho\mathbf g\)	Incompressible constant-viscosity Navier–Stokes
D. Energy and Bernoulli relationships
ID	Equation	Description
FM-023	\(p+\frac12\rho V^2+\rho gz=C\)	Bernoulli equation
FM-024	\(\frac p{\rho g}+\frac{V^2}{2g}+z=H\)	Bernoulli head form
FM-025	\(q_{\rm dyn}=\frac12\rho V^2\)	Dynamic pressure
FM-026	\(p_0=p+\frac12\rho V^2\)	Incompressible stagnation pressure
FM-027	\(C_p=\frac{p-p_\infty}{\frac12\rho V_\infty^2}\)	Pressure coefficient
FM-028	\(H_{\rm total}=H_{\rm static}+H_{\rm velocity}+H_{\rm pressure}\)	Total hydraulic head
E. Constitutive relationships
ID	Equation	Description
FM-029	\(\tau=\mu\frac{du}{dy}\)	Newton's law of viscosity
FM-030	\(\nu=\mu/\rho\)	Kinematic viscosity
FM-031	\(\boldsymbol\tau=2\mu\mathbf D+\lambda(\nabla\cdot\mathbf V)\mathbf I\)	Newtonian fluid stress model
FM-032	\(\mathbf D=\frac12[\nabla\mathbf V+(\nabla\mathbf V)^T]\)	Rate-of-deformation tensor
FM-033	\(\tau=K\dot\gamma^n\)	Power-law non-Newtonian fluid
FM-034	\(\tau=\tau_y+\mu_p\dot\gamma\)	Bingham plastic model
This section will also include the cylindrical and spherical forms of the governing equations, which are particularly important for pipe flow, fuel rods and heat exchangers.
3.2 Thermodynamics — TH
A. First law and energy balances
ID	Equation	Description
TH-001	\(\Delta E=Q-W\)	Closed-system first law
TH-002	\(E=U+KE+PE\)	Total system energy
TH-003	\(KE=mV^2/2\)	Kinetic energy
TH-004	\(PE=mgz\)	Potential energy
TH-005	\(\dot Q-\dot W=\frac{dE_{CV}}{dt}+\sum\dot m e_{\rm out}-\sum\dot m e_{\rm in}\)	Control-volume energy balance
TH-006	\(h=u+pv\)	Specific enthalpy
TH-007	\(\Delta h=c_p\Delta T\)	Ideal-gas enthalpy change
TH-008	\(\Delta u=c_v\Delta T\)	Ideal-gas internal energy change
B. Entropy and second law
ID	Equation	Description
TH-009	\(ds=\delta q_{\rm rev}/T\)	Entropy definition
TH-010	\(dS\geq\delta Q/T\)	Clausius inequality
TH-011	\(\Delta S_{\rm universe}\geq0\)	Second law
TH-012	\(\dot S_{\rm gen}\geq0\)	Entropy generation
TH-013	\(\oint\delta Q/T\leq0\)	Clausius inequality
TH-014	\(s_2-s_1=c_p\ln(T_2/T_1)-R\ln(p_2/p_1)\)	Ideal-gas entropy change
C. Thermodynamic performance
ID	Equation	Description
TH-015	\(\eta_{th}=W_{\rm net}/Q_{\rm in}\)	Thermal efficiency
TH-016	\(\eta_C=1-T_L/T_H\)	Carnot efficiency
TH-017	\(COP_R=Q_L/W_{\rm in}\)	Refrigerator COP
TH-018	\(COP_{HP}=Q_H/W_{\rm in}\)	Heat pump COP
TH-019	\(COP_{HP}=COP_R+1\)	Heat pump/refrigerator relationship
TH-020	\(W_{\rm net}=Q_{\rm in}-Q_{\rm out}\)	Heat engine work
Further subdivisions will include Rankine, Brayton, refrigeration, heat pump, regenerative and combined cycles.
3.3 Fluid properties — FP
ID	Equation	Description
FP-001	\(p=\rho RT\)	Ideal gas equation
FP-002	\(pv=ZRT\)	Real gas equation
FP-003	\(Z=pv/(RT)\)	Compressibility factor
FP-004	\(\rho=m/V\)	Density
FP-005	\(v=1/\rho\)	Specific volume
FP-006	\(\nu=\mu/\rho\)	Kinematic viscosity
FP-007	\(Pr=\mu c_p/k\)	Prandtl number
FP-008	\(\alpha=k/(\rho c_p)\)	Thermal diffusivity
FP-009	\(\beta=-\frac1\rho(\partial\rho/\partial T)_p\)	Thermal expansion coefficient
FP-010	\(\kappa_T=-\frac1v(\partial v/\partial p)_T\)	Isothermal compressibility
FP-011	\(c_p=(\partial h/\partial T)_p\)	Specific heat at constant pressure
FP-012	\(c_v=(\partial u/\partial T)_v\)	Specific heat at constant volume
FP-013	\(a=\sqrt{(\partial p/\partial\rho)_s}\)	Speed of sound
FP-014	\(h=u+pv\)	Enthalpy identity
We will eventually catalogue specific property models: Peng–Robinson, Soave–Redlich–Kwong, van der Waals, IAPWS formulations and transport-property models.
4. Equation family expansion roadmap
The remaining disciplines will be expanded in the following order.
Volume	Discipline	Priority
II	Heat conduction	Very high
III	Forced convection	Very high
IV	Natural convection	High
V	Thermal radiation	High
VI	Internal and external flows	Very high
VII	Pressure losses and hydraulic networks	Very high
VIII	Pumps and turbomachinery	High
IX	Heat exchanger theory	Very high
X	Fins and compact heat exchangers	Very high
XI	Compressible flow	High
XII	Two-phase flow	Very high
XIII	Boiling and condensation	Very high
XIV	Porous media	High
XV	Mass transfer and mixtures	High
XVI	Transient thermal-hydraulics	Very high
XVII	Natural circulation	High
XVIII	Nuclear thermal-hydraulics	Very high
XIX	Combustion and reacting flows	Medium
XX	Dimensional analysis and similarity	Very high
XXI	Numerical methods	Very high
XXII	CFD and turbulence modelling	Very high
XXIII	System modelling and coupled physics	High
XXIV	Optimisation, uncertainty and experimental validation	High
These priorities are intended to guide the order of development, not indicate the relative importance of the disciplines.
5. Quality control rules
I want to establish some rules now, before the catalogue becomes large.

Rule 1 — No orphan equations. Every equation must belong to a category and subcategory.

Rule 2 — Dimensional consistency. Every dimensional equation must have its units checked.

Rule 3 — Distinguish exact from empirical. We must identify whether a relationship is fundamental, derived, constitutive or empirical.

Rule 4 — Document validity ranges. Empirical correlations must include their applicable geometry, flow regime and dimensionless parameter ranges.

Rule 5 — Multiple formulations. Where an equation has different forms, document the variants rather than silently treating them as equivalent.

Rule 6 — Worked examples. Every major equation should have at least one numerical example, with intermediate calculations and engineering interpretation.

Rule 7 — Computational verification. Equations should eventually have Python implementations and unit tests, using SI units and explicit property handling.
6. Progress tracker
We can use this as our master checklist as the catalogue develops.
Catalogue development
0/33
Governing physics
[ ] Fluid kinematics
[ ] Mass conservation
[ ] Momentum conservation
[ ] Energy conservation
[ ] Constitutive relationships
[ ] Thermodynamics
[ ] Fluid properties
Heat transfer
[ ] Conduction
[ ] Transient conduction
[ ] Forced convection
[ ] Natural convection
[ ] Radiation
[ ] Extended surfaces
Hydraulics
[ ] Internal flow
[ ] External flow
[ ] Pressure losses
[ ] Pipe networks
[ ] Pumps and fans
Advanced thermal-hydraulics
[ ] Heat exchangers
[ ] Compressible flow
[ ] Two-phase flow
[ ] Boiling and condensation
[ ] Porous media
[ ] Mass transfer
[ ] Transient systems
[ ] Natural circulation
[ ] Nuclear thermal-hydraulics
Computational engineering
[ ] Dimensional analysis
[ ] Numerical methods
[ ] CFD
[ ] Turbulence modelling
[ ] Coupled multiphysics
[ ] Optimisation and uncertainty
Reset progress checklist
This tracks development status rather than implying that an entire discipline is complete when its heading is checked.
7. Next step: Volume II — Heat conduction
I recommend proceeding directly into heat conduction and making that our first fully developed discipline.

It has a particularly useful progression:
1. Fourier's law in Cartesian, cylindrical and spherical coordinates.
2. General heat diffusion equation.
3. One-dimensional steady-state solutions.
4. Composite walls and thermal resistance networks.
5. Contact resistance and interface conductance.
6. Critical radius of insulation.
7. Internal heat generation.
8. Extended surfaces and fin efficiency.
9. Transient conduction and lumped capacitance.
10. Analytical solutions using separation of variables.
11. Heisler charts and transient solutions.
12. Semi-infinite solid solutions.
13. Numerical conduction methods.
For each, we'll capture the governing equation, derivation, assumptions, boundary conditions, units, validity, worked example and computational implementation.

The guiding principle: we aren't just collecting equations. We're building a connected mathematical reference that explains how thermal-hydraulic engineering works, from first principles through to practical engineering design.


