---
id: jupyter-notebooks
title: Jupyter notebooks
domain: Coding
status: outline
blurb: Combine executable analysis, explanation, and visual evidence in a shareable
  document.
tags:
- jupyter
methodologies:
- computational-workflow
requires:
- python-basics
citations:
- cite.topic-jupyter-docs
equations:
- eq.coding.relative_error
- eq.coding.rmse
- eq.math.mean_variance
- eq.coding.plot_dpi
- eq.coding.unit_test_pass_rate
- eq.coding.notebook_cell_count
---

# Jupyter notebooks

A Jupyter notebook is a document that combines executable code cells with Markdown explanation, data, and rich output such as plots. A kernel executes code for an editing interface and retains state between cell runs. This makes notebooks effective for exploring data, demonstrating a calculation step by step, and communicating results with their context. The document is not simply a linear script: cells can be executed in a different order than they appear.

## Make execution understandable

Organize a notebook so readers can follow the question, assumptions, inputs, calculation, and interpretation. Use Markdown cells for rationale and units, and code cells for reproducible operations. Keep each cell focused, avoid hidden dependencies on earlier experiments, and restart the kernel and run cells from top to bottom before sharing. If a result depends on random sampling, set and explain a seed when repeatability is needed; this controls one source of variation but does not make a poor model valid.

## Checkable example

An engineering notebook might load a small temperature dataset, check the columns and units, convert values consistently, calculate a summary, and plot the measurements against elapsed time. A reader should be able to run the notebook in a fresh kernel and reproduce the same table and figure. Compare the stated units with axis labels, and confirm that the plot includes all expected observations. If execution fails only when run top-to-bottom, the notebook likely relied on hidden kernel state.

## Reproducibility and limitations

Record package requirements and data provenance; avoid embedding confidential or sensitive data in a notebook that will be shared. Large binary outputs can create noisy diffs, and notebooks are less suitable than tested modules for reusable production logic. Convert repeated calculations into functions and test them separately. Project Jupyter describes notebooks as shareable documents that combine code, prose, data, and visualizations, with different interfaces such as Notebook and JupyterLab. Continue to [Python basics](topic.html?id=python-basics), [NumPy arrays](topic.html?id=numpy-arrays), and [Matplotlib plotting](topic.html?id=matplotlib-plotting).

For review, clear stale outputs when they are misleading and ensure saved outputs correspond to the current source cells. Avoid using execution order as an implicit narrative: if readers must run cells in an undocumented sequence, the notebook is difficult to reproduce. Store reusable algorithms in importable modules, then let notebook cells orchestrate the analysis and explain the engineering interpretation.

Use notebook metadata consistently, including a stable kernel specification where possible, and note external files required to run the analysis. A notebook should state whether outputs are expected to be bit-for-bit reproducible or only numerically close, since library versions and platform behavior can affect results. This distinction helps reviewers focus on meaningful changes rather than irrelevant formatting differences.
