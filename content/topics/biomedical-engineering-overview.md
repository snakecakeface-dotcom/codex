---
id: biomedical-engineering-overview
title: Biomedical engineering overview
domain: Biomedical
status: outline
blurb: Frame biomedical engineering as quantitative design at interfaces among engineered
  systems, biology, and care.
tags:
- biomedical-engineering
- systems
- safety
methodologies:
- systems-engineering
- risk-safety
- computational-workflow
requires:
- si-units
- algebra-essentials
citations:
- cite.biomedical.nibib-engineering
- cite.biomedical.nibib-device-technologies
equations:
- eq.biomed.poiseuille_flow
- eq.biomed.compliance
- eq.biomed.hooke_soft_tissue
- eq.biomed.allometric_idea
- eq.biomed.young_laplace
---

# Biomedical engineering overview

Biomedical engineering applies engineering methods to biological systems and technologies intended to measure, support, or alter them. Its scope includes imaging, laboratory instruments, prostheses, implants, devices worn on the body, computational models, and technologies for research. Unlike a purely mechanical product, a biomedical system interacts with living tissue and people; biological variation, context of use, and possible harm therefore belong in the engineering problem definition from the start.

## A systems view

A useful design chain is need and intended use → requirements → sensing or actuation principle → device and interfaces → verification and validation → monitoring after deployment where applicable. Requirements should distinguish measurable performance from assumptions about physiology or user behavior. A sensor may measure a physical or chemical proxy rather than the underlying biological state directly; calibration, sampling, signal processing, uncertainty, and the environment all influence the reported value. Patient, operator, software, materials, power, data pathways, and maintenance are interacting parts of the system, not peripheral details.

Biomedical engineering spans disciplines rather than replacing them. Mechanics supports [biomechanics](topic.html?id=biomechanics); conservation models help organize [physiological fluid mechanics](topic.html?id=physiological-fluid-mechanics); circuit concepts underpin [biomedical instrumentation](topic.html?id=biomedical-instrumentation); and material choice and biological response meet in [biomaterials and device materials](topic.html?id=biomaterials-device-materials).

## Boundaries and responsibility

Engineering explanations and simplified models are not clinical guidance. A model established in a laboratory or for a population does not establish an individual diagnosis or treatment decision. Device performance claims depend on intended use, final configuration, user workflow, and evidence appropriate to risk. Regulatory and clinical evaluation are specialized processes; these fundamentals describe engineering reasoning, not a substitute for qualified clinical judgment or applicable regulatory requirements.
