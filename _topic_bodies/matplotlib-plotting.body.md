# Matplotlib plotting

Matplotlib turns numeric sequences into figures. The object-oriented path creates a `Figure` and one or more `Axes`. Methods on the axes draw data, set labels, and choose scales. The figure is the canvas. The axes is the coordinate region. A function can accept an axes and draw into it, which is how multi-panel reports stay consistent. `pyplot` is convenient for a quick interactive look; the explicit figure and axes are what a module should return or save.

This article answers how to pick a plot type, how to label quantities and units, how a mean, an RMS, and an RMSE belong in the caption or on the axes, how raster pixel count follows from size and DPI, and how a figure misleads even when the arrays are correct.

## Choose the mark that matches the data

| Data | Mark | Watch for |
|---|---|---|
| Ordered continuous series, such as temperature versus time | Line | Interpolation across a gap the sensor never measured |
| Paired observations with no reason to connect them | Scatter | Overplotting when many points share a coordinate |
| Categories | Bars | A bar chart of a continuous time series, which hides timing |
| A distribution | Histogram or box summary | Bin width that creates a peak the samples do not support |
| Wide dynamic range of positive values | Log axes | Nonpositive values, which a log axis cannot place |

A title states the comparison or the condition. Axis labels state quantity and unit. A legend names series, or direct labels sit on the lines when there are only two. Color is not the only distinction: line style or marker shape has to survive grayscale printing. Decoration that does not encode data competes with the series. Grid lines, when used, stay lighter than the data.

Uncertainty has to be named. An error bar can be a standard deviation, a standard error, or an interval from a model. Those are different lengths. The caption says which one was drawn. A bar without that sentence will be read as whichever one the viewer uses most often.

## Mean, RMS, and RMSE on the same figure

The sample mean of a finite sample is

$$
\bar{x}=\frac{1}{n}\sum_{i=1}^{n}x_i
$$

[eq.math.mean_variance]. For the three readings \(2,\ 4,\ 6\) in the same unit, \(\bar{x}=4\). A horizontal line at 4 on an axes labeled with that unit is a mean, not a fit, unless a fit was actually computed.

Root-mean-square over a defined window or a period is an integral, not a discrete average of markers:

$$
x_{\mathrm{rms}}=\sqrt{\frac{1}{T}\int_{0}^{T}x^{2}(t)\,dt}
$$

[eq.math.rms]. **Checkable example.** \(T=1\,\mathrm{s}\) and \(x(t)=2\) constant on that window. Then \(\int_0^1 4\,dt=4\), and \(x_{\mathrm{rms}}=\sqrt{4}=2\). The constant series is its own RMS. A second check: \(x(t)=\sin(2\pi t/T)\) over one period has average square \(1/2\), so \(x_{\mathrm{rms}}=1/\sqrt{2}\approx 0.707\). Plotting the sine wave and annotating 0.707 is honest only if the window in the integral is the window in the view. A partial period changes the value; the formula’s assumption is a defined averaging window.

Discrete residuals use RMSE, and the samples must share units:

$$
\mathrm{RMSE}=\sqrt{\frac{1}{n}\sum_{i=1}^{n}(y_i-\hat{y}_i)^{2}}
$$

[eq.coding.rmse]. Let \(y=(2,4,6)\) and \(\hat{y}=(2,5,5)\). Residuals are \(0,\ -1,\ 1\). Mean square is \(2/3\). \(\mathrm{RMSE}=\sqrt{2/3}\approx 0.816\) in the unit of \(y\). A caption can report the mean 4 and this RMSE together. They answer different questions: where the sample sits, and how far the predictions sit from it. The integral RMS is a third question and, for the constant signal, equals 2, which is not the RMSE.

Draw the predicted series and the measured series on one axes when the comparison is the point of the figure. A separate axes with a broken scale that hides the residual is how a 0.816 error disappears visually. If residuals are the decision quantity, plot residuals against the independent variable and mark zero.

## Size, DPI, and the file you actually wrote

Raster width in pixels is

$$
N_x=w_{\mathrm{in}}\cdot\mathrm{DPI}
$$

[eq.coding.plot_dpi]. The assumption is raster output. An 8 inch wide figure at 200 DPI has \(N_x=1600\). A vector save (SVG or PDF) does not have a DPI pixel count; scaling happens at render time. Quoting 1600 pixels for an SVG is outside the assumption.

Check the file after save, not only the interactive window. Tight layout, font size, and a long legend change what is clipped. A label that fits on screen at a large window can collide with the spine in the 8 inch export. Open the PNG and read the axis text. Confirm the first and last points: for a series plotted against indices, a length mismatch silently drops or the call errors. For the temperature-style series, equal lengths are a precondition, and the endpoints should match the table you claim to have plotted.

Use one style across a report so a reader can compare figures without relearning colors. Prefer a direct label when two series share an axes. More than a handful of series usually means the question was not split. Facet by condition instead of encoding everything in one legend.

## Scales and filters

A linear axis is the default because distances on the page match distances in the data. A logarithmic axis shows a wide range of positive values and cannot display zero or negative samples. The figure has to say how nonpositive values were handled: omitted, clamped, or plotted on a different axes. Omitting them without a sentence changes the mean a viewer estimates by eye.

Truncating the vertical axis so a small change fills the panel exaggerates it. Sometimes that magnification is the point, and the axis then shows the break or the offset explicitly. Interpolation between markers is a visual claim that the process was continuous at that resolution. Scatter markers without a line make a weaker claim. State filters: a moving average drawn as if it were the raw sensor is a different series and needs its own label.

Non-finite values (`NaN`, infinities) need a policy before the call. Some lines break at NaN, which is useful. A silent drop that changes \(n\) in the RMSE without changing the caption is not. Compute the mean and RMSE from the arrays you plot, and print \(n\).

## How figures fail

| Failure | What the viewer concludes | What to change |
|---|---|---|
| Axis labeled “temperature” with no unit | A 20.6 might be °C or °F or K | Quantity and unit in the label |
| Error bar unnamed | The bar is read as a standard deviation | Caption states the interval |
| Log axis and a zero in the series | The zero vanishes or the call warns | State the handling; do not leave a hole unexplained |
| DPI quoted for an SVG | A pixel count that does not exist for that file | Use [eq.coding.plot_dpi] only for raster |
| Window checked, PNG not opened | Clipped units, overlapping legend | Open the saved file |
| Mean line from a different filter than the points | The line misses the apparent center | Compute [eq.math.mean_variance] on the plotted sample |
| RMS annotation from a different window than the axes | 0.707 on a half period of a sine | Match \(T\) to the displayed window |
| Two series, one unlabeled | The legend is guessed from color | Name each series in the legend or on the line |

A plot is a view of the arrays you supplied. It is not a validation of the model that produced them. Pair the figure with the test that checks the underlying function, and keep the caption specific enough that the PNG still makes sense outside the notebook.

## Limits and links

Style does not repair a wrong unit or a truncated sample. The integral RMS and the discrete RMSE stay labeled as different reductions. The mean is the finite-sample average, not a trend.

Build the arrays in [NumPy arrays](topic.html?id=numpy-arrays). Keep the narrative around the figure in [Jupyter notebooks](topic.html?id=jupyter-notebooks). Lock the RMSE and the endpoints with [Testing numerical code](topic.html?id=testing-numerical-code).
