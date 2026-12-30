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

Use “reads” or “holds” for observed values. In C++ examples, `=` denotes a write and `==` a comparison. Reveal a grid value only after the bounds check permits reading it. Keep the highlighted statement, active coordinates and displayed state consistent.

## Make recursive calls sequential

A tour of several call sites is a preview, not an execution trace. Label it and use reference emphasis. During execution, identify which frame owns the displayed code. If the caller remains highlighted on a recursive call while its descendants move elsewhere, label it as waiting for that call to return. Update the stack and active cell consistently before resuming the caller or outer scan.

When a visited mark changes the control flow, reset a previous cycle illustration. Show the new attempted visit stopping at the marked cell and returning, rather than leaving an unchanged cycle on screen. Repeated stop-calls may be summarized, but the summary must not imply simultaneous calls.

## Leave time to see each mutation

Match meaningful changes to the actual recorded words. When speech compresses steps into “down twice,” make both moves separately discernible and align the second with the end of that phrase. Use the following hold to inspect the resulting mark instead of rushing several changes and leaving an unexplained static frame.

Choose an example that exposes the learner's mistaken grouping rule. For connected components, a path that bends through another column can show why several column runs belong to one island. Preserve object identity as the explanation changes from the drawing to the code.
