# -*- coding: utf-8 -*-
"""Create stub topics for newly added engineering domains (idempotent)."""
from __future__ import annotations

from pathlib import Path

import yaml

from codex_knowledge import CONTENT

# (id, title, domain, blurb, tags, methodologies, requires, sources)
STUBS: list[dict] = [
    # Civil
    {
        "id": "civil-engineering-overview",
        "title": "Civil engineering overview",
        "domain": "Civil",
        "blurb": "Map of structural, geotech, water, and transportation tracks.",
        "tags": ["civil", "overview"],
        "methodologies": ["structural-mechanics", "systems-engineering"],
        "requires": ["si-units", "algebra-essentials"],
        "sources": [
            {"title": "Wikipedia — Civil engineering", "url": "https://en.wikipedia.org/wiki/Civil_engineering", "note": "Survey"},
            {"title": "ASCE — About civil engineering", "url": "https://www.asce.org/about-civil-engineering", "note": "Society overview"},
        ],
    },
    {
        "id": "statics-structures",
        "title": "Statics for structures",
        "domain": "Civil",
        "blurb": "Equilibrium of forces and moments on beams, trusses, and frames.",
        "tags": ["statics", "structures"],
        "methodologies": ["structural-mechanics", "conservation-laws"],
        "requires": ["algebra-essentials", "trigonometry", "civil-engineering-overview"],
        "sources": [
            {"title": "LibreTexts — Statics", "url": "https://eng.libretexts.org/", "note": "Search Engineering Statics"},
            {"title": "Wikipedia — Statics", "url": "https://en.wikipedia.org/wiki/Statics", "note": "Survey"},
        ],
    },
    {
        "id": "strength-of-materials",
        "title": "Strength of materials",
        "domain": "Civil",
        "blurb": "Stress, strain, axial/bending/torsion, and simple failure criteria.",
        "tags": ["mechanics", "stress"],
        "methodologies": ["structural-mechanics", "constitutive-relations"],
        "requires": ["statics-structures", "derivatives"],
        "sources": [
            {"title": "Wikipedia — Strength of materials", "url": "https://en.wikipedia.org/wiki/Strength_of_materials", "note": "Survey"},
            {"title": "MIT OCW — Mechanics & materials", "url": "https://ocw.mit.edu/search/?q=strength+of+materials", "note": "Course materials"},
        ],
    },
    {
        "id": "open-channel-flow",
        "title": "Open-channel flow intro",
        "domain": "Civil",
        "blurb": "Uniform flow, Froude number, and Manning/Chezy resistance ideas.",
        "tags": ["hydraulics", "water"],
        "methodologies": ["transport-phenomena", "dimensional-analysis"],
        "requires": ["bernoulli", "reynolds-number", "civil-engineering-overview"],
        "sources": [
            {"title": "Wikipedia — Open-channel flow", "url": "https://en.wikipedia.org/wiki/Open-channel_flow", "note": "Survey"},
            {"title": "USGS — Surface-water methods", "url": "https://www.usgs.gov/mission-areas/water-resources", "note": "Agency hub"},
        ],
    },
    # Controls
    {
        "id": "control-systems-overview",
        "title": "Control systems overview",
        "domain": "Controls",
        "blurb": "Feedback loops, plant models, and performance specs.",
        "tags": ["controls", "overview"],
        "methodologies": ["feedback-control", "lumped-dynamics"],
        "requires": ["ordinary-differential-equations", "complex-numbers"],
        "sources": [
            {"title": "Wikipedia — Control theory", "url": "https://en.wikipedia.org/wiki/Control_theory", "note": "Survey"},
            {"title": "MIT OCW — Feedback control systems", "url": "https://ocw.mit.edu/search/?q=feedback+control", "note": "Course materials"},
        ],
    },
    {
        "id": "transfer-functions",
        "title": "Transfer functions",
        "domain": "Controls",
        "blurb": "Laplace-domain plant models and block-diagram algebra.",
        "tags": ["laplace", "controls"],
        "methodologies": ["feedback-control", "lumped-dynamics"],
        "requires": ["control-systems-overview", "ordinary-differential-equations"],
        "sources": [
            {"title": "Wikipedia — Transfer function", "url": "https://en.wikipedia.org/wiki/Transfer_function", "note": "Survey"},
            {"title": "LibreTexts — Laplace methods", "url": "https://math.libretexts.org/", "note": "Search Laplace transform"},
        ],
    },
    {
        "id": "pid-control",
        "title": "PID control",
        "domain": "Controls",
        "blurb": "Proportional–integral–derivative loops, tuning intuition, and limits.",
        "tags": ["pid", "feedback"],
        "methodologies": ["feedback-control"],
        "requires": ["transfer-functions"],
        "sources": [
            {"title": "Wikipedia — PID controller", "url": "https://en.wikipedia.org/wiki/PID_controller", "note": "Survey"},
            {"title": "NIST — Control systems resources", "url": "https://www.nist.gov/", "note": "Search industrial control"},
        ],
    },
    {
        "id": "stability-margins",
        "title": "Stability and margins",
        "domain": "Controls",
        "blurb": "BIBO stability intuition, gain/phase margins, and Nyquist ideas.",
        "tags": ["stability", "frequency-domain"],
        "methodologies": ["feedback-control", "linear-algebra-methods"],
        "requires": ["transfer-functions", "complex-numbers"],
        "sources": [
            {"title": "Wikipedia — Gain margin", "url": "https://en.wikipedia.org/wiki/Gain_margin", "note": "Survey"},
            {"title": "Wikipedia — Nyquist stability criterion", "url": "https://en.wikipedia.org/wiki/Nyquist_stability_criterion", "note": "Criterion"},
        ],
    },
    # Mechatronics
    {
        "id": "mechatronics-overview",
        "title": "Mechatronics overview",
        "domain": "Mechatronics",
        "blurb": "Integrating mechanics, electronics, control, and embedded software.",
        "tags": ["mechatronics", "overview"],
        "methodologies": ["feedback-control", "circuit-analysis", "systems-engineering"],
        "requires": ["ohms-law", "control-systems-overview"],
        "sources": [
            {"title": "Wikipedia — Mechatronics", "url": "https://en.wikipedia.org/wiki/Mechatronics", "note": "Survey"},
            {"title": "IEEE — Mechatronics society", "url": "https://www.ieee.org/", "note": "Search mechatronics"},
        ],
    },
    {
        "id": "sensors-actuators",
        "title": "Sensors and actuators",
        "domain": "Mechatronics",
        "blurb": "Transduction, signal conditioning, motors, and valves as plant inputs.",
        "tags": ["sensors", "actuators"],
        "methodologies": ["constitutive-relations", "circuit-analysis"],
        "requires": ["mechatronics-overview", "charge-current-voltage"],
        "sources": [
            {"title": "Wikipedia — Sensor", "url": "https://en.wikipedia.org/wiki/Sensor", "note": "Survey"},
            {"title": "Wikipedia — Actuator", "url": "https://en.wikipedia.org/wiki/Actuator", "note": "Survey"},
        ],
    },
    {
        "id": "embedded-control-loops",
        "title": "Embedded control loops",
        "domain": "Mechatronics",
        "blurb": "Sampled-data loops, timing, and microcontroller implementation issues.",
        "tags": ["embedded", "digital-control"],
        "methodologies": ["feedback-control", "computational-workflow"],
        "requires": ["pid-control", "sensors-actuators", "python-basics"],
        "sources": [
            {"title": "Wikipedia — Embedded system", "url": "https://en.wikipedia.org/wiki/Embedded_system", "note": "Survey"},
            {"title": "Wikipedia — Sampled-data system", "url": "https://en.wikipedia.org/wiki/Sampled-data_system", "note": "Discrete-time intro"},
        ],
    },
    # Robotics
    {
        "id": "robotics-overview",
        "title": "Robotics overview",
        "domain": "Robotics",
        "blurb": "Manipulators and mobile robots — sense, plan, act.",
        "tags": ["robotics", "overview"],
        "methodologies": ["feedback-control", "linear-algebra-methods"],
        "requires": ["linear-algebra", "control-systems-overview"],
        "sources": [
            {"title": "Wikipedia — Robotics", "url": "https://en.wikipedia.org/wiki/Robotics", "note": "Survey"},
            {"title": "MIT OCW — Underactuated robotics", "url": "https://ocw.mit.edu/search/?q=robotics", "note": "Course materials"},
        ],
    },
    {
        "id": "robot-kinematics",
        "title": "Robot kinematics",
        "domain": "Robotics",
        "blurb": "Forward/inverse kinematics and homogeneous transforms.",
        "tags": ["kinematics", "transforms"],
        "methodologies": ["linear-algebra-methods"],
        "requires": ["robotics-overview", "linear-algebra", "trigonometry"],
        "sources": [
            {"title": "Wikipedia — Robot kinematics", "url": "https://en.wikipedia.org/wiki/Robot_kinematics", "note": "Survey"},
            {"title": "Wikipedia — Denavit–Hartenberg parameters", "url": "https://en.wikipedia.org/wiki/Denavit%E2%80%93Hartenberg_parameters", "note": "DH convention"},
        ],
    },
    {
        "id": "robot-dynamics",
        "title": "Robot dynamics",
        "domain": "Robotics",
        "blurb": "Lagrangian/Newton–Euler models for manipulators.",
        "tags": ["dynamics"],
        "methodologies": ["lumped-dynamics", "conservation-laws"],
        "requires": ["robot-kinematics", "ordinary-differential-equations"],
        "sources": [
            {"title": "Wikipedia — Robot dynamics", "url": "https://en.wikipedia.org/wiki/Robotics#Dynamics", "note": "Section hub"},
            {"title": "Wikipedia — Lagrangian mechanics", "url": "https://en.wikipedia.org/wiki/Lagrangian_mechanics", "note": "Method"},
        ],
    },
    {
        "id": "motion-planning-intro",
        "title": "Motion planning intro",
        "domain": "Robotics",
        "blurb": "Configuration space, collision checking, and sampling-based planners.",
        "tags": ["planning", "cspace"],
        "methodologies": ["optimization-simulation", "computational-workflow"],
        "requires": ["robot-kinematics", "python-basics"],
        "sources": [
            {"title": "Wikipedia — Motion planning", "url": "https://en.wikipedia.org/wiki/Motion_planning", "note": "Survey"},
            {"title": "Wikipedia — Configuration space", "url": "https://en.wikipedia.org/wiki/Configuration_space_(robotics)", "note": "C-space"},
        ],
    },
    # Environmental
    {
        "id": "environmental-engineering-overview",
        "title": "Environmental engineering overview",
        "domain": "Environmental",
        "blurb": "Water, air, waste, and remediation as engineered systems.",
        "tags": ["environmental", "overview"],
        "methodologies": ["transport-phenomena", "conservation-laws"],
        "requires": ["mass-balances", "si-units"],
        "sources": [
            {"title": "Wikipedia — Environmental engineering", "url": "https://en.wikipedia.org/wiki/Environmental_engineering", "note": "Survey"},
            {"title": "US EPA — Learn the issues", "url": "https://www.epa.gov/", "note": "Agency hub"},
        ],
    },
    {
        "id": "water-treatment-intro",
        "title": "Water treatment intro",
        "domain": "Environmental",
        "blurb": "Unit processes for drinking water and wastewater at a conceptual level.",
        "tags": ["water", "treatment"],
        "methodologies": ["transport-phenomena", "conservation-laws"],
        "requires": ["environmental-engineering-overview", "mass-balances"],
        "sources": [
            {"title": "Wikipedia — Water treatment", "url": "https://en.wikipedia.org/wiki/Water_treatment", "note": "Survey"},
            {"title": "US EPA — Drinking water", "url": "https://www.epa.gov/ground-water-and-drinking-water", "note": "Agency"},
        ],
    },
    {
        "id": "air-dispersion-intro",
        "title": "Air dispersion intro",
        "domain": "Environmental",
        "blurb": "Emission, advection–diffusion, and simple Gaussian plume ideas.",
        "tags": ["air", "dispersion"],
        "methodologies": ["transport-phenomena", "continuum-fields"],
        "requires": ["environmental-engineering-overview", "fick-diffusion"],
        "sources": [
            {"title": "Wikipedia — Atmospheric dispersion modeling", "url": "https://en.wikipedia.org/wiki/Atmospheric_dispersion_modeling", "note": "Survey"},
            {"title": "US EPA — Air quality models", "url": "https://www.epa.gov/scram", "note": "SCRAM"},
        ],
    },
    # Energy
    {
        "id": "energy-systems-overview",
        "title": "Energy systems overview",
        "domain": "Energy",
        "blurb": "Conversion, grids, storage, and end-use efficiency as one system.",
        "tags": ["energy", "overview"],
        "methodologies": ["thermodynamic-cycles", "systems-engineering"],
        "requires": ["first-law-thermo", "electrical-power"],
        "sources": [
            {"title": "Wikipedia — Energy engineering", "url": "https://en.wikipedia.org/wiki/Energy_engineering", "note": "Survey"},
            {"title": "IEA — Topics", "url": "https://www.iea.org/topics", "note": "Agency topics"},
        ],
    },
    {
        "id": "power-grid-basics",
        "title": "Power grid basics",
        "domain": "Energy",
        "blurb": "Generation, transmission, distribution, and frequency/voltage control ideas.",
        "tags": ["grid", "power"],
        "methodologies": ["circuit-analysis", "systems-engineering"],
        "requires": ["energy-systems-overview", "ac-phasors"],
        "sources": [
            {"title": "Wikipedia — Electric power transmission", "url": "https://en.wikipedia.org/wiki/Electric_power_transmission", "note": "Survey"},
            {"title": "EIA — Electricity explained", "url": "https://www.eia.gov/energyexplained/electricity/", "note": "Agency explainer"},
        ],
    },
    {
        "id": "renewables-storage-intro",
        "title": "Renewables and storage intro",
        "domain": "Energy",
        "blurb": "Variable generation, capacity factors, and battery/storage roles.",
        "tags": ["renewables", "storage"],
        "methodologies": ["thermodynamic-cycles", "property-models"],
        "requires": ["energy-systems-overview", "first-law-thermo"],
        "sources": [
            {"title": "Wikipedia — Renewable energy", "url": "https://en.wikipedia.org/wiki/Renewable_energy", "note": "Survey"},
            {"title": "NREL — Energy basics", "url": "https://www.nrel.gov/", "note": "Lab hub"},
        ],
    },
    # Safety
    {
        "id": "engineering-safety-overview",
        "title": "Engineering safety overview",
        "domain": "Safety",
        "blurb": "Hazards, barriers, ALARP/ residual risk, and safety culture basics.",
        "tags": ["safety", "overview"],
        "methodologies": ["risk-safety", "systems-engineering"],
        "requires": ["si-units", "probability-statistics"],
        "sources": [
            {"title": "Wikipedia — Safety engineering", "url": "https://en.wikipedia.org/wiki/Safety_engineering", "note": "Survey"},
            {"title": "OSHA — Safety management", "url": "https://www.osha.gov/safety-management", "note": "Agency"},
        ],
    },
    {
        "id": "hazard-analysis-intro",
        "title": "Hazard analysis intro",
        "domain": "Safety",
        "blurb": "HAZOP/What-If/FMEA as structured hazard identification methods.",
        "tags": ["hazop", "fmea"],
        "methodologies": ["risk-safety"],
        "requires": ["engineering-safety-overview"],
        "sources": [
            {"title": "Wikipedia — Hazard and operability study", "url": "https://en.wikipedia.org/wiki/Hazard_and_operability_study", "note": "HAZOP"},
            {"title": "Wikipedia — Failure mode and effects analysis", "url": "https://en.wikipedia.org/wiki/Failure_mode_and_effects_analysis", "note": "FMEA"},
        ],
    },
    {
        "id": "functional-safety-intro",
        "title": "Functional safety intro",
        "domain": "Safety",
        "blurb": "SIS/SIL concepts and layers of protection at a conceptual level.",
        "tags": ["sil", "sis"],
        "methodologies": ["risk-safety", "feedback-control"],
        "requires": ["hazard-analysis-intro", "control-systems-overview"],
        "sources": [
            {"title": "Wikipedia — Functional safety", "url": "https://en.wikipedia.org/wiki/Functional_safety", "note": "Survey"},
            {"title": "Wikipedia — Safety integrity level", "url": "https://en.wikipedia.org/wiki/Safety_integrity_level", "note": "SIL"},
        ],
    },
    # Manufacturing
    {
        "id": "manufacturing-overview",
        "title": "Manufacturing overview",
        "domain": "Manufacturing",
        "blurb": "Process families, tolerance stacks, and production system views.",
        "tags": ["manufacturing", "overview"],
        "methodologies": ["manufacturing-process", "systems-engineering"],
        "requires": ["si-units", "algebra-essentials"],
        "sources": [
            {"title": "Wikipedia — Manufacturing engineering", "url": "https://en.wikipedia.org/wiki/Manufacturing_engineering", "note": "Survey"},
            {"title": "NIST — Manufacturing", "url": "https://www.nist.gov/manufacturing", "note": "Agency hub"},
        ],
    },
    {
        "id": "process-capability",
        "title": "Process capability",
        "domain": "Manufacturing",
        "blurb": "Variation, Cp/Cpk intuition, and linking specs to process data.",
        "tags": ["quality", "spc"],
        "methodologies": ["manufacturing-process", "reliability-methods"],
        "requires": ["manufacturing-overview", "probability-statistics"],
        "sources": [
            {"title": "Wikipedia — Process capability", "url": "https://en.wikipedia.org/wiki/Process_capability", "note": "Survey"},
            {"title": "NIST/SEMATECH e-Handbook — Process capability", "url": "https://www.itl.nist.gov/div898/handbook/", "note": "Handbook"},
        ],
    },
    {
        "id": "additive-manufacturing-intro",
        "title": "Additive manufacturing intro",
        "domain": "Manufacturing",
        "blurb": "Layered processes, design constraints, and common failure modes.",
        "tags": ["additive", "3d-printing"],
        "methodologies": ["manufacturing-process", "constitutive-relations"],
        "requires": ["manufacturing-overview"],
        "sources": [
            {"title": "Wikipedia — Additive manufacturing", "url": "https://en.wikipedia.org/wiki/3D_printing", "note": "Survey"},
            {"title": "NIST — Additive manufacturing", "url": "https://www.nist.gov/additive-manufacturing", "note": "Agency"},
        ],
    },
    # Reliability
    {
        "id": "reliability-overview",
        "title": "Reliability engineering overview",
        "domain": "Reliability",
        "blurb": "RAM concepts — reliability, availability, maintainability.",
        "tags": ["reliability", "overview"],
        "methodologies": ["reliability-methods", "risk-safety"],
        "requires": ["probability-statistics"],
        "sources": [
            {"title": "Wikipedia — Reliability engineering", "url": "https://en.wikipedia.org/wiki/Reliability_engineering", "note": "Survey"},
            {"title": "NIST — Reliability", "url": "https://www.nist.gov/", "note": "Search reliability"},
        ],
    },
    {
        "id": "failure-distributions",
        "title": "Failure distributions",
        "domain": "Reliability",
        "blurb": "Exponential/Weibull life models and hazard-rate intuition.",
        "tags": ["weibull", "life-data"],
        "methodologies": ["reliability-methods"],
        "requires": ["reliability-overview", "probability-statistics"],
        "sources": [
            {"title": "Wikipedia — Weibull distribution", "url": "https://en.wikipedia.org/wiki/Weibull_distribution", "note": "Distribution"},
            {"title": "Wikipedia — Failure rate", "url": "https://en.wikipedia.org/wiki/Failure_rate", "note": "Hazard rate"},
        ],
    },
    {
        "id": "fault-tree-intro",
        "title": "Fault tree intro",
        "domain": "Reliability",
        "blurb": "AND/OR logic for top events and cut-set thinking.",
        "tags": ["fta", "logic"],
        "methodologies": ["reliability-methods", "risk-safety"],
        "requires": ["reliability-overview", "hazard-analysis-intro"],
        "sources": [
            {"title": "Wikipedia — Fault tree analysis", "url": "https://en.wikipedia.org/wiki/Fault_tree_analysis", "note": "Survey"},
            {"title": "NASA — Fault tree handbook", "url": "https://ntrs.nasa.gov/", "note": "Search fault tree handbook"},
        ],
    },
    # Petrochemical
    {
        "id": "petrochemical-overview",
        "title": "Petrochemical / refining overview",
        "domain": "Petrochemical",
        "blurb": "Upstream–midstream–downstream map and continuous plant thinking.",
        "tags": ["petrochemical", "overview"],
        "methodologies": ["transport-phenomena", "thermodynamic-cycles"],
        "requires": ["mass-balances", "energy-balances-process"],
        "sources": [
            {"title": "Wikipedia — Petroleum refining", "url": "https://en.wikipedia.org/wiki/Oil_refinery", "note": "Survey"},
            {"title": "EIA — Petroleum & other liquids", "url": "https://www.eia.gov/petroleum/", "note": "Agency"},
        ],
    },
    {
        "id": "distillation-intro",
        "title": "Distillation intro",
        "domain": "Petrochemical",
        "blurb": "VLE intuition, stages, and energy for separation columns.",
        "tags": ["distillation", "vle"],
        "methodologies": ["transport-phenomena", "property-models"],
        "requires": ["petrochemical-overview", "ideal-gas", "mass-balances"],
        "sources": [
            {"title": "Wikipedia — Distillation", "url": "https://en.wikipedia.org/wiki/Distillation", "note": "Survey"},
            {"title": "LibreTexts — Distillation", "url": "https://chem.libretexts.org/", "note": "Search distillation"},
        ],
    },
    {
        "id": "process-safety-petro",
        "title": "Process safety in plants",
        "domain": "Petrochemical",
        "blurb": "Overpressure, relief, and LOPA ideas for continuous processes.",
        "tags": ["process-safety"],
        "methodologies": ["risk-safety", "conservation-laws"],
        "requires": ["petrochemical-overview", "engineering-safety-overview"],
        "sources": [
            {"title": "Wikipedia — Process safety", "url": "https://en.wikipedia.org/wiki/Process_safety", "note": "Survey"},
            {"title": "CSB — Investigations", "url": "https://www.csb.gov/", "note": "Lessons learned"},
        ],
    },
    # Computational
    {
        "id": "computational-engineering-overview",
        "title": "Computational engineering overview",
        "domain": "Computational",
        "blurb": "Model → discretize → solve → verify → validate workflow.",
        "tags": ["cfd", "fea", "overview"],
        "methodologies": ["optimization-simulation", "numerical-approximation"],
        "requires": ["numerical-methods", "python-basics"],
        "sources": [
            {"title": "Wikipedia — Computational engineering", "url": "https://en.wikipedia.org/wiki/Computational_engineering", "note": "Survey"},
            {"title": "NASA — CFD resources", "url": "https://www.nasa.gov/", "note": "Search CFD"},
        ],
    },
    {
        "id": "fea-intro",
        "title": "Finite element analysis intro",
        "domain": "Computational",
        "blurb": "Weak form intuition, mesh, and common solid/thermal FEA uses.",
        "tags": ["fea", "mesh"],
        "methodologies": ["optimization-simulation", "continuum-fields"],
        "requires": ["computational-engineering-overview", "linear-algebra", "strength-of-materials"],
        "sources": [
            {"title": "Wikipedia — Finite element method", "url": "https://en.wikipedia.org/wiki/Finite_element_method", "note": "Survey"},
            {"title": "MIT OCW — Finite element", "url": "https://ocw.mit.edu/search/?q=finite+element", "note": "Course materials"},
        ],
    },
    {
        "id": "cfd-intro",
        "title": "CFD intro",
        "domain": "Computational",
        "blurb": "Navier–Stokes discretizations, turbulence models as modeling choices.",
        "tags": ["cfd", "ns"],
        "methodologies": ["optimization-simulation", "transport-phenomena"],
        "requires": ["computational-engineering-overview", "reynolds-number", "continuity-equation"],
        "sources": [
            {"title": "Wikipedia — Computational fluid dynamics", "url": "https://en.wikipedia.org/wiki/Computational_fluid_dynamics", "note": "Survey"},
            {"title": "NASA Glenn — CFD", "url": "https://www.grc.nasa.gov/www/k-12/airplane/numer.html", "note": "Intro numerics"},
        ],
    },
    # Aerospace (extra)
    {
        "id": "aerospace-overview",
        "title": "Aerospace engineering overview",
        "domain": "Aerospace",
        "blurb": "Aero, propulsion, structures, and guidance as coupled disciplines.",
        "tags": ["aerospace", "overview"],
        "methodologies": ["continuum-fields", "systems-engineering"],
        "requires": ["reynolds-number", "first-law-thermo"],
        "sources": [
            {"title": "Wikipedia — Aerospace engineering", "url": "https://en.wikipedia.org/wiki/Aerospace_engineering", "note": "Survey"},
            {"title": "NASA — Beginner's guide to aeronautics", "url": "https://www.grc.nasa.gov/www/k-12/airplane/", "note": "Glenn K-12"},
        ],
    },
    {
        "id": "flight-mechanics-intro",
        "title": "Flight mechanics intro",
        "domain": "Aerospace",
        "blurb": "Lift/drag, atmosphere models, and steady-level flight balances.",
        "tags": ["flight", "aero"],
        "methodologies": ["dimensional-analysis", "conservation-laws"],
        "requires": ["aerospace-overview", "bernoulli", "dimensional-analysis"],
        "sources": [
            {"title": "NASA — Lift and drag", "url": "https://www.grc.nasa.gov/www/k-12/airplane/lift.html", "note": "Intro"},
            {"title": "Wikipedia — Flight dynamics", "url": "https://en.wikipedia.org/wiki/Flight_dynamics_(fixed-wing_aircraft)", "note": "Survey"},
        ],
    },
    {
        "id": "propulsion-intro",
        "title": "Propulsion intro",
        "domain": "Aerospace",
        "blurb": "Thrust, rocket/jet idealizations, and nozzle basics.",
        "tags": ["propulsion", "nozzle"],
        "methodologies": ["thermodynamic-cycles", "conservation-laws"],
        "requires": ["aerospace-overview", "ideal-gas", "compressible-flow-intro"],
        "sources": [
            {"title": "NASA — Propulsion", "url": "https://www.grc.nasa.gov/www/k-12/airplane/shortp.html", "note": "Intro"},
            {"title": "Wikipedia — Jet engine", "url": "https://en.wikipedia.org/wiki/Jet_engine", "note": "Survey"},
        ],
    },
    # Materials (extra)
    {
        "id": "materials-overview",
        "title": "Materials engineering overview",
        "domain": "Materials",
        "blurb": "Processing–structure–properties–performance tetrahedron.",
        "tags": ["materials", "overview"],
        "methodologies": ["constitutive-relations", "property-models"],
        "requires": ["si-units", "continuum-and-properties"],
        "sources": [
            {"title": "Wikipedia — Materials science", "url": "https://en.wikipedia.org/wiki/Materials_science", "note": "Survey"},
            {"title": "NIST — Materials", "url": "https://www.nist.gov/materials", "note": "Agency hub"},
        ],
    },
    {
        "id": "stress-strain-curves",
        "title": "Stress–strain curves",
        "domain": "Materials",
        "blurb": "Elastic modulus, yield, ultimate strength, and toughness from tests.",
        "tags": ["mechanics", "testing"],
        "methodologies": ["constitutive-relations", "structural-mechanics"],
        "requires": ["materials-overview", "strength-of-materials"],
        "sources": [
            {"title": "Wikipedia — Stress–strain curve", "url": "https://en.wikipedia.org/wiki/Stress%E2%80%93strain_curve", "note": "Survey"},
            {"title": "Wikipedia — Young's modulus", "url": "https://en.wikipedia.org/wiki/Young%27s_modulus", "note": "Elastic modulus"},
        ],
    },
    {
        "id": "materials-selection-intro",
        "title": "Materials selection intro",
        "domain": "Materials",
        "blurb": "Ashby charts and multi-objective tradeoffs for design.",
        "tags": ["selection", "design"],
        "methodologies": ["constitutive-relations", "optimization-simulation"],
        "requires": ["materials-overview", "stress-strain-curves"],
        "sources": [
            {"title": "Wikipedia — Material selection", "url": "https://en.wikipedia.org/wiki/Material_selection", "note": "Survey"},
            {"title": "Wikipedia — Ashby plot", "url": "https://en.wikipedia.org/wiki/Material_selection#Ashby_plots", "note": "Charts"},
        ],
    },
    # Systems (extra)
    {
        "id": "systems-engineering-overview",
        "title": "Systems engineering overview",
        "domain": "Systems",
        "blurb": "Lifecycle processes from needs to retirement.",
        "tags": ["systems", "overview"],
        "methodologies": ["systems-engineering"],
        "requires": ["si-units"],
        "sources": [
            {"title": "Wikipedia — Systems engineering", "url": "https://en.wikipedia.org/wiki/Systems_engineering", "note": "Survey"},
            {"title": "NASA — Systems engineering handbook", "url": "https://www.nasa.gov/reference/systems-engineering-handbook/", "note": "Handbook"},
        ],
    },
    {
        "id": "requirements-interfaces",
        "title": "Requirements and interfaces",
        "domain": "Systems",
        "blurb": "Writing testable requirements and managing interface contracts.",
        "tags": ["requirements", "interfaces"],
        "methodologies": ["systems-engineering"],
        "requires": ["systems-engineering-overview"],
        "sources": [
            {"title": "Wikipedia — Requirements engineering", "url": "https://en.wikipedia.org/wiki/Requirements_engineering", "note": "Survey"},
            {"title": "INCOSE — Systems engineering", "url": "https://www.incose.org/", "note": "Society"},
        ],
    },
    {
        "id": "verification-validation",
        "title": "Verification and validation",
        "domain": "Systems",
        "blurb": "Did we build it right vs did we build the right thing.",
        "tags": ["vv", "testing"],
        "methodologies": ["systems-engineering", "computational-workflow"],
        "requires": ["requirements-interfaces", "testing-numerical-code"],
        "sources": [
            {"title": "Wikipedia — Verification and validation", "url": "https://en.wikipedia.org/wiki/Verification_and_validation", "note": "Survey"},
            {"title": "NASA — V&V practices", "url": "https://www.nasa.gov/", "note": "Search verification validation"},
        ],
    },
]


def render(stub: dict) -> str:
    fm = {
        "id": stub["id"],
        "title": stub["title"],
        "domain": stub["domain"],
        "status": "stub",
        "blurb": stub["blurb"],
        "tags": stub["tags"],
        "methodologies": stub["methodologies"],
        "requires": stub["requires"],
        "sources": stub["sources"],
    }
    body = (
        f"# {stub['title']}\n\n"
        f"{stub['blurb']}\n\n"
        "Add `equations:` ids from `knowledge/equations/` as this topic deepens.\n\n"
        "Narrative HTML under `web/articles/` remains the current rendered outline; "
        "this Markdown file is the structural source for the topic graph and AI index.\n"
    )
    return "---\n" + yaml.safe_dump(fm, sort_keys=False, allow_unicode=True) + "---\n\n" + body


def main() -> None:
    topics = CONTENT / "topics"
    topics.mkdir(parents=True, exist_ok=True)
    created = 0
    skipped = 0
    for stub in STUBS:
        path = topics / f"{stub['id']}.md"
        if path.exists():
            skipped += 1
            continue
        path.write_text(render(stub), encoding="utf-8")
        created += 1
        print("created", path.name)
    print(f"done created={created} skipped={skipped} total_defined={len(STUBS)}")


if __name__ == "__main__":
    main()
