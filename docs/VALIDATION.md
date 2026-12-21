# How version 1.0.0 was validated

The claims on the front page are tested, and the protocol matters more than the
scores — so it comes first.

## The protocol

- **First-valid only.** The first output that satisfies the brief is the one
  scored. A better second attempt is not evidence.
- **Zero re-rolls.** No regenerating until something good appears.
- **Fresh isolated sessions.** Every benchmark case runs with no knowledge of
  the other cases or their outputs; only pages of one issue share context, and
  only with each other.
- **Negative control.** A plain "use this photograph in a clean editorial
  layout" request must *not* trigger source abstraction, torn paper, or
  collage. A capability that always fires is not a capability.
- **Blind review before labels.** Outputs are assessed before being identified.
- **Comparison sheets are assembled outside the renderer** — a renderer that
  knows its work will be compared has a reason to differentiate, which would
  invalidate the anti-convergence result.

Anything that fails a blocker fails the gate regardless of its score.

## What passed

**Editorial baseline.** Multilingual FAST / DIRECTED / STUDIO behaviour, LOCK
enforcement, surface adaptation, deterministic production and cross-case
independence: mean `4.86 / 5` (maintainer-scored), zero blockers, 35 checksummed artifacts.

**Anchored Abstraction coverage.** The source-preserving operator across a
person, a crowd and a product with commercial fidelity obligations, in two
material languages each, on two renderers — 6/6, negative control inert. The
face case is the strictest: identity, gaze and true skin colour must survive
intact, and did on visual review.

**Clean install.** `SKILL.md` pasted alone into fresh sessions — no other file
supplied — leads with the found idea rather than styling, protects exact copy
unprompted, and respects LOCK dimension by dimension.

| Evidence | Location |
|---|---|
| Baseline renderer report | [`RENDERER-RESULTS-v1.0.0-final-gate.md`](RENDERER-RESULTS-v1.0.0-final-gate.md) |
| Anchored Abstraction report | [`RENDERER-RESULTS-v0.5-anchored-abstraction-final.md`](RENDERER-RESULTS-v0.5-anchored-abstraction-final.md) |
| Gate specification | [`../eval/manifest.yaml`](../eval/manifest.yaml) |
| Benchmark briefs | [`../examples/renderer-prompts/`](../examples/renderer-prompts/) |
| Artifact checksums | `../artifacts/renderer-run-20260808-openai-imagegen-wm1/checksums.sha256` |

## Honest limits

- Scoring was performed by the maintainer, not an independent panel.
- The 1.0.0 coverage and showcase sources (the person, crowd and product
  cases, and the noodle, dog, temple and concert pages) are generated
  photorealistic images, not camera photos. They were chosen so that no real
  person's likeness was altered, but they are cleaner than a phone photo.
  Since December 2026 the front page uses Eric Weng's own phone photos instead
  (eight sources, seven pages, all first-valid; see
  [`images/real/v2/RECORD.md`](images/real/v2/RECORD.md)). Those pages were
  reviewed by eye, not scored against this gate.
- Visual review is not pixel identity. The renderer redraws the subject even
  when asked to keep it; [`PIXEL-TRUE.md`](PIXEL-TRUE.md) measures that and
  puts the photo's pixels back where it matters.
- Two renderers have been tested. Behaviour on others is unknown.
