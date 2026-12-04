# Functions and modules

A function gives a name to a computation with inputs and a returned value. The parameters are the interface: what the caller must supply, in which units, and on what domain. The implementation can change as long as that contract holds. This article answers how to shape that contract, how modules and imports expose it, how cost bounds attach to the algorithm inside the function, and how a temperature-difference converter stays distinct from an absolute-temperature conversion.

Prefer returning values to printing them. A returned number can be tested, plotted, or passed on. A printed number has already left the program.

## The interface

State, in the docstring and in the parameter names, the meaning, the unit, and the range. `delta_celsius` says the input is a difference. `value` does not. Document exceptions the caller is expected to handle: a non-numeric input, a magnitude outside the correlation, a missing file. Hidden global state makes the same arguments return different results. A pure function, output determined by its arguments and free of external writes, is the easiest function to test.

Mutable default arguments persist across calls. A default list that accumulates measurements will still hold yesterday’s row on the next call. Use `None` as the default and create the list inside the body when the function needs a fresh container.

Side effects that remain — a file read, a random draw, a network call — belong in the docstring in one concrete sentence. Callers should not discover them by watching the working tree change.

**Checkable example.** A function converts a temperature *difference* from degrees Celsius to kelvin. The magnitude is unchanged: a rise of \(10\) on the Celsius scale is a rise of \(10\,\mathrm{K}\). Expected results: input `0` returns `0`; input `10` returns `10`. An absolute temperature of \(20\,^\circ\mathrm{C}\) is not this function’s input. Document a second function if you need \(T/\mathrm{K} = t/^\circ\mathrm{C} + 273.15\). Sending 20 through the difference function and labeling the result 20 K absolute is a wrong interface, even though the arithmetic for differences is exactly that return. The two operations differ by the offset. Tests should call both if both exist, and the difference test should not accept 293.15 for an input of 20.

## Modules, imports, and the main guard

A module is a file of definitions other files can import. Put reusable functions in the module. Put argument parsing, file paths, and prints in a small driver. Importing a module runs its top-level statements. A module that computes a heavy table or writes a file at import time will do that work for every caller, including a test collector. Keep import cheap. Guard the driver:

The pattern is a main function that parses and calls, and a conditional so that importing the module does not run the driver. Tests import the conversion function and never start the command-line path.

Import the module, or import the names you use, in a way that a reader can see where a function came from. A file that copies a function body into a notebook and also leaves it in the module will diverge. One definition, imported, is the contract.

| Placement | Belongs in the module | Belongs in the driver or notebook |
|---|---|---|
| Difference-to-kelvin conversion | Yes, pure function | A call with a labeled input |
| Path to today’s data file | No | Yes |
| Print of a debug table at import | No | Behind the main guard, if anywhere |
| Docstring with units and exceptions | Yes | The notebook can repeat the example, not the rules |
| Matrix product used by three tools | Yes | Each tool passes its own arrays |

## Cost of the body

When the function multiplies matrices with the schoolbook triple loop, the cost is

$$
T(n)=\Theta(n^{3})
$$

[eq.coding.complexity_matmul], for the schoolbook algorithm. The entry it computes, when the inner dimensions are compatible, is

$$
(AB)_{ij}=\sum_{k}A_{ik}B_{kj}
$$

[eq.math.matrix_multiply]. A function named `matmul` that returns the element-wise product violates this interface even if the shapes match and the tests only check `shape`. Assert one entry. For rows `(1, 2)`, `(3, 4)` times rows `(5, 6)`, `(7, 8)`, the \((0,0)\) entry is \(19\). That single number locks the contract.

A double loop with constant work per inner iteration is

$$
T(n)=\Theta(n^{2})
$$

[eq.coding.complexity_loop]. Use it for a function that, for example, fills an \(n\times n\) distance table with a constant-time body. Do not cite it for a function whose body calls schoolbook `matmul`. The assumption is constant inner work. Say which bound you mean in the docstring when the choice affects whether the function is usable inside a time step.

Comparison-sort lower bound is a neighbor when the function merely orders records:

$$
T(n)=\Omega(n\log n)
$$

[eq.coding.big_o_sort], in the comparison model. A function that sorts sensor ids before joining them cannot promise a linear comparison sort of arbitrary \(n\). Algorithms that hash or radix-order integer keys are outside the assumption. One sentence of contract is enough: “ordering uses comparisons; large \(n\) will not be linear in the comparison model.”

Repeated calls that walk the same array pay cache behavior. On a defined window,

$$
h=\frac{N_{\mathrm{hit}}}{N_{\mathrm{hit}}+N_{\mathrm{miss}}}
$$

[eq.coding.cache_hit_rate]. The function does not set \(h\). The machine and the access pattern do. A routine that strides through columns of a row-major array can lower \(h\) relative to a contiguous walk of the same \(N\) elements. Profile the function on the array size the caller will pass. A microbenchmark on eight floats will report a flattering hit rate and a misleading time. The record requires a stated policy window before \(h\) is a number you can quote.

## Testing the contract

Tests import the module. They do not subprocess the driver unless the test is about argument parsing. For the difference converter: `0 → 0`, `10 → 10`, and a clearly rejected type if you raise on non-numeric input. For `matmul`: the entry `19`, a shape mismatch that raises, and a small identity check \(AI=A\). Keep units in the test name or the assertion message.

Separate the numerical kernel from file parsing. The kernel receives already validated magnitudes and a documented unit. The parser owns missing columns and unit strings. Each can fail without the other, and each can be tested without a network or a harness process.

When a function wraps a harness dispatch, the function’s contract includes the audit status. Returning only a float teaches callers to ignore `rejected`. Return the record, or raise a named exception that carries the rejection. That choice is part of the interface and belongs in the docstring.

## How module boundaries fail

| Failure | What you observe | Contract fix |
|---|---|---|
| Absolute temperature sent through the difference function | 20 °C reported as 20 K | Second function, second test, offset documented |
| Mutable default list | Results depend on call history | Fresh container inside the function |
| Work at import | Tests and tools are slow or write files on import | Main guard; import only definitions |
| Element-wise product named `matmul` | Shapes pass, \((0,0)\) is 5 instead of 19 | Assert [eq.math.matrix_multiply] |
| Quadratic bound on a cubic body | A “fast” helper that cannot finish a refined mesh | Cite schoolbook \(T(n)=\Theta(n^{3})\) for that body |
| Sort bound treated as a measured time | A deadline computed from \(\Omega(n\log n)\) | The record is a comparison-model lower bound |
| Hit rate with no window | A docstring claims \(h=0.8\) forever | [eq.coding.cache_hit_rate] needs a defined window |
| Printed result, no return | A caller parses stdout | Return the value; print in the driver |

## Limits and links

A function does not become correct because it has a docstring. The docstring makes the intended contract checkable. Cost symbols \(\Theta\) and \(\Omega\) describe algorithms under the assumptions on each record. They do not replace a measurement on the target size, and a measurement does not replace the assumption check.

Start from [Python basics](topic.html?id=python-basics). Test the contract in [Testing numerical code](topic.html?id=testing-numerical-code). Array bodies are [NumPy arrays](topic.html?id=numpy-arrays). Symbolic derivatives that a numerical function later evaluates are [Symbolic math with SymPy](topic.html?id=sympy-symbolic). Dispatch wrappers are [Calling the engineering harness](topic.html?id=calling-engineering-harness).
