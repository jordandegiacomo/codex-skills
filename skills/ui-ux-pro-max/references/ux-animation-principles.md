# Twenty UX and animation principles

Source: [Charles Liu (@charles.unemployed), “20 Principles of UX & Animation”](https://www.instagram.com/reel/DfphRvFBx54/), published November 12, 2026.

Evidence: the public Reel was retrieved, its full visual sequence sampled and
inspected, and all twenty names cross-checked with the creator's post caption.
The video is approximately 31.5 seconds. No separate audio transcription was used.
The source link is the public provenance reference; no local retrieval cache
is required to use this skill.

The creator credits Raphael Salaja's userinterface.wiki, Disney's *The Illusion
of Life*, Jon Yablonski's *Laws of UX*, and Emil Kowalski for frequency of use.
Those are the Reel's credits, not claims that their original materials were
independently reviewed here. The implementation guidance below is our adaptation,
not a verbatim transcript or a claim of scientific validation of every slogan.

## Apply selectively

Use these principles when designing or reviewing interaction, feedback, motion,
information hierarchy and touch targets across web, native and desktop interfaces.
They complement the skill's existing UX and platform guidance. Accessibility,
source honesty, direct manipulation and the user's established product choices
remain controlling. A static, immediate response can be the right design.

| # | Principle from the Reel | Practical design decision |
| --- | --- | --- |
| 1 | Squash & stretch | A small deformation can communicate impact or material. Apply it to decorative backing or a nonessential icon; keep text, images and hit targets stable and readable. |
| 2 | Anticipation wind-up | A brief preparatory motion can explain a meaningful transition. Do not delay a frequent action or make a drag wait before following the finger. |
| 3 | Staging the focus | Establish one primary focal point per state. Coordinate hierarchy, contrast and timing so simultaneous effects do not compete with the user's task. |
| 4 | Pose to pose | Define meaningful start, intermediate and end states; let the animation system interpolate. Preserve continuity if the animation is interrupted or reversed. |
| 5 | Follow through | Allow subordinate material to settle after its parent where appropriate. Keep the final position unambiguous; avoid prolonged wobble or moving the next action away from the pointer. |
| 6 | Slow in & slow out | Shape acceleration and deceleration to fit the action. Use easing or springs for transitions; use direct tracking during a drag and linear motion for continuous/progress indicators when that is clearer. |
| 7 | Moving in arcs | A curved path can clarify where an object goes, such as a save moving toward its destination. Retain straight paths for spatial navigation, scrolling and direct manipulation when they are more predictable. |
| 8 | Secondary action | A subtle supporting effect can reinforce the main event. Keep it subordinate and optional; it must not obscure content or prolong the interaction. |
| 9 | Snappy timing | Favor short durations for small feedback. The Reel's sub-300-ms advice is a starting heuristic, not a universal cap; scale travel, interaction and platform timing, and never add artificial waiting. |
| 10 | Exaggerated feedback | Make an important outcome perceptible with restrained emphasis. Preserve clear text/icon states; avoid repeated shaking, flashing, or motion as the only way to convey an error. |
| 11 | Solid drawing in 3D | Coherent depth, occlusion and perspective can explain layers. Use sparingly; flat UI is valid, and shadows/depth must not replace readable boundaries or add unnecessary rendering cost. |
| 12 | Overall appeal | Review the whole sequence: geometry, spacing, imagery, typography, materials, state transitions and recovery. One polished animation does not compensate for a confusing or broken flow. |
| 13 | Fitts's law | Make important targets easy to reach and acquire. Consider physical size, distance and thumb/pointer use; do not make less frequent destructive actions accidentally prominent. |
| 14 | Bigger hit areas | Extend an icon's interaction area beyond its visible glyph when needed. Preserve separation, avoid overlapping targets, and keep focus and semantic bounds understandable. |
| 15 | Hick's law | Reduce irrelevant simultaneous choices, group related decisions and reveal detail when useful. Do not hide essential choices merely to reduce the visible count. |
| 16 | Miller's law | Chunk information and externalize memory demands. The Reel's “about seven” shorthand is not a fixed menu limit or working-memory guarantee; choose groups based on task and comprehension. |
| 17 | Doherty threshold | Acknowledge input promptly so the user sees cause and effect. The Reel's approximately 400-ms threshold is a responsiveness heuristic, not a backend deadline or permission to claim success early. |
| 18 | Postel's law | Accept harmless formatting variations and normalize clearly. Keep security, ownership, source identity and schema validation strict; ask about ambiguous input rather than silently guessing. |
| 19 | Jakob's law | Prefer familiar platform conventions for navigation, sharing, controls and dismissal. Introduce a new pattern only when its benefit outweighs the learning cost. |
| 20 | Frequency of use | Reduce decorative motion and delay as interactions become more frequent. Keep useful press/selection/progress feedback and continuity; avoid replaying onboarding-style entrances during ordinary use. |

## Use in implementation and review

Before implementing a transition, identify the user action, information it conveys,
frequency of use and final state. Choose the few principles that help that action;
do not try to demonstrate all twenty in every component. Reuse existing product
motion tokens and platform primitives where they fit.

Verify the rendered flow, not just CSS/native properties: entry, interruption,
reversal, exit and repeated use; loading, success and failure; keyboard, pointer
and touch; larger text; and Reduce Motion. Preserve focus and screen-reader
announcements without announcing every decorative frame. Prefer transform/opacity
for animated visuals when possible; avoid layout shifts and unexpected scrolling.

Use immediate or reduced-motion alternatives that retain meaning. Do not apply
curves, bounce, squash, depth or anticipation to user-controlled motion simply
because they appear in this list. For content-library interfaces, meaningful content remains rigid while
appropriate backing material may respond elastically; saves distinguish receipt,
background processing, completed extraction and review-required states.
