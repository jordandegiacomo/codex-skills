# From execution trace to whiteboard

Choose a visual unit the viewer can track through a change. An object can be a node, an array slot, a stack frame, a pending request, or a row. Sometimes the slot stays fixed while its value changes. In a linked list, the node keeps its identity while its outgoing link may change.

## Example teaching beats

For a Python lower-bound search, the goal is to find the first index whose value is at least the target. Use the sorted list `[2, 4, 4, 9]` and target `4`. The duplicate makes the choice at equality visible.

| Beat | What the viewer sees | What the teacher asks or explains |
| --- | --- | --- |
| Predict | Four indexed cells and a fifth boundary marked 4 just past the end | “Which four do we want? The one at index one.” |
| Run the idea | Start with the half-open search interval [0, 4). Probe index 2, then 1, then 0. Keep the array stationary as the boundaries move. | “This four qualifies. An earlier one might qualify too. Keep its index as a possible answer and search the values to its left.” |
| Finish the idea | The bounds meet at index 1. Mark the answer and show its value. | “Everything to the left is too small. This is the first qualifying position.” |
| Read the code | Highlight `hi = mid` on equality. Cut to the first probe, move the right boundary from 4 to 2, then return to the loop condition. | “Index two leaves the interval of values to inspect. The right boundary can still be the answer.” |
| Check an edge | Search for 10 using the same board. Both bounds end at 4, just past the final cell. | “What tells the caller that no element qualifies?” |

Check the table against the actual implementation. Inclusive bounds, a different midpoint rule, or an early exit on equality change the picture.

## Geometry during a mutation

Give value labels, variable labels, data links, and active code lines separate visual roles. A linked-list node can have multiple incoming pointers. Place their labels on separate lines over the same node and keep the head pointer on the actual first node. For horizontally aligned boxes, connect the near side of each box at its vertical midpoint. Place the arrow tip on the edge rather than extending the shaft into the label. Use a separate lane for links that skip over another object. Draw an explicit null marker when an outgoing link becomes null.

When a diagram rearranges, interpolate the object boxes first and compute links from those interpolated boxes on every frame. Audit the hardest frame halfway through the move as well as at rest. An array diagram needs a different choice: reordering the cells themselves while teaching binary search would imply the input changed.
