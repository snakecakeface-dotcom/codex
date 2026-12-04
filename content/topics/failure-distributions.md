---
id: failure-distributions
title: Failure distributions
domain: Reliability
status: outline
blurb: Exponential/Weibull life models and hazard-rate intuition.
tags:
- weibull
- life-data
methodologies:
- reliability-methods
requires:
- reliability-overview
- probability-statistics
citations:
- cite.civilmaterials.nist_weibull
equations:
- eq.reliability.exponential_reliability
- eq.reliability.mtbf
- eq.math.gaussian_pdf
- eq.reliability.weibull_reliability
- eq.reliability.failure_rate_weibull
- eq.reliability.bathtub_regions
- eq.reliability.weibull_cdf
- eq.reliability.mttf_exponential
---

# Failure distributions

Lifetime data describe time to a defined failure event. Reliability is the probability an item survives beyond a specified time under stated conditions; the failure-time distribution and its hazard rate provide complementary views. Model choice should reflect the failure mechanism and observed data rather than convenience.

## Exponential and Weibull models

The exponential model represents a constant hazard, often a useful baseline for a random-failure period. The Weibull family is more flexible: its shape parameter permits decreasing, constant, or increasing hazard over time. A scale parameter sets the characteristic time scale. Thus Weibull modeling can represent early-life defects or wear-out, but parameters alone do not establish a physical mechanism.

**Checkable reasoning.** If a fitted model’s shape indicates increasing hazard, a plausible interpretation is aging or accumulated damage; that interpretation should be checked against engineering evidence. Plot data and examine censoring: a unit removed from observation before failure contributes information and must not be treated as a failure at removal time.

## Limits

Small samples, mixed populations, changing operating conditions, and right-censoring complicate estimation. Compare model fit and uncertainty, and avoid extrapolating far beyond observed lifetimes without justification. See [Reliability engineering overview](topic.html?id=reliability-overview).
