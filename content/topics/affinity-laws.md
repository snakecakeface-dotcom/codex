---
id: affinity-laws
title: Pump affinity laws
domain: Mechanical
status: outline
blurb: Scale a pump's flow, head, and power between similar operating conditions.
tags:
- pumps
- similarity
methodologies:
- dimensional-analysis
requires:
- pump-curves
- dimensional-analysis
equations:
- eq.mechanical.pump_affinity
citations:
- cite.mechchem-doe-pumps
---

# Pump affinity laws

Pump affinity laws estimate how a centrifugal pump's characteristic curve changes when rotational speed or impeller diameter changes. For geometrically similar pumps operating with the same liquid, they express similarity scalings: at corresponding points, flow rate scales with speed, developed head with speed squared, and shaft power with speed cubed. The relationship is recorded as [eq.mechanical.pump_affinity]; it is a comparison rule, not an independent pump-performance curve.

## Applying the speed scaling

Suppose a pump delivers 40 L/s at 1500 rpm and 18 m of head at the corresponding curve point. If speed changes to 1800 rpm, the speed ratio is 1.2. The estimated corresponding flow is 48 L/s and head is 25.9 m (18 × 1.2²). Power at that point scales by 1.2³ = 1.728, so the estimated shaft demand is about 73% higher than before. The large cubic increase is a practical warning: check motor loading, not only whether the flow increase is desirable.

Diameter-change rules have the same nominal first-, second-, and third-power structure only when the new impeller is geometrically similar and operation remains comparable. Trimming an impeller changes blade geometry, and manufacturer's correction curves are preferable to an unqualified similarity estimate.

## Assumptions and limitations

Use the laws to transform known test or catalogue data, not to predict an entire real system. The rules presume corresponding points, similar efficiency, and unchanged fluid properties; viscosity, cavitation, Reynolds-number effects, clearances, and motor efficiency can all disturb ideal scaling. A new speed also moves the operating point because the piping system imposes its own head requirement. Intersect the changed pump curve with that system curve as described in [Pump curves & operating point](topic.html?id=pump-curves), then verify allowable operating range and suction margin. For the basic physical curve, see [pump curves](topic.html?id=pump-curves); for resistance changes, see [minor losses](topic.html?id=minor-losses).

The DOE handbook's pump chapter presents the speed laws and emphasizes that operating flow is determined jointly by the pump curve and system characteristic. Treat calculations as screening estimates, especially when speed is changed substantially or the fluid is not water-like.
