# Code presentation and execution cues

Read when planning or reviewing a code walkthrough. These checks apply to the rendered teaching sequence, including intermediate frames.

## Show the intended code structure

Derive displayed code from the verified implementation instead of retyping a simplified version that changes its meaning. Preserve meaningful indentation and nesting. For C++, use four spaces per level; show opening and closing braces when presenting a function definition. A signature ending in a semicolon is a declaration: use it only when teaching declarations and label it accordingly.

Keep short excerpts readable, with their scope explicit. Label a partial function as a function excerpt and mark omitted checks or operations with comments. Do not join separate declarations and free-standing body statements into what appears to be one complete C++ block. Preserve visible enclosing context for nested loops and conditionals. Fit code, closing braces, grid indices and stack labels in separate space; reduce the excerpt or change the layout before shrinking type excessively.

## Give emphasis a precise meaning

Use separate visual treatments for:

- **Execution:** the statement being evaluated or performed in the identified frame.
- **Preview or reference:** a direction tour, a signature, or a statement being explained without executing it.
- **Observation:** the value a cell or variable currently holds.

Reserve the execution highlight for the first role. A static bracket can identify the only increment statement without suggesting it executed on a water cell. During a cursor advance, clear the execution highlight or show the actual loop update; do not re-test the previous cell after a helper returns.

Make both execution and reference emphasis clearly visible at the intended playback size, using the saved highlight style. A restrained line band or operand box can preserve readable selected text; a tiny margin tick or slight text-color change is insufficient as the only focus cue. Do not introduce high-saturation fills or flashing markers merely to increase visibility. Keep the treatment within the code area and preserve adjacent annotations. For a compound guard, focus the operand being evaluated rather than implying that the entire line executes at once.

Use “reads” or “holds” for observed values. In C++ examples, `=` denotes a write and `==` a comparison. Reveal a grid value only after the bounds check permits reading it. Keep the highlighted statement, active coordinates and displayed state consistent.

## Turn boundary questions into an evaluation trace

For a combined stopping condition, show the language's actual evaluation order. In C++ a chain of `||` operands evaluates left to right and stops at the first true operand. Trace an invalid coordinate through the bounds check and visibly mark the remaining conditions, including the grid access, as skipped. Then contrast it with valid coordinates that reach the cell check. A hypothetical unsafe order must be clearly labeled as incorrect; do not animate an invalid access as a valid program step.

Separate the last valid index from the first invalid one: for a dimension of five, those are four and five. Show equality triggering `>=`. If recursion returns immediately there, do not imply that this particular trace continues arbitrarily farther beyond the edge.

Explain interface choices through their effects when they caused confusion. A mutable grid reference exposes the same visited marks to the caller; a helper that communicates through those mutations can return `void`. Small dimension values can be copied, and `const` restricts changes to those local copies. Signed neighbor coordinates motivate compatible signed bounds. Naming cached vector dimensions can improve readability; `vector::size()` is already constant time. Keep these explanations scoped to the implementation being taught rather than making every lesson cover C++ parameter passing.

## Make recursive calls sequential

Distinguish runtime mechanisms from data structures the learner explicitly creates. Introduce a recursion diagram as “Recursive calls — managed automatically” before showing its frames; explain that the program remembers unfinished calls, parameters and resume positions. Do not label it simply “stack” in a way that suggests the code declares a stack container. Connect the later space-complexity discussion to this automatic call-stack memory.

A tour of several call sites is a preview, not an execution trace. Label it and use reference emphasis. During execution, identify which frame owns the displayed code. If the caller remains highlighted on a recursive call while its descendants move elsewhere, label it as waiting for that call to return. Update the stack and active cell consistently before resuming the caller or outer scan.

During recursive returns, distinguish control resuming in a waiting call from a new traversal or mutation. If a grid cursor would look like exploration walking backward across visited cells, clear it during unwinding and show the return in the call diagram; keep visited marks stable. A real neighbor probe of a visited cell is a separate guard evaluation, not a second mark.

When a visited mark changes the control flow, reset a previous cycle illustration. Show the new attempted visit stopping at the marked cell and returning, rather than leaving an unchanged cycle on screen. Repeated stop-calls may be summarized, but the summary must not imply simultaneous calls.

For component counting, distinguish discoveries from visits. Highlight the outer increment once, keep the counter steady while the helper marks several cells, then show the later scan reading a visited value and skipping that whole branch. Only a new component causes the next increment.

## Explain a diagram before its shorthand

Introduce what each visual group represents before explaining how entries reach it. For hash buckets, a drawer analogy can make the grouping concrete. If the example uses `key % 4`, explain that `%` gives the division remainder and trace a key through the quotient, remainder and destination. Include a key smaller than the divisor when that distinction caused confusion. Label toy routing rules and internal layouts as illustrations, and clarify which bookkeeping the container handles automatically.

## Leave time to see each mutation

Match meaningful changes to the actual recorded words. When speech compresses steps into “down twice,” make both moves separately discernible and align the second with the end of that phrase. Use the following hold to inspect the resulting mark instead of rushing several changes and leaving an unexplained static frame.

Choose an example that exposes the learner's mistaken grouping rule. For connected components, a path that bends through another column can show why several column runs belong to one island. Preserve object identity as the explanation changes from the drawing to the code.
