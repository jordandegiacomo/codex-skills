---
name: code-explainer-video
description: Create or revise narrated whiteboard videos that teach an algorithm or code behavior in any programming language. Use for a rendered code explainer with clean animated drawings, a worked example, and a code walkthrough.
---

# Code Explainer Video

Teach the viewer to predict what the program will do. Use the language, code, and terminology from the request. For a video request, deliver a playable video with the requested audio. A storyboard can also be a deliverable when requested.

## Develop the lesson

1. **Work the example.** Identify the input contract and the result a viewer can check. Execute the supplied code when practical. Record the identities, values, and variables at the statements that change the outcome. If the supplied code disagrees with the intended result, surface the discrepancy before teaching a corrected version.
2. **Teach the entire algorithm visually first.** Use one small example all the way from input to output. Give the viewer a question worth answering. Show why each decision preserves what the algorithm still needs. Spend time on the first surprising change, then compress repetitions once the viewer can predict them.
3. **Replay the same example through the code.** Preserve identifiers and language semantics. Reveal a readable block at a time and highlight the statement being executed. At a tricky line, cut back to the exact earlier drawing, show its before and after states, and return to the same place in the code. Distinguish a variable moving from the data structure changing.
4. **Close the loop.** Trace the result from the program’s real entry point. Use a boundary case that exercises a different branch. For interview lessons, explain time and auxiliary space in terms of the actual operations.

## Draw and narrate

Use a dark board, clean ink and high-contrast text as a starting point. Reveal a stroke along a deliberate path and let the finished line settle. Keep unchanged marks stable. Place a short explanation of *why* near the diagram when it helps. Use separate space for code if both views need to be visible. See the [worked storyboard and drawing notes](references/storyboard.md) when planning state-heavy scenes.

Build geometry from the scene state. A link begins at the source boundary and its tip touches the destination boundary. Recompute both endpoints during movement. Give each object a stable ID independent of its value or position. Stack labels that refer to the same object. Animate reordered objects when the order matters and preserve their identities throughout the move.

Use conversational speech in an original teaching voice. Write short, speakable phrases and expand symbols naturally. Have a natural-sounding voice read a passage with the trickiest identifier before rendering the full narration. Reuse an approved voice when available. Align reveals to the recorded words and leave a beat after a question. Preserve supplied narration or a requested silent format. If narration cannot be produced, identify what the delivered artifact contains.

## Render and check

Use the project's renderer when one exists. Otherwise choose a drawing tool that supports stable geometry and timeline control. Use the [scene assembly guide](references/assembly.md) and [assembly helper](scripts/assemble.py) when you have individual animation and narration clips. They produce a chaptered MP4 and work independently of the drawing or speech tool.

Inspect the **encoded export** at viewing size. Sample the first state, the instant before and after the hardest mutation, the code-to-diagram callback, and the final result. Also watch moving arrows between those frames. Compare each pointer, index, or active line against the recorded execution. Listen across a scene boundary for cut words, pacing and pronunciation. Correct the scene and re-export if the picture teaches a different operation. When independent visual review is requested, give the reviewer the export and the expected trace, and check the corrected frames after any fix.
