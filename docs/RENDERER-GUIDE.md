# Editorial Zine Composer — Renderer Guide

The core skill is renderer-agnostic. Renderer-specific behavior belongs here rather than inside the editorial ontology.

## General rule

Treat rendering as the final translation layer, not the place where editorial decisions are invented from scratch.

Recommended sequence:

```text
Editorial thesis
→ page / spread function
→ reader movement
→ composition behavior
→ typography strategy
→ material logic
→ surface / production constraints
→ rendering brief
```

## Image-generation renderers

Best for:

- visual exploration;
- composition concepts;
- material atmosphere;
- illustrative imagery;
- collage fields;
- rapid alternative directions.

Weak at:

- exact body text;
- legal copy;
- accurate QR codes;
- logo fidelity;
- precise page-to-page identity consistency;
- deterministic multi-page imposition.

### Recommended prompt structure

Keep prompts visual and production-relevant:

1. artifact / surface
2. editorial job
3. reader movement
4. composition behavior
5. dominant hierarchy
6. typography behavior — not fake exact copy
7. source-image behavior
8. palette / ink logic
9. material / reproduction process
10. allowed imperfections
11. hard constraints and exclusions

Do not paste the entire internal framework into an image prompt.

## Style-prior risk

Image models often have learned shortcuts for words such as `zine`, `editorial`, `risograph`, `punk`, `brutalist`, or `indie`.

Possible attractors include:

- warm paper;
- black type + one muted accent;
- torn collage;
- tiny captions;
- halftone / scan artifacts;
- oversized display type;
- familiar poster geometries.

Use Material Realism Gate, Habit Check, and Convergence Memory to challenge these defaults when unsupported.

If the source is screen-native and no analog process is implied, prefer neutral-first material inference.

## Context isolation: production continuity vs. evaluation independence

Not every render should be isolated.

### Share state when continuity is intentional

For one publication, campaign, or designer-owned system, carry relevant state forward:

- Issue DNA;
- Spread State;
- brand constraints;
- Variation Budget;
- LOCK / GUIDE dimensions;
- protected assets.

This is intentional continuity.

### Isolate state when evaluating unrelated outputs

For anti-template regression, unrelated cases must run in **fresh renderer contexts** unless the API is demonstrably stateless.

Do not ask one renderer prompt to:

> create six visually different showcase examples in one coherent gallery

That instruction itself encourages a unifying art direction and makes the anti-template result methodologically invalid.

Valid release evaluation is:

```text
fresh context → case A
fresh context → case B
fresh context → case C
...
finished independent artifacts
→ deterministic contact-sheet assembly
→ blind convergence review
```

The current release fixtures are in [`../examples/renderer-prompts/`](../examples/renderer-prompts); their README states the execution rules, the most important being that every case runs in a fresh context that cannot see the others.

If the host automatically injects the full conversation or benchmark context into every image request and cannot disable it, mark the anti-template run **INVALID** rather than PASS or FAIL.

## Source-image fidelity

When photographs or documents are evidence, tell the renderer they are protected source material.

Do not let an image model replace a source photograph with a lookalike merely because it produces a cleaner composition.

When fidelity is essential, compose the source asset deterministically after generating the surrounding visual field.

## Exact typography workflow

Recommended production pattern:

```text
1. Generate visual field / composition reference
2. Rebuild or overlay text deterministically
3. Insert protected assets
4. Add production marks if required
5. Verify exact copy and legibility
```

This is not a fallback. It is the preferred workflow for professional output.

## Multi-page work

Do not assume a renderer will remember prior pages.

For each spread, provide the relevant state:

```yaml
spread_role:
current_density:
used_peak_behaviors:
active_motifs:
unresolved_threads:
scale_history:
cross_gutter_goal:
next_spread_obligation:
```

After each output, update the state before continuing.

## Batch generation

When generating several outputs that intentionally belong to one campaign or issue, use Convergence Memory together with the Variation Budget.

Repeated choices are acceptable when justified. Repeated choices should be challenged when their only explanation is renderer habit.

Do not solve convergence with random style roulette.

For **unrelated anti-template evaluation cases**, do not use one shared generative batch context. Follow the isolation protocol above.

## Surface adaptation

A renderer should receive a new brief when the surface changes.

Do not reuse the print prompt and merely change the aspect ratio for mobile.

### Mobile carousel

Prioritize:

- one-frame comprehension;
- thumb-scale hierarchy;
- progressive reveal;
- readable copy length;
- crop continuity;
- CTA clarity.

### Print spread

Can use:

- simultaneous reading;
- cross-gutter comparison;
- persistent navigation;
- smaller supporting text;
- fold / binding behavior;
- longer visual dwell time.

### Social single

Prioritize one immediate editorial move. It should not behave like a compressed multi-page spread.

## Renderer evaluation checklist

Before accepting a rendered output ask:

- Did the renderer preserve the editorial job?
- Did it introduce a house-style prior that was not requested?
- Is important text fake or unreadable?
- Did it replace protected imagery?
- Did it turn material effects into decoration?
- Is the composition different for a real reason?
- If this is part of an issue, does it respect current Spread State?
- If this is an anti-template benchmark, was execution genuinely isolated?

Machine-readable release criteria live in [`../eval/manifest.yaml`](../eval/manifest.yaml). Human scoring guidance lives in [`../eval/SCORING.md`](../eval/SCORING.md).

If the renderer fails, adjust the rendering brief or move the failing element to a deterministic layer. Do not rewrite the editorial ontology to compensate for one renderer's limitation.