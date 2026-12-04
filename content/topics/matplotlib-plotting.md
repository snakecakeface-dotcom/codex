---
id: matplotlib-plotting
title: Matplotlib plotting
domain: Coding
status: outline
blurb: Build clear, labeled figures for technical analysis and communication.
tags:
- plots
methodologies:
- computational-workflow
requires:
- numpy-arrays
citations:
- cite.topic-matplotlib-quickstart
equations:
- eq.math.rms
- eq.coding.rmse
- eq.math.mean_variance
- eq.coding.plot_dpi
---

# Matplotlib plotting

Matplotlib turns numeric data into figures. The object-oriented workflow creates a `Figure` and one or more `Axes`, then uses methods on each axes to plot data, set labels, add legends, and control scales. A figure is the overall canvas; axes are the coordinate regions within it. This explicit structure is easy to reuse in functions and multi-panel figures, while `pyplot` remains convenient for quick interactive work.

## Make the figure carry its meaning

Choose a plot type suited to the data: a line for an ordered continuous sequence, a scatter plot for paired observations, or a bar chart for categories. Label axes with quantity and unit, state what each series represents, and choose a scale that does not conceal relevant structure. A title can state the comparison or condition. Include uncertainty or reference limits when they affect the interpretation. Avoid decoration that competes with data and make distinctions readable without relying on color alone.

## Checkable example

For temperature readings over time, create one axes, plot elapsed time against temperature, and label the horizontal axis in seconds and the vertical axis in degrees Celsius. Verify the two arrays have matching lengths, inspect the first and last points, and confirm the trend agrees with the data rather than an assumed expectation. If multiple sensors are compared, use distinct markers or line styles and a legend naming each sensor. Save the figure at a resolution and size suitable for the report.

## Interpretation and limits

A plot is a view of supplied data, not a validation of the model that generated it. Truncated axes, inappropriate interpolation, overplotting, or unreported filtering can mislead; disclose transformations and show relevant data limits. Check missing or non-finite values before plotting and make sure units are consistent across series. Matplotlib’s quick-start guide explains figures, axes, artist objects, plotting inputs, and interface styles. Pair this topic with [NumPy arrays](topic.html?id=numpy-arrays) and [testing numerical code](topic.html?id=testing-numerical-code).

Use a consistent style across a report so viewers can compare figures without relearning conventions. When showing uncertainty, explain whether bars represent standard deviation, standard error, or an interval; these are not interchangeable. Prefer direct labels when there are few series, and avoid too many plotted quantities on one axes. Inspect the saved output itself because layout, fonts, and clipping can differ from the interactive preview.

For time series, make the time basis and sampling interval clear; for comparisons, ensure the axes use compatible scales. A logarithmic axis can reveal a wide dynamic range but cannot display nonpositive values without an explicit handling choice. Include data source and processing notes in the figure caption or accompanying text so the graphic remains interpretable outside the original notebook.
