# Saved code explainer defaults

These are Jordan’s selected defaults for future code explainer videos, confirmed 2026-12-28. A current request overrides them. They apply to this format rather than other video projects.

## Narration

- Provider: Sound speech generation, using its available voice catalog/tool.
- Selection: **Voice B**.
- Exact voice ID: `voice_vc_e73ffe29789c_b7d3cf6038ae478e9d3b73c3bb04b40f`.
- Delivery direction: Explain to a colleague. Casual, direct, matter-of-fact delivery with connected sentences, relaxed endings, and natural phrasing. Avoid exaggerated enunciation, a presenter performance, or a robotic cadence. No added music or effects unless requested.
- Reuse this approved voice without asking the user to cast it again. Confirm that the ID is still available before generation; if unavailable, explain the limitation and get a replacement sample approved rather than silently changing voices.
- Voice selection is user approval of the sample, not proof that agents have listened to subsequent audio. Keep pronunciation and naturalness claims tied to an actual listening review.

## Visual reference

**Reverse Linked List II in C++ | LeetCode92**, the first video made with this skill and uploaded to Tech With Jordan:
https://www.youtube.com/watch?v=xZ-FouLr2F0

Use the actual video as the default visual reference. Previously inspected features:

- Very dark navy board; thin white/teal rectangular objects and cyan links; restrained amber accents.
- Comic Neue handwritten headings, with monospaced code and object labels.
- Stable horizontal working diagram with pointers and arrowheads anchored to object boundaries.
- Short code blocks above the diagram, with the executing line highlighted.
- Short smooth transitions, dimmed relinks/crossfades, and explicit REPLAY/FLASHBACK cues. Recompute attached geometry during movement and preserve object identities.

Adapt motion to the algorithm. For an array that remains fixed, move the index marker or a copied stack token rather than rearranging the input cells. Do not infer elaborate motion from a static reference frame.

Preserve the updated presentation choices even where the reference differs: show the whole question and read it with section highlights; omit the reference’s running bottom captions. Keep useful code, mathematical working and diagram labels. Pending values and final answers must be visually distinguishable, including zeros.

Independent review by a separate high-compute reasoning agent is required before delivery, using the model-selection and evidence requirements in SKILL.md. Check the actual encoded video, including intermediate animation frames, and preserve any limitations of the review.

## Code highlight preference

Confirmed 2026-12-30: use the original restrained yellowish highlight, with a dark warm amber band (approximately `#3a3429`), gold accent (`#ffd391`), and light or gold code text. Keep explanatory focus visible from the first code scene as well as during execution. Avoid bright cyan/yellow solid fills, dark-text flips, flashing badges and large chevrons; those were too jarring. Distinguish reference, preview, execution and waiting through subtle labels or context rather than requiring different highlight colors. Judge visibility and style in actual playback, not by maximizing a contrast metric.

## Follow-along code layout

Confirmed 2026-12-30: prefer the complete current function on one side and its working diagram on the other. Preserve the actual guard, returns, mutation and recursive calls rather than replacing them with summary comments. Use the space for readable code and meaningful execution state; remove low-value explanatory blocks such as a standalone character-one-to-zero label when the assignment and diagram already show that change. The accepted 1280 × 720 preview fit complete functions at 24 px monospaced text with wrapped arguments and four-space indentation. Treat that as a reference, not a requirement to squeeze an arbitrarily long function onto one screen.
