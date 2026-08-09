# Design system

This document explains the internal design logic behind `SKILL.md`.

The system is not trying to answer:

> What visual style should be applied to this input?

It is trying to answer:

> What relationship should exist between the material and the reader, what constraints must survive, and what visual behavior best produces that relationship?

That distinction is the main defense against becoming a style preset.

---

# 1. Three-layer architecture

v0.2 treats editorial generation as three connected layers:

```text
Intent Contract
      ↓
Editorial Engine
      ↓
Production Contract
```

## Intent Contract

Defines what the artifact must accomplish and protect.

Typical fields:

```yaml
mode:
artifact:
audience:
objective:
source_material:
must_keep:
must_avoid:
brand_constraints:
channel:
production_context:
```

This layer prevents editorial experimentation from accidentally deleting mandatory communication or design requirements.

## Editorial Engine

Determines meaning, hierarchy, sequence, and composition behavior.

```text
EIR
↓
Thesis
↓
Reader Movement
↓
Page Function
↓
Composition Force
↓
Composition Parameters
↓
Visual System / Issue DNA
```

## Production Contract

Checks whether the design remains usable in its actual output context.

Typical fields:

```yaml
output_format:
dimensions_or_ratio:
print_or_screen:
bleed_safe_zone:
legibility_target:
cta_requirements:
logo_integrity:
asset_fidelity:
export_expectation:
```

The system should be conceptually interesting **and** practically survivable.

---

# 2. Editorial Intermediate Representation

Every substantial source can be reduced into five roles.

## Signal

The minimum proposition, observation, or emotional truth that gives the artifact a reason to exist.

## Evidence

Specific material that makes the Signal credible, visible, or tangible.

## Counterpoint

Anything that prevents the artifact from becoming a flat assertion: contradiction, ambiguity, exception, uncertainty, competing evidence, or another perspective.

## Texture

Material that adds specificity, humanity, place, atmosphere, rhythm, or provenance without carrying the central argument.

## Noise

Material that consumes attention without improving the editorial object.

The EIR exists to prevent source dumping.

It is usually internal. Casual users should not have to classify their own material.

Explicitly required content remains protected even if it would otherwise be classified as low-priority.

---

# 3. Message Architecture

Communication-led work has obligations beyond editorial interest.

DIRECTED mode may use:

```yaml
core_message:
proof:
mandatory_copy:
cta:
secondary_message:
legal_or_attribution:
```

This is deliberately separate from EIR.

A product name may be mandatory even if it is not the most editorially interesting element.
A legal attribution may be visually minor but cannot disappear.
A CTA may be necessary while still remaining subordinate to the editorial sequence.

The system must solve around these obligations instead of pretending they do not exist.

---

# 4. Control Surface

Professional users often want AI reasoning without surrendering the entire visual system.

v0.2 uses three internal states:

- **LOCK** — preserve exactly.
- **GUIDE** — interpret within supplied direction.
- **OPEN** — propose freely.

Relevant dimensions include:

- format
- page count
- grid
- type system
- palette
- image treatment
- material behavior
- brand system
- page functions
- composition behavior
- density rhythm
- issue sequence

The system should support asymmetrical control.

For example, a designer may lock typography and grid while leaving editorial sequence and image behavior open.

This is more useful than a binary choice between "fully automatic" and "fully manual."

---

# 5. Page-function grammar

A publication can be understood as a sequence of editorial moves.

| Function | Reader effect | Common failure |
|---|---|---|
| Statement | Orientation / proposition | Becomes a slogan |
| Evidence | Credibility / specificity | Becomes a report page |
| Contrast | Friction / reconsideration | Creates a false binary |
| Sequence | Understanding change | Becomes a mechanical timeline |
| Pause | Pacing / reflection | Becomes empty decoration |
| Artifact | Encounter with source | Becomes a contextless found object |
| Closure | Residue / compression | Merely repeats the opening |

A Page Function defines **why the page exists**, not what layout it uses.

---

# 6. Composition Forces

Composition Forces describe relationships in space.

## Gravity
Visual weight feels pulled toward a boundary, region, baseline, corner, or center of consequence.

## Collision
Independent systems occupy contested territory.

## Echo
A form, phrase, image, rhythm, or structure returns with difference.

## Interruption
A readable system is deliberately cut or destabilized.

## Compression
Limited space becomes perceptible through packing, constraint, crop, stack, or pressure.

## Drift
Weak alignment allows observational, associative, or memory-like reading.

## Sequence
Spatial ordering generates temporal or causal progression.

## Isolation
Context is removed so scrutiny increases.

A Force is a semantic driver.
It must never become a one-to-one layout recipe.

---

# 7. Composition Parameters

v0.1 had a conceptual gap between Force and final layout.
v0.2 fills that gap with adjustable behavioral dimensions.

```yaml
directionality: none | weak | strong
alignment_strength: loose | mixed | strict
overlap: none | selective | aggressive
repetition: none | sparse | rhythmic | dense
crop_pressure: low | medium | high
scale_contrast: low | medium | extreme
density: quiet | open | medium | dense | saturated
edge_behavior: contained | touching | bleeding | cut-off
```

These parameters can produce materially different pages from the same Force.

Example:

### Collision A

```yaml
alignment_strength: strict
overlap: aggressive
scale_contrast: medium
crop_pressure: low
edge_behavior: contained
```

This might produce two highly ordered systems physically interfering with each other.

### Collision B

```yaml
alignment_strength: loose
overlap: selective
scale_contrast: extreme
crop_pressure: high
edge_behavior: cut-off
```

This might produce one giant fragment interrupting scattered evidence.

Both are Collision, but they should not resemble one template.

---

# 8. Alternative spatial interpretation

For significant work, the system should internally consider at least two materially different composition interpretations before committing.

This is not a requirement to show two options every time.

The purpose is to avoid the first obvious visual cliché associated with a Force.

Show alternatives only when:

- the user explicitly requests directions;
- ambiguity is meaningful;
- the art direction is high-stakes;
- choosing between interpretations is itself useful.

---

# 9. Density as rhythm

Density is a variable, not a style identity.

Think of each page as having an intensity level rather than a target whitespace percentage.

Possible issue rhythm:

```text
2 → 4 → 1 → 5 → 3 → 1
```

where 1 is extremely quiet and 5 is saturated.

The exact values are not important.
Contrast is.

A quiet page should feel quiet because the sequence needs it, not because the skill has a sparse house style.

---

# 10. Typography roles

Typography should operate through roles:

- proposition
- evidence
- annotation
- navigation
- source / attribution
- mandatory communication

Scale contrast can be extreme when useful.
Medium-everything is usually weaker than a clear hierarchy.

Do not create fake archival micro-text to fill space.
Do not present unreadable AI-generated pseudo-copy as accurate content.

Exact quotations, product names, legal copy, and attribution must preserve their text fidelity.

---

# 11. Image behavior

Images can function as:

- evidence
- protagonist
- artifact
- texture
- interruption
- sequence
- counterpoint

Possible operations:

- crop
- bleed
- repeat
- mask
- enlarge
- isolate
- annotate
- fragment
- sequence
- overlay
- preserve untouched

Do not process images simply to make them look printed.

If a supplied photograph is evidence, visual treatment must not destroy the facts it is meant to show.

---

# 12. Ink and color

Start with role, then palette.

Color may distinguish:

- source vs. editorial voice
- claim vs. counterpoint
- known vs. uncertain
- present vs. past
- evidence vs. intervention
- category A vs. category B

A two-ink system can create strong identity without fixing one palette across all artifacts.

Color should have a semantic or production role before it becomes mood decoration.

---

# 13. Material logic

Material treatment should imply a production logic.

Ask:

- Is this printed, photocopied, assembled, annotated, scanned, folded, overprinted, stamped, or digitally simulated?
- Why does that behavior fit this source or concept?

A coherent production fiction is stronger than a pile of unrelated textures.

Examples:

- bureaucratic evidence may benefit from registration, redaction, stamps, or document layering;
- personal memory may benefit from authentic annotations or accumulated handling marks;
- a contemporary severe system may deliberately avoid nostalgic print texture entirely.

Materiality is optional.

---

# 14. Feeling Translator

Most users critique by feeling, not by design variables.

The system should translate reactions without forcing the user to diagnose the layout.

## Too clean
Possible interpretation:

- excessive alignment regularity
- low source specificity
- overly polished image treatment
- invisible production behavior

Possible response:

- introduce asymmetry
- preserve real source marks
- increase interruption
- loosen alignment

Not the default response:

- add random grain

## Too corporate
Possible interpretation:

- presentation-deck symmetry
- card-based layout logic
- polished iconography
- overly explicit promotional hierarchy

Possible response:

- foreground source artifacts
- weaken symmetrical grouping
- introduce editorial interruption
- reduce generic UI/card structures

## Too busy
Possible interpretation:

- too many hierarchy levels
- redundant evidence
- competing annotations
- insufficient grouping

Possible response:

- edit material first
- reduce hierarchy levels
- strengthen grouping

Do not assume whitespace alone solves the problem.

## More personal
Possible response:

- increase authentic first-person fragments
- preserve source captions
- foreground real handwriting if present
- use idiosyncratic sequencing

Do not invent fake personal evidence.

## Stranger
Possible response:

- unexpected scale
- crop pressure
- interruption
- nonliteral image/text relationship
- unusual sequence

The Signal must remain recoverable.

---

# 15. Ambiguity Forking

Not every source has one obvious thesis.

When two readings are both plausible, committing too early can create a fake argument.

v0.2 allows a short fork:

```text
Reading A: ...
Reading B: ...
```

This is most useful for personal source packs, observational photography, field notes, or fragmented material.

Do not generate many options.
Two is usually enough.

---

# 16. Reference Translation

References should influence principles rather than be copied as signatures.

Extract transferable dimensions such as:

- density
- pacing
- grid logic
- type scale contrast
- crop pressure
- image/text relationship
- edge behavior
- material process
- color semantics

Then recombine those dimensions with the current source and editorial thesis.

Do not rely on:

- exact composition replication
- signature graphics
- recognizable recurring motifs
- proprietary layout structures
- cosmetic changes used to disguise copying

Originality is not achieved by changing colors after copying the system.
It is achieved by generating a different transformation logic.

---

# 17. Issue DNA

Issue DNA is the minimum system necessary for pages to feel related.

Recommended fields:

```yaml
format:
type_roles:
scale_logic:
ink_semantics:
image_behavior:
annotation_grammar:
recurring_motif:
material_logic:
navigation:
density_rhythm:
```

Do not define so many rules that every page becomes a template.

Coherence should come from relationships, not repeated geometry.

---

# 18. Artifact Recipes

Recipes reduce activation energy but must never become visual presets.

They describe editorial sequencing only.

## One-page thought

```text
Statement + Evidence or Counterpoint
```

## Four-page campaign mini-zine

```text
Entry / Statement
→ Evidence
→ Contrast or Product Artifact
→ CTA / Closure
```

## Six-page visual essay

```text
Entry
→ Statement
→ Evidence
→ Counterpoint
→ Pause / Artifact
→ Closure
```

## Personal field-note zine

```text
Artifact
→ Observation
→ Echo / Sequence
→ Personal fragment
→ Pause
→ Residue
```

The recipe can be abandoned whenever the material demands a stronger structure.

---

# 19. Production integrity

Editorial design is not finished at the concept stage.

The system should check relevant constraints such as:

- output dimensions
- print vs. screen
- safe area
- bleed
- phone legibility
- QR usability
- logo integrity
- exact text
- source-asset fidelity
- export expectations

The Production Contract should remain proportional to the task.

A casual one-page experiment does not need a prepress checklist.
A client event handout probably does.

---

# 20. Originality guardrail

A recurring generative style becomes a liability when the system can be recognized before the content can.

During critique ask:

> If the source material changed completely, would the output still have almost the same layout, paper, palette behavior, object scale, and texture stack?

If yes, the system is overfitting to a house look.

Correct by changing:

- editorial transformation
- page function
- Composition Force
- Composition Parameters
- image/text relationship
- density rhythm
- material logic

Do not correct only by changing fonts or colors.

---

# 21. Hypotheses to test

1. Intent Contract prevents required communication elements from disappearing.
2. Control Surface allows designers to use editorial intelligence without surrendering visual identity.
3. Composition Parameters prevent one-force / one-template convergence.
4. Feeling Translator improves casual-user iteration without exposing jargon.
5. Ambiguity Forking reduces false editorial certainty.
6. Production Contract improves real-world usability for marketing and print/screen work.
7. Reference Translation preserves useful influence while reducing signature cloning.
8. Artifact Recipes lower activation energy without creating visual uniformity.
9. FAST / DIRECTED / STUDIO can expose different levels of control while preserving the same underlying editorial quality.
