---
id: engineering-safety-overview
title: Engineering safety overview
domain: Safety
status: outline
blurb: Identify hazards, reduce risk, and manage residual risk throughout an engineered
  system’s life.
tags:
- safety
- overview
methodologies:
- risk-safety
- systems-engineering
requires:
- si-units
- probability-statistics
citations:
- cite.safety-osha
equations:
- eq.safety.risk
- eq.safety.risk_matrix
- eq.safety.sil_pfd
- eq.materials.safety_factor
---

# Engineering safety: managing risk by design

Safety engineering is a lifecycle activity: identify hazards, estimate and evaluate risk, choose controls, verify their effectiveness, and monitor residual risk as the system changes. A hazard is a condition with potential for harm; risk combines the possibility of a hazardous event with its consequences. Risk is not a single objective number when likelihoods, severity judgments, and uncertainty are contested, so state the scenario and assumptions behind any ranking.

## From hazard to control

Consider a maintenance task near a moving mechanism. Identify hazardous energy and exposure, then first ask whether the hazard can be eliminated by design. If not, reduce it through substitution, guarding or separation, engineered interlocks, administrative procedures, and appropriate protective equipment. This hierarchy prioritizes controls that do not depend solely on perfect human action. For a chemical process, the analogous sequence includes reducing hazardous inventory or operating severity before relying on alarms or emergency response; see [process safety](topic.html?id=process-safety-petro).

Risk assessment helps prioritize, but it does not itself make a design safe. A matrix may support discussion but has coarse categories and can hide uncertainty. Record credible initiating events, exposure conditions, existing barriers, severity, likelihood evidence, and remaining risk. Requirements and controls should be assigned owners and verified: an assumed barrier that is absent, bypassed, or poorly maintained cannot be credited.

## Assurance over the lifecycle

Safety responsibilities span concept selection, design, procurement, construction, commissioning, operation, maintenance, and retirement. Worker participation and reporting matter because people doing the work often know where procedures and actual conditions diverge. OSHA’s recommended program emphasizes proactive hazard discovery, worker engagement, performance monitoring, and evaluation. Incident and near-miss learning should lead to corrective actions and checks for similar exposures elsewhere.

No design can claim zero risk merely because a checklist is complete. Applicable legal duties and domain-specific standards remain controlling, and acceptable-risk criteria depend on context and jurisdiction. Reassess after changes, new evidence, incidents, or failures of control.

**Related topics:** [Hazard analysis](topic.html?id=hazard-analysis-intro), [Functional safety](topic.html?id=functional-safety-intro).
