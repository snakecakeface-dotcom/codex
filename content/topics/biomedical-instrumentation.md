---
id: biomedical-instrumentation
title: Biomedical instrumentation
domain: Biomedical
status: outline
blurb: Describe transducers and measurement chains that convert physiological phenomena
  into interpretable signals.
tags:
- instrumentation
- sensors
- measurement
methodologies:
- circuit-analysis
- constitutive-relations
- computational-workflow
- risk-safety
requires:
- si-units
- algebra-essentials
equations:
- eq.elec.ohms_law
- eq.elec.impedance
- eq.elec.charge_current
- eq.biomed.snr
- eq.biomed.nyquist_rate
- eq.mechatronics.adc_resolution
- eq.biomed.ekg_period
- eq.biomed.strain_gauge
- eq.elec.wheatstone
- eq.biomed.ohm_law_biopac
citations:
- cite.biomedical.nibib-engineering
- cite.biomedical.nibib-device-technologies
---

# Biomedical instrumentation

Biomedical instrumentation turns a physical, chemical, or biological quantity into a signal that can be displayed, stored, or used by a device. A measurement chain commonly includes a measurand, transducer, analog front end, filtering, digitization, signal processing, and a display or communication path. Each stage can introduce bias, noise, drift, saturation, quantization, or delay. The result is an estimate conditioned on sensor placement, calibration, bandwidth, sampling, and the environment—not an unmediated view of physiology.

## Electrical interfaces and signal quality

Electrodes and other sensors couple a biological source to an electronic circuit. [Ohm's law](topic.html?id=charge-current-voltage) and impedance concepts help analyze loading and signal transfer; [eq.elec.impedance] extends resistance to frequency-dependent behavior, while [eq.elec.charge_current] defines current in a circuit model. Real electrode-skin interfaces can be frequency-dependent and motion-sensitive, and electrical interference may be comparable to a weak signal. Input impedance, common-mode rejection, grounding, shielding, filtering, and isolation are design considerations whose tradeoffs depend on the application. Sampling must preserve the relevant bandwidth and avoid aliasing; filtering cannot recover information that was never acquired.

## Calibration, validation, and safety

Calibration relates instrument output to reference quantities over a stated range. Verification asks whether the implementation meets specified requirements; validation asks whether the system is fit for its intended use. Traceability, uncertainty, repeatability, drift, and data handling belong in the performance record. A research-grade prototype or consumer wearable is not automatically a clinically validated monitor. Devices that contact people or deliver energy require risk controls appropriate to their design and use; these notes do not specify clinical operation or substitute for applicable safety standards or professional guidance.

For context on the full design lifecycle, see [biomedical engineering overview](topic.html?id=biomedical-engineering-overview). For how materials and tissue interactions influence sensor interfaces, see [biomaterials and device materials](topic.html?id=biomaterials-device-materials).
