---
name: code-explainer-video
description: Create or revise narrated whiteboard videos that teach an algorithm or code behavior in any programming language. Use for a rendered code explainer with clean animated drawings, a worked example, and a code walkthrough.
---

# Code Explainer Video

Teach the viewer to predict what the program will do. Use the language, code, and terminology from the request. For a video request, deliver a playable video with the requested audio. A storyboard can also be a deliverable when requested.

Read [saved defaults](references/defaults.md) before planning voice and visuals. Apply them unless the current request overrides them.

## Develop the lesson

1. **Work the example.** Identify the input contract and the result a viewer can check. Execute the supplied code when practical. Record the identities, values, and variables at the statements that change the outcome. If the supplied code disagrees with the intended result, surface the discrepancy before teaching a corrected version.
2. **Present the question.** Show the complete question from the opening frame and narrate the displayed wording, including examples and constraints. Highlight the section being read in time with the recorded speech. Keep the whole question readable; use a dedicated board without competing prose.
3. **Teach the entire algorithm visually first.** Use one small example all the way from input to output. Give the viewer a question worth answering. Show why each decision preserves what the algorithm still needs. Spend time on the first surprising change, then compress repetitions once the viewer can predict them.
4. **Replay the same example through the code.** Preserve identifiers and language semantics. Reveal a readable block at a time and highlight the statement being executed. At a tricky line, cut back to the exact earlier drawing, show its before and after states, and return to the same place in the code. Distinguish a variable moving from the data structure changing.
5. **Close the loop.** Trace the result from the program’s real entry point. Use a boundary case that exercises a different branch. For interview lessons, explain time and auxiliary space in terms of the actual operations.

Before drawing a code walkthrough, read [code presentation and execution cues](references/code-presentation.md). Render excerpts from the verified source, preserve its nesting and definition syntax, and distinguish execution from previews and explanatory emphasis.

When revising after a tutoring session, use the learner's actual questions to choose what needs more time. Reconcile the latest accepted implementation with every displayed signature, argument order, identifier and traversal order; earlier examples may use equivalent but different choices. Explain the consequence with a concrete state change and compress repetition elsewhere.

Give each section a distinct teaching purpose. Remove repeated explanations before recording. A section asking *why* must explain the choice or tradeoff: for example, indices preserve answer positions and elapsed-day calculations that temperatures alone cannot supply. Code replay should connect statements to the earlier trace rather than retell every beat. Write narration for a viewer who has not seen the tutoring chat. Omit conversational references, optional-variable commentary, and incidental syntax corrections unless they are necessary to the lesson.

## Draw and narrate

Use the saved visual reference as the default: a dark board, handwritten headings, thin white/teal outlines, and restrained amber highlights. Keep the working diagram stable and follow the saved code-layout preference, preserving as much actual code as remains readable with a clear active-line highlight. Inspect actual reference motion when adapting its style; thumbnails and transcripts do not establish animation behavior. Smoothly move pointers or tokens only when the algorithm calls for it, and use explicit replay/flashback cues for callbacks. The saved style is a user preference, not evidence of audience retention. Reveal a stroke along a deliberate path and let the finished line settle. Keep unchanged marks stable. Place a short explanation of *why* near the diagram when it helps. Use separate space for code if both views need to be visible. See the [worked storyboard and drawing notes](references/storyboard.md) when planning state-heavy scenes.

Build geometry from the scene state. A link begins at the source boundary and its tip touches the destination boundary. Recompute both endpoints during movement. Give each object a stable ID independent of its value or position. Stack labels that refer to the same object. Animate reordered objects when the order matters and preserve their identities throughout the move.

Use conversational speech in an original teaching voice. Write short, speakable phrases and expand symbols naturally. Reuse the saved approved voice and delivery instructions; do not reopen casting for each video. For a new voice or material delivery change, obtain approval on a representative sample containing the trickiest identifier before rendering all narration. Record the exact voice ID and delivery settings for reproducibility. Align reveals to the recorded words and leave a beat after a question. Preserve supplied narration or a requested silent format. If narration cannot be produced, identify what the delivered artifact contains.

Fit scene length to the recorded speech. Do not slow narration merely to fill a planned animation slot. Trim excess silence using word timings and the waveform together; neither silence detection nor transcription alone reliably locates a complete word. Check edits for omitted words, false starts, added speech and complete endings, following the speech provider's review and replacement limits. For visual-only revisions, preserve the approved audio and chapter timing when practical and verify that preservation.

Do not add running captions by default. Keep the question, code, meaningful diagram labels, and calculations; synchronize those visuals with speech so the viewer does not have to read one explanation while hearing another.

For an audio-only sentence removal, replace the requested sentence with silence. Preserve all video frames, total duration, chapter timing, and prior edits. Work from the latest delivered version, use recorded word timings to protect adjacent sentences, and verify the silent interval and unchanged video stream after export.

## Render and check

Use the project's renderer when one exists. Otherwise choose a drawing tool that supports stable geometry and timeline control. Use the [scene assembly guide](references/assembly.md) and [assembly helper](scripts/assemble.py) when you have individual animation and narration clips. They produce a chaptered MP4 and work independently of the drawing or speech tool.

Inspect the **encoded export** at viewing size. Sample the first state, the instant before and after the hardest mutation, the code-to-diagram callback, and the final result. Also watch moving arrows between those frames. Compare each pointer, index, or active line against the recorded execution. When audio perception is available, listen across scene boundaries for cut words, pacing and pronunciation. Transcripts, timestamps and signal checks cannot establish naturalness or pronunciation; report that limitation when listening is unavailable. Correct the scene and re-export if the picture teaches a different operation. Follow the independent review requirement below before delivery.


## Independent review with high compute

Before delivering a video, spawn a fresh review agent separate from the agent that wrote or rendered it. Explicitly select a capable reasoning model with a high compute setting: prefer `gpt-6.3-astra` with `xhigh` reasoning effort when available, or the most capable available equivalent with high or greater reasoning effort. Check the host's supported model and effort options; do not assume that inheriting an unspecified default satisfies this requirement. When an explicit override requires an isolated context, use that mode and supply the review brief directly.

Give the reviewer the final encoded export, source code, expected execution trace, narration script/timings, and current user preferences. Have it inspect teaching clarity and repetition, algorithm and code correctness, object identities, intermediate animation frames, arrow geometry, code-to-diagram callbacks, boundary cases, and speech/visual synchronization. It must inspect the delivered file rather than approve only a storyboard or source renderer.

Include the learner's specific misconception in the review brief. Have the reviewer check the code-presentation reference against actual moving frames: definition braces, indentation, highlight ownership, skipped branches, reads versus writes, and the transition from preview to execution. Correct output and valid source code do not by themselves establish that the animation teaches the right sequence.

Fix actionable findings and have the reviewer recheck affected states in the corrected encoded export before presenting it. Save a review report with the actual model and requested reasoning effort, artifact/version reviewed, evidence timestamps, findings, fixes, and any remaining limitations. Record only settings that were actually selected or confirmed; a written preference is not evidence that a model ran. Report visual and technical checks separately from subjective listening assessment. If a high-compute independent reviewer or audio perception is unavailable, disclose the specific unmet check and do not claim that it passed.
