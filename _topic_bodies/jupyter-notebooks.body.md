# Jupyter notebooks

A Jupyter notebook is a document of cells. Code cells run in a kernel. Markdown cells carry the question, the units, and the interpretation. Outputs such as tables and figures are stored with the cell that produced them. This article answers how to structure a notebook so a fresh kernel reproduces it, how to score a small temperature series with the mean, RMSE, and a relative error, how cell counts and figure pixels enter a review, and how notebooks fail when execution order is the only narrative.

The kernel keeps state between runs. The document on disk is not that state. A reader who runs cells from top to bottom sees only what those cells assign. A reader who re-runs a plot cell against an old array sees a figure the source no longer describes.

## What to put in the document

Organize the notebook in the order a reviewer will rerun it.

1. Question and the decision the numbers support.
2. Imports and versions that matter for the numerics.
3. Inputs, units, and provenance of the file or the table.
4. Transformations, each in a cell small enough to re-run.
5. The summary statistic and the figure.
6. The interpretation, including what would falsify it.

Markdown holds rationale and units. Code holds operations. A cell that both loads a file, filters it, fits a model, and plots three panels is hard to rerun halfway. Split it. Repeated calculations become functions in a module; the notebook calls them and explains the result. The notebook is a poor place for the only copy of a solver.

Project Jupyter describes notebooks as shareable documents that combine code, prose, data, and visualizations, with interfaces such as Notebook and JupyterLab. The kernel name belongs in the metadata so a shared file opens on the same language runtime. External files the run needs should be named in the first Markdown cell, with a relative path.

## A temperature series, scored three ways

**Checkable example.** Elapsed time in seconds and a gas temperature in degrees Celsius:

| \(t\) (s) | 0 | 10 | 20 | 30 |
|---|---|---|---|---|
| \(T\) (°C) | 20.0 | 20.4 | 21.0 | 21.2 |

There are \(n=4\) finite samples. The sample mean is

$$
\bar{x}=\frac{1}{n}\sum_{i=1}^{n}x_i
$$

[eq.math.mean_variance]. The sum is \(20.0+20.4+21.0+21.2=82.6\), so \(\bar{T}=20.65\,^\circ\mathrm{C}\). The record is the mean of a finite sample. It does not by itself report a variance; a variance quoted next to this id is a different formula.

A model, stated before looking at the residual, predicts \(20.0,\ 20.5,\ 20.9,\ 21.3\). Residuals (measured minus predicted) are \(0,\ -0.1,\ 0.1,\ -0.1\). Squared residuals sum to \(0.03\). Root-mean-square error on comparable units is

$$
\mathrm{RMSE}=\sqrt{\frac{1}{n}\sum_{i=1}^{n}(y_i-\hat{y}_i)^{2}}
$$

[eq.coding.rmse]. \(\mathrm{RMSE}=\sqrt{0.03/4}=\sqrt{0.0075}\approx 0.0866\,^\circ\mathrm{C}\). The unit is the unit of \(T\), not a percent.

If a reference mean for this setup is \(20.7\,^\circ\mathrm{C}\), the relative error of the sample mean uses a nonzero reference:

$$
e_{\mathrm{rel}}=\frac{\lvert x-\hat{x}\rvert}{\lvert x\rvert}
$$

[eq.coding.relative_error]. Take \(x=20.7\) and \(\hat{x}=20.65\). Then \(e_{\mathrm{rel}}=0.05/20.7\approx 0.00242\), about 0.24 percent. Swapping the reference and the sample changes the denominator. Write which value is \(x\).

A fresh kernel that runs the load cell, then the mean cell, then the RMSE cell, reproduces \(20.65\,^\circ\mathrm{C}\) and \(\mathrm{RMSE}\approx 0.0866\,^\circ\mathrm{C}\). A plot of \(T\) against \(t\) includes four points, axis labels in seconds and degrees Celsius, and a title that names the sensor. The first point is \((0, 20.0)\) and the last is \((30, 21.2)\). If the line does not pass through those coordinates, the arrays were misaligned or the plot cell used a stale name.

## Figures, pixels, and cell counts

Saving the figure from the notebook is a raster choice when the output is PNG. Pixel count along the width is

$$
N_x=w_{\mathrm{in}}\cdot\mathrm{DPI}
$$

[eq.coding.plot_dpi], for raster output. A 6 inch wide figure at 150 DPI is \(N_x=900\) pixels. A screenshot of the notebook UI is not that figure: its pixel count follows the screen, and axis labels may be clipped. Save the axes from code and check the file.

Cell count for a two-type notebook is

$$
N_{\mathrm{cells}}=N_{\mathrm{code}}+N_{\mathrm{md}}
$$

[eq.coding.notebook_cell_count]. The assumption is two cell types. Raw cells or other extensions are outside that sum. A short analysis with 8 code cells and 5 Markdown cells has \(N_{\mathrm{cells}}=13\). The count is a review hint, not a quality score. Thirteen cells that must be run out of order are worse than eight cells that run downward. A notebook that hides three setup cells above a fold still counts them, and a fresh kernel still needs them.

Tests extracted from those cells have their own pass rate

$$
P=\frac{N_{\mathrm{pass}}}{N_{\mathrm{tests}}}
$$

[eq.coding.unit_test_pass_rate], on a defined suite. Moving the mean and RMSE into functions and asserting \(\bar{T}=20.65\) and the RMSE against \(\sqrt{0.0075}\) within a round-off tolerance is a four-line suite if you also assert array length and the rejected case of an empty sample. The empty sample is outside the finite-sample assumption of the mean: \(n=0\) makes the formula undefined. The test should expect an error, not a quiet NaN that a later plot skips.

## Reproducibility

Record package versions and where the temperature table came from. A seed belongs in the notebook when a result uses random sampling, and the text should say what the seed controls. The seed does not validate the model. State whether a reviewer should expect bit-for-bit outputs or agreement within a tolerance. Library versions and platform math can move the last bits of a fit even when \(\mathrm{RMSE}\) to two significant figures is stable.

Restart the kernel and run from the top before sharing. Clear outputs that came from an abandoned cell so the saved figure matches the saved source. Large binary outputs make noisy diffs; if the project stores notebooks in Git, agree on whether outputs are committed. Confidential series do not belong in a notebook that will be copied. Aggregate or synthetic rows, with the real path documented and kept out of the file, are the shareable form.

Use a stable kernel specification. Note every external file. If the run needs a harness tool or a data file, name it. A notebook that only works on one laptop because of an absolute path is not the document the Markdown claims it is.

## When to leave the notebook

Keep exploration in the notebook. Move a function into a module when a second notebook, a test file, or a harness check needs it. The module is imported; the notebook does not paste a second copy. Production paths, file writes, and long solvers do not belong in a cell that reruns on every open.

| Need | Put it in the notebook | Put it in a module or test |
|---|---|---|
| Narrative, units, a single figure | Yes | The plot helper can still be imported |
| The 20.65 °C mean on this table | Yes, as the call | The mean function and its empty-input test |
| A solver someone else will import | Only the call and the interpretation | The implementation |
| Credentials, raw personal data | No | No; keep them out of both |

Hidden kernel state is the common break. The symptom is a notebook that works on the author’s machine and fails top-to-bottom. The load cell was skipped because the array already existed. Fix the order, restart, and rerun. A second symptom is a figure whose series length does not match the table because a filter cell ran twice. Assign derived arrays to new names and print their lengths next to the source length.

## Limits and links

A notebook reproduces the operations it actually runs, on the inputs it actually loads. It does not establish that the sensor was calibrated or that \(20.65\,^\circ\mathrm{C}\) is the right control limit. Relative error, RMSE, and the mean answer three different questions: scale-free miss against a reference, typical magnitude of residuals, and the average of the finite sample.

Continue with [Python basics](topic.html?id=python-basics), [NumPy arrays](topic.html?id=numpy-arrays), and [Matplotlib plotting](topic.html?id=matplotlib-plotting). Assertions on the extracted functions belong to [Testing numerical code](topic.html?id=testing-numerical-code).
