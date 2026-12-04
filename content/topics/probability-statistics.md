---
id: probability-statistics
title: Probability and statistics
domain: Mathematics
status: outline
blurb: Quantify uncertainty in measurements, samples, and engineering decisions.
tags:
- stats
- uncertainty
methodologies:
- calculus-foundations
requires:
- integrals
- algebra-essentials
citations:
- cite.topic-probability-nist
equations:
- eq.math.gaussian_pdf
- eq.math.mean_variance
- eq.math.sample_variance
- eq.math.bayes
- eq.math.binomial_pmf
- eq.math.poisson_pdf
- eq.reliability.bayesian_update_beta
- eq.math.clt_idea
- eq.math.harmonic_mean
---

# Probability and statistics

Probability describes uncertainty in outcomes or models; statistics uses observed data to learn about a process. They are related but not interchangeable: a probability model describes what data could look like under assumptions, while an analysis estimates patterns from the data actually collected. Engineering applications include measurement summaries, reliability evidence, process monitoring, and comparison of design alternatives.

## Samples, summaries, and variation

A sample mean summarizes the center of observed values, while measures such as the range or standard deviation describe spread. A sample is not the population: a precise-looking average can still be uncertain when the sample is small, biased, or poorly measured. A probability distribution makes assumptions about possible values and their relative likelihood. The normal distribution is useful in many contexts but is not a universal model, particularly for bounded, skewed, multimodal, or extreme-event data.

## Checkable example

Suppose a sensor is checked repeatedly against a stable reference, and 8 of 10 readings fall within a specified tolerance. The observed in-tolerance fraction is 0.8. It is a descriptive result for those ten readings, not proof that the long-run probability is exactly 0.8. Repeat measurements may be correlated, the reference may have uncertainty, and the test conditions may not represent field conditions. Report the count, sample size, measurement conditions, and a suitable interval or uncertainty assessment rather than just the fraction.

## Reasoning carefully

Start by defining the quantity of interest and the data-generation process. Inspect plots and units, check for missing values and outliers, then select summaries and models appropriate to the measurement scale and sampling design. Distinguish confidence intervals for an unknown parameter from prediction intervals for future observations; they answer different questions. Association in observed data does not by itself establish causation, and an apparently rare outcome can be important when consequences are severe.

The NIST/SEMATECH e-Handbook provides engineering-oriented statistical methods. Link this topic to [dimensional analysis](topic.html?id=dimensional-analysis), [testing numerical code](topic.html?id=testing-numerical-code), and [failure distributions](topic.html?id=failure-distributions).

For repeated measurements, distinguish random variation from systematic bias. Repeating the same biased measurement can narrow a confidence interval around the wrong value. Calibration records, sampling procedures, and instrument resolution are therefore part of statistical evidence, not administrative details. When using a fitted distribution for risk, check tail behavior and report whether estimates are extrapolations beyond the observed data.

Sampling plans matter as much as the later calculation: measurements taken only during normal operation may miss startup behavior or rare failure modes. Preserve raw observations and record exclusions with reasons so the analysis can be reconstructed. For a decision threshold, consider both false alarms and missed events; selecting a cutoff is an engineering tradeoff informed by consequence, not just a statistical convenience.
