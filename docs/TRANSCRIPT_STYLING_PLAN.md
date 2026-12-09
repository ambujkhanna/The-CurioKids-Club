# Kinetic transcript styling — The CurioKids Club

Status: implementation planned; no renderer behaviour changed in this PR.

## Goal
Make on-screen dialogue and educational text more engaging and easier for children to follow, inspired by the supplied reference: varied but consistent typography, clear keyword highlights, and simple timed reveals.

## Visual direction
- Preserve the established CurioKids look: Leo, Mia and Dad remain in the existing 2D character style.
- Use a friendly, rounded, highly legible primary font. Reserve a contrasting weight or restrained display face for headings and key words.
- Highlight one or two learning words per line with the CurioKids accent palette and a soft underline, marker stroke, or rounded highlight.
- Reveal emphasis in sync with existing word timings; avoid highlighting every word or creating a distracting karaoke effect.
- Keep dialogue text away from faces, educational boards, captions, and CTA/end-card areas.
- Use consistent speaker treatments while ensuring the learning keyword remains the strongest visual cue.

## Proposed episode data
Support optional line-level fields without changing existing scripts:
```json
{
  "text_style": "discovery",
  "highlight": ["germinate", "roots"],
  "emphasis": "roots"
}
```
The renderer should choose conservative topic-aware keywords when explicit hints are absent. Explicit hints take precedence. Unknown styles or unmatched words must safely use the default style.

## Behaviour
1. Segment each dialogue line using existing word timing data.
2. Select a small number of learning keywords (explicit hints first; otherwise topic-aware selection).
3. Render the sentence in readable phrase groups, with a distinct visual treatment for the selected words.
4. Animate only the highlighted phrase/word at its spoken timestamp while keeping the complete sentence readable.
5. Preserve board animations and educational scene timing; transcript styling supplements rather than replaces the teaching visual.

## Accessibility and child-friendly constraints
- Maintain high contrast, phone-readable text, and simple language.
- Never rely on colour alone: pair it with weight, underline, or a subtle background shape.
- Avoid flashing, rapid word-by-word motion, excessive all-caps, or dense multi-line blocks.
- Clamp and wrap long text; never crop dialogue or cover faces.

## Acceptance criteria
- Existing episodes render unchanged when no styling metadata is present.
- CurioKids scripts can opt into style and keyword hints without breaking older episode formats.
- Highlights align with actual word timings and never carry over to the wrong speaker.
- At least three distinct but brand-consistent dialogue treatments are demonstrated.
- Automated tests cover parsing, fallback, missing keywords, long phrases, and timing alignment.
- Review portrait MP4 frames at the opening, middle, and CTA before merging.

## Implementation boundary
Do not alter TTS, script dialogue, YouTube caption tracks, publishing cadence, or upload behaviour. Keep this feature limited to on-screen dialogue/text rendering.
