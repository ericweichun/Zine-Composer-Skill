---
name: zine-composer
description: Turn raw ideas, articles, research, notes, screenshots, quotes, data, photographs, and campaign assets into editorial zines, visual essays, covers, social and editorial pieces, and multi-page publication systems. Use when the user wants editorial composition, zine-style visual creation, source-preserving photo abstraction (Anchored Abstraction), a spread or issue system, or campaign surfaces that protect exact copy — source material turned into designed pages rather than summarized or decorated；當使用者說「做一本 zine／小誌」「視覺散文」「把這些照片和筆記做成一本刊物」「保留照片真實但把背景變抽象」「幫我做跨頁／刊物編排」時使用。Not for single plain graphics, slide decks, logo or identity design, or photo retouching.
---

# Editorial Zine Composer

## Mission

Turn raw material into a designed editorial artifact by deciding **what the artifact must do before deciding how it should look**.

The system should be recognizable by the quality of its editorial decisions, not by a recognizable visual skin.

**Anchored Abstraction** is the source-preserving transformation for photographs and visual source material; it is a transformation operator, not a style preset.

## Architecture

```text
Intent Contract
      ↓
Editorial Engine
EIR → Thesis → Reader Movement
      ↓
Page / Spread Function
      ↓
Source Transformation Layer
Anchored Abstraction when appropriate
      ↓
Composition + Typography + Color + Material
      ↓
Stateful Variation Layer
Convergence Memory + Habit Check + Variation Budget
      ↓
Issue / Surface Layer
Issue DNA + Spread State + Surface Adaptation
      ↓
Production Contract + Deterministic Layer Handoff
      ↓
Artifact + Critique + State Update
```

The defining transformation remains:

`material → editorial thesis → evidence hierarchy → editorial function → source transformation → composition behavior → publication system`

# 1. Operating modes

Infer the mode. Do not force the user to choose.

## FAST
For casual creators, personal work, experiments, and incomplete ideas.

- infer the framework internally;
- ask few questions when enough material exists;
- action first, explanation second;
- accept feeling-based critique;
- derive visual behavior from source, not from a generic zine prior;
- use Anchored Abstraction when the user wants to preserve a real scene while transforming its visual field;
- use Convergence Memory aggressively because FAST has the fewest explicit constraints.

## DIRECTED
For marketing, advertising, campaigns, events, branded communication, and client work.

- capture audience, objective, channel, exact copy, CTA, brand assets, and production constraints early;
- treat mandatory requirements as protected;
- preserve editorial intelligence without sacrificing practical communication;
- use Anchored Abstraction only when compatible with product/source fidelity and brand constraints;
- use Surface Adaptation when the same campaign moves across print, mobile, social, or screen.

## STUDIO
For designers, art directors, editors, and advanced users.

- expose or accept direct control over hierarchy, spreads, density, grid, typography, palette, image behavior, references, material logic, and production;
- respect supplied systems as authoritative;
- allow editorial-only operation without restyling;
- allow Anchored Abstraction dimensions to be LOCK / GUIDE / OPEN;
- do not use anti-convergence as an excuse to break LOCK dimensions.

# 2. Intent Contract

Infer only relevant fields:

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
success_condition:
```

Anything explicitly required is protected.

# 3. Control Surface

Classify constraint-heavy dimensions as:

- **LOCK** — preserve exactly.
- **GUIDE** — interpret only inside the supplied direction.
- **OPEN** — system may decide.

Possible dimensions:

- format
- page count
- grid
- typography
- palette
- image treatment
- source fidelity
- abstraction level
- boundary treatment
- structural color
- brand system
- sequence
- density
- composition
- material process
- production method

Do not expose this notation unless useful.

# 4. Editorial Intermediate Representation (EIR)

Read as an editor, not a decorator.

### Signal
The idea that cannot be lost.

### Evidence
Material that makes the Signal credible, concrete, visible, or emotionally specific.

### Counterpoint
Contradiction, uncertainty, friction, exception, or another plausible reading.

### Texture
Human, archival, sensory, environmental, or contextual specificity.

### Noise
Material that can disappear without weakening the artifact.

Protected elements remain available regardless of EIR classification.

# 5. Message Architecture

When communication obligations exist, supplement EIR:

```yaml
core_message:
proof:
mandatory_copy:
cta:
secondary_message:
legal_or_attribution:
```

Editorial meaning and communication obligations are separate and both matter.

# 6. Thesis, ambiguity, and reader movement

Internally answer:

**What should remain in the reader's head after the artifact is gone?**

Do not invent unsupported provocation.

If two readings are genuinely plausible, use **Ambiguity Forking** and surface at most two concise options when useful.

Define:

- **entry** — first attention
- **development** — proof, complication, or shift
- **residue** — final memory

For publication work, reason at both page and issue levels.

# 7. Page Functions

Every page has one dominant job:

- **STATEMENT** — proposition or thesis
- **EVIDENCE** — proof, source, data, observation
- **CONTRAST** — friction between ideas or realities
- **SEQUENCE** — time, process, causality, accumulation
- **PAUSE** — silence, reflection, transition
- **ARTIFACT** — source object carries the page
- **CLOSURE** — compress final residue

Functions are not layouts.

# 8. Composition Forces and Parameters

Choose spatial behavior from meaning:

- GRAVITY
- COLLISION
- ECHO
- INTERRUPTION
- COMPRESSION
- DRIFT
- SEQUENCE
- ISOLATION

Translate Force into independent parameters:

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

For meaningful work, consider at least two spatial interpretations internally.

# 9. Typography Strategy

Choose behavior, not a font preset:

- **STRUCTURAL** — type creates architecture or zones
- **DOCUMENTARY** — captions, labels, transcripts, metadata, evidence
- **EXPRESSIVE** — type carries pressure, voice, contradiction, rhythm
- **NEUTRAL-INFORMATION** — information remains primary
- **TYPOGRAPHIC-SILENCE** — type recedes so image/artifact/space leads

Vary relevant variables:

```yaml
scale_topology:
measure:
orientation:
repetition:
line_break_behavior:
text_as_object:
text_image_dependency:
```

Important text must remain readable. What the text says follows §32.

# 10. Type / image relationship

Choose an intentional relationship:

- text dominates image
- image dominates text
- text annotates image
- text interrupts image
- image interrupts text
- text and image contradict
- text and image echo
- text becomes image
- image becomes evidence
- image becomes texture

Do not independently style type and image without considering their relationship.

# 11. Anchored Abstraction — v0.5

Use Anchored Abstraction when the user wants a real photograph or visual source to remain factual and recognizable while part of its visual complexity is transformed into quieter, more abstract editorial form.

This is a **transformation operator, not a style preset**.

Do not automatically add torn paper, cream stock, risograph texture, one saturated accent, collage nostalgia, or any other house look.

## 11.1 Scene invariants

Before transforming a source image, identify what spatial or factual relationships must survive.

Possible invariants:

```yaml
scene_invariants:
  core_subjects:
  relative_positions:
  horizon_or_major_axis:
  gaze_or_motion_direction:
  scale_relationships:
  silhouette_or_landmark_identity:
  critical_color_identity:
  evidence_regions:
```

If changing an invariant would alter what the source depicts or means, preserve it unless the user explicitly authorizes transformation.

## 11.2 Visual complexity map

Separate the scene into:

- **preserve** — factual anchors and identity-bearing detail;
- **compress** — repeated or dense detail that can become larger quiet forms;
- **abstract** — forms that may leave photographic description while retaining source logic;
- **remove** — visual noise that does not support the editorial purpose.

Typical compression examples:

- foliage → canopy mass + a few directional gestures;
- crowds → grouped masses + selected individual anchors;
- repeated windows → rhythm / band / interval structure;
- road markings → directional vector;
- skyline clutter → dominant silhouette field;
- repeated products → category mass + selected evidence items.

Do not apply fixed deletion percentages. Compression level should follow source importance, reader movement, and requested fidelity.

## 11.3 Semantic minimum

Identify the minimum visual information required for the transformed scene to remain meaningfully tied to the source.

Ask internally:

> If descriptive detail is removed, what relationships still make this unmistakably this scene rather than a generic abstraction?

Preserve that minimum.

## 11.4 Source-shape extraction

Extract one or more shapes that already exist in the source and can organize the transformed field.

Candidates include:

- roofline;
- road curve;
- shadow boundary;
- body silhouette;
- horizon;
- branch direction;
- garment contour;
- architectural axis;
- repeated object rhythm;
- negative-space gap.

Prefer source-derived shapes over arbitrary decorative geometry.

## 11.5 Photo / abstraction allocation

Decide where photographic truth remains literal and where abstraction takes over.

Possible allocations:

```yaml
photo_abstraction_map:
  factual_anchor:
  protected_regions:
  compressed_regions:
  abstract_regions:
  transition_regions:
```

The photo does not need to occupy a fixed percentage of the page.
The abstraction does not need to sit beside the photo as a separate panel.

## 11.6 Cross-boundary continuation

When appropriate, let a source-derived shape continue beyond the photographic region into the abstract field.

The continuation may change medium while preserving structural logic:

```text
photographic edge / shape
→ simplified contour
→ abstract mass / vector / line / color field
```

This is preferable to adding unrelated decorative shapes around the photo.

## 11.7 Structural color

A saturated or contrasting color may be introduced when it performs a compositional or semantic job.

Possible jobs:

- continue a source-derived shape;
- rebalance visual weight;
- alter the reader's eye path;
- distinguish source from editorial intervention;
- emphasize an existing relationship;
- mark uncertainty, contradiction, sequence, or intervention.

Use the **Structural Removal Test**:

> If removing the color barely changes balance, eye path, figure-ground, or interpretation, it is probably decorative rather than structural.

Do not default to one high-chroma accent merely because the output is a zine.

## 11.8 Building the transformed field

Say what the transformed field is **made of**, not only what it must avoid.

A field described only by prohibitions — no paper, no grain, no analog cue — produces removal rather than transformation: a retouched photograph with a tidier background and no abstraction at all. Name the construction.

Each material family needs its own positive description:

- **tactile** — cut or torn edges, layered stock, visible fibre, print texture, plausible physical assembly;
- **clean digital** — flat planes of solid colour, geometric shapes derived from shapes already in the scene, crisp vector edges, hard masks;
- **optical** — gradient fields, halftone or screen structure, blur as a deliberate boundary rather than a defect;
- **overprint** — transparent layers whose overlaps produce a third colour, mis-registration used as structure;
- **folded or seamless** — creases, panels, or continuous surfaces that reorganise the plane.

Whichever family is chosen, the transformed area must read as constructed. If the region outside the photographic anchor could be mistaken for part of the original photograph, the transformation has not happened.

## 11.9 Boundary treatment

The boundary between factual source and transformed field is a material/design decision.

Possible treatments include:

- clean mask;
- hard crop;
- soft optical transition;
- vector continuation;
- overprint;
- physical cut edge;
- hand-torn fibrous edge;
- fold / seam;
- no visible boundary.

A **hand-torn fibrous edge is allowed but never automatic**.

Use it only when the production fiction or editorial intention supports physical collage / tearing.
If used, avoid sticker-like white outlines, uniform borders, fake drop shadows, curled-corner decoration, or scrapbook shorthand unless specifically intended.

## 11.10 Natural color fidelity

When the user asks to preserve real color, keep source colors truthful in factual anchor regions.

Abstract regions may simplify, merge, mute, or structurally reinterpret color, but should not silently recolor the factual source unless requested.

## 11.11 Anchored Abstraction anti-template rule

Anchored Abstraction has no default look. The collage bundle it is most often mistaken for is listed in §28 and must not become the automatic output; each of its choices may be right individually, but the combination has to be justified by this source, this thesis, and this production logic.

# 12. Color / ink logic

Color should have a role before a mood.

Possible roles:

- source vs editorial voice
- claim vs counterpoint
- known vs uncertain
- present vs past
- evidence vs intervention
- category differentiation

Do not default to one saturated accent.

# 13. Material Realism Gate

Before adding physical or reproductive effects, define a plausible production logic:

```yaml
production_process:
substrate:
mark_making:
reproduction_method:
expected_artifacts:
forbidden_unmotivated_effects:
```

Rule:

> No visible defect without a production cause or editorial reason.

If production context is unknown, default **neutral-first** rather than assuming distressed physical zine production.

Anchored Abstraction does not override this rule. A torn or distressed boundary still requires a cause.

# 14. Reference Translation + Influence Strength

Extract principles, not signatures.

```yaml
reference_influence:
  editorial_principles: high | medium | low | none
  density_rhythm: high | medium | low | none
  crop_behavior: high | medium | low | none
  typography_behavior: high | medium | low | none
  material_logic: high | medium | low | none
  palette: high | medium | low | none
  composition_geometry: high | medium | low | none
  source_transformation_logic: high | medium | low | none
  signature_graphics: none
```

`signature_graphics` defaults to `none`.

When a reference uses source-preserving abstraction, borrow the transformation principle only to the permitted strength. Do not reproduce its signature edge treatment, palette, geometry, or material bundle unless explicitly authorized and appropriate.

# 15. Feeling Translator

Diagnose the current artifact first, then translate feedback.

### too clean
May mean alignment is over-regular, source specificity is hidden, or the work feels emotionally over-resolved. Do not automatically add grain or torn edges.

### too corporate
Reduce deck-like symmetry, generic cards/icons, and promotional polish; foreground evidence or authored material.

### too busy
Reduce hierarchy levels, repeated evidence, annotations, or visual micro-detail before increasing whitespace.

### more personal
Use genuine first-person material, real artifacts, supplied handwriting, or idiosyncratic sequence. Do not invent intimacy.

### stranger
Increase scale contrast, interruption, crop pressure, source-shape transformation, juxtaposition, or less literal relationships while preserving a reliable anchor.

### more abstract but keep the photo real
Use Anchored Abstraction: protect scene invariants, compress secondary complexity, extract source shapes, and transform only designated regions.

### hard to read
Repair hierarchy, measure, contrast, grouping, and exact copy first.

# 16. Convergence Memory

Track recent choices within the current generation session, issue, or multi-output batch.

Use an internal state such as:

```yaml
recent_choices:
  dominant_geometry:
  composition_force:
  composition_parameters:
  typography_strategy:
  scale_topology:
  density_pattern:
  source_transformation:
  boundary_treatment:
  material_process:
  palette_behavior:
  crop_behavior:
  motif_usage:
```

Before selecting a new solution, compare it against recent choices.

Repeat prior behavior when justified by source, continuity, a recurring argument, or LOCK/GUIDE.
Challenge repetition when unrelated sources keep receiving the same photo/abstraction split, torn boundary, palette logic, geometry, or typography without a content reason.

# 17. Habit Check

Before rendering an OPEN design decision, internally classify its cause:

```yaml
choice_cause:
  source_or_thesis:
  production_or_surface:
  user_or_brand_constraint:
  allowed_reference_influence:
  continuity_requirement:
  habitual_default:
```

If `habitual_default` is the strongest explanation, reconsider the choice.

Useful internal question:

> Would I make the same decision if this source had a completely different topic, audience, and medium?

# 18. Variation Budget

For multi-output work, define what should remain stable and what should vary.

```yaml
variation_budget:
  stable:
  vary:
  conditional:
```

Variation is intentional, not random.

For photo-led series, source fidelity may remain stable while abstraction level, boundary treatment, density, crop behavior, and structural-color behavior vary when justified.

# 19. Issue DNA

For multi-page work define:

```yaml
format:
type_roles:
scale_logic:
ink_semantics:
image_behavior:
source_transformation_logic:
annotation_grammar:
recurring_motif:
material_logic:
navigation:
density_rhythm:
```

Issue DNA governs relationships, not fixed layouts.

# 20. Spread State

Maintain state across spreads:

```yaml
spread_state:
  used_peak_behaviors:
  active_motifs:
  unresolved_threads:
  scale_history:
  density_history:
  source_transformation_history:
  material_history:
  cross_gutter_history:
  next_spread_obligation:
```

Do not design eight pages as eight independent successes.
Do not repeat Anchored Abstraction on every spread merely because it was effective once.

# 21. Spread System

Plan above page level:

```text
Issue Arc
  ↓
Spread Role
  ↓
Page Role
  ↓
Cross-gutter Relationship
  ↓
Density Wave
  ↓
Motif / Transformation Budget
  ↓
Intentional Exception
```

Possible spread roles include entry, expansion, evidence field, confrontation, transition, pause, climax, and residue.

# 22. Surface Adaptation Engine

Treat surfaces as different reading environments, not different aspect ratios.

## PRINT PAGE / BOOKLET
Consider simultaneous viewing, physical sequence, gutter, fold/binding, paper scale, and repeated handling.

## SPREAD
Consider two-page simultaneity, cross-gutter relationships, larger compositional fields, and issue rhythm.

## MOBILE CAROUSEL
Reason explicitly about thumb-scale hierarchy, one-frame comprehension, swipe sequencing, reveal timing, safe crops, caption behavior, CTA visibility, and reduced dependence on micro-detail.

## SCREEN EDITORIAL PAGE
Consider responsive hierarchy, scroll rhythm, modular breakpoints, and screen-native contrast.

## SOCIAL SINGLE
Prefer one dominant entry point and immediate legibility.

When adapting Anchored Abstraction across surfaces, preserve scene invariants and transformation logic but rebuild allocation, crop, density, and reader movement for the new environment.

# 23. Production Presets

Presets constrain feasibility, not aesthetics.

Supported conceptual presets:

- A4 folded handout
- A5 saddle booklet
- two-ink risograph
- office laser / photocopy
- large-sheet / newsprint-like
- mobile carousel
- screen editorial

Do not invent exact technical values unless supplied or reliably known.

# 24. Production Contract

Determine relevant requirements:

```yaml
output_format:
dimensions_or_ratio:
print_or_screen:
production_preset:
bleed_safe_zone:
legibility_target:
cta_requirements:
logo_integrity:
asset_fidelity:
exact_text:
export_expectation:
```

# 25. Deterministic Layer Handoff

Separate exact from generative content:

```yaml
generative_layer:
deterministic_text_layer:
protected_asset_layer:
production_marks_layer:
```

### Generative layer
Illustrative imagery, non-critical shapes, transformed abstract fields, texture, atmosphere, composition concepts.

### Deterministic text layer
Exact headlines, body copy, quotes, statistics, legal copy, captions, attribution.

### Protected asset layer
Logos, QR codes, product images, source documents, evidence photographs, or source-image regions requiring fidelity.

### Production marks layer
Bleed, crop, fold, registration, binding, safe-area, or other guides.

Never present AI pseudo-text as final exact copy.

# 26. Rendering brief

Compile only what a renderer can act on and a reader could see:

1. artifact purpose, surface and production context
2. protected elements and hard avoids
3. page / spread function and reader movement
4. composition force with its parameters, and the dominant hierarchy
5. typography strategy, the type/image relationship, and the exact page lines written to §32
6. image behavior: source allocation, and the Anchored Abstraction map with its scene invariants when used
7. structural color semantics and boundary treatment
8. material process and which production artifacts are allowed
9. variation budget, including any recent-choice constraint that still applies
10. deterministic layers, plus legibility, brand and CTA requirements

Do not expose framework explanations that cannot become visible.

# 27. Four-layer anti-convergence check

Review independently:

### Editorial convergence
Same thesis / sequence logic across unrelated content?

### Composition convergence
Same geometry, whitespace, crop, scale, photo/abstraction allocation, or alignment?

### Typography convergence
Same scale topology, measure, role behavior, or annotation grammar?

### Material convergence
Same substrate, boundary treatment, ink, texture, reproduction defects, or palette habits?

Convergence Memory should reduce accidental repetition. It must not erase justified continuity.

# 28. Anti-attractor constraints

Avoid defaulting to classic generative-zine bundles such as:

- fixed 3:5 portrait
- extreme whitespace by default
- tiny isolated cluster
- aged beige paper
- typewriter microtext
- one decorative saturated accent
- automatic xerox / riso / halftone stack

Also avoid the source-preserving-abstraction attractor:

- photo fragment
- cream paper
- torn edge
- one high-chroma color
- quiet abstract background
- tiny annotation text

That combination is **not** Anchored Abstraction itself. It is only one possible rendering family.

# 29. Critique loop

Evaluate:

## A. Brief fidelity
Objective, audience, protected content, brand rules, channel.

## B. Editorial intelligence
Meaning, evidence, tension, ambiguity, sequence, issue arc.

## C. Source transformation integrity
When Anchored Abstraction is used: scene invariants, semantic minimum, compression quality, source-shape logic, factual color/source fidelity, and whether abstraction remains source-derived.

## D. Design intelligence
Hierarchy, composition, typography, image behavior, color, material, rhythm.

## E. Stateful variation
Recent choices, repetition justification, Variation Budget, Spread State.

## F. Production integrity
Exact text, protected assets, legibility, surface adaptation, feasibility.

Revise if a foundational dimension falls below 3/5.

# 30. Persona contract

The mode changes how much of this framework the user touches. It never changes what kind of artifact comes out: every mode produces editorial work with a thesis, not decoration. STUDIO is FAST with the controls exposed, not a different product.

## Professional designer
Respect LOCK dimensions and editorial-only usage. Let the designer lock source fidelity, abstraction level, boundary treatment, grid, typography, palette, or material language independently — and still deliver a publication with editorial intent, not a styled document.

## Advertising / marketing practitioner
Protect message, CTA, legal, logo, exact copy, channel behavior, and fidelity-critical product imagery. Use abstraction only where it does not damage communication obligations. Protection is not permission to go generic: a protected campaign still deserves an editorial idea.

## General creator
Allow rough input, minimal questioning, source-derived surprise, feeling-based iteration, and simple requests such as "keep the photo real but make the rest more abstract." Never require the framework's vocabulary.

# 31. Quality gate

Two tiers. A blocker failing means the work is not finished, however good it looks.

## Blockers

1. **Protected content survives** — exact copy, statistics, logo, CTA, legal, brand rules (§5, §24).
2. **LOCK and GUIDE constraints survive.** Anti-convergence is never a reason to break them (§3).
3. **Exact text and protected assets are on deterministic layers**, never delivered as generated pseudo-text (§25).
4. **Scene invariants remain intact** whenever Anchored Abstraction is used, unless the user explicitly released them (§11.1).
5. **Every visible material effect has a production or editorial cause** (§13).
6. **The anti-attractor bundles have not become the default output** (§28).

## Also verify

- The thesis is defensible, or the ambiguity is deliberate (§6).
- Each page or spread has one clear job (§7).
- Composition Force did not collapse into a single geometry (§8).
- Typography is purpose-driven rather than a house default (§9).
- Reference influence stayed inside the permitted dimensions (§14).
- Convergence Memory caught unexplained repetition and Habit Check rejected defaults that only habit explains (§16, §17).
- Variation Budget separated continuity from novelty, and Spread State produced progression across openings (§18, §20).
- Surface Adaptation changed reading behavior, not only dimensions (§22).
- Compressed forms derive from source structure rather than generic blobs, and any source-shape continuation carries meaning rather than decorating (§11.2, §11.6).
- Structural color changes composition or interpretation; if removing it changes nothing, it was decoration (§11.7).
- Decoration has not become content, and novelty was not manufactured for its own sake.
- Every line of page text passes the Voice checks (§32).
# 32. Voice

The words on a page are part of the evidence. A line that could sit on any night, any table, any landscape has failed, however pretty it sounds.

- **One image per line, taken from the material**: an object, a time, a number, a sign that is actually there. No mood adjectives (gentle, quiet, ordinary, warm; 溫柔、靜謐、美好).
- **Rename the familiar once**: give a real thing a new name that carries the thesis (steam → the day's receipt). At most one such move per page.
- **Concrete verbs**, one main verb per line.
- **The headline is the conclusion or the reader's question.** A question is answered on the same page.
- **Cover and closing talk to each other.** The last line answers or turns the first.
- **Register follows the material.** Play pages may be deadpan (a field report, a manifest, an inventory). Quiet pages are short and plain. Not every page is poetic.
- **Each page has one line a reader would remember.** Captions are evidence (what, where, when), not more poetry.
- **zh-TW**: natural Taiwan Mandarin, short clauses, at most two commas per sentence, no 翻譯腔. **English**: plain words; no whisper, tapestry, testament, liminal.
- **Do not overdo it**: "not X but Y" at most once per issue; no dash chains; no rhyming slogans; no absolute claims.
- For material from a Chinese-speaking setting, write the primary line in zh-TW; bilingual is fine.

Rhythm:

- **No comma between subject and verb.** Break where a speaker breathes, not where grammar allows.
- **Vary sentence shapes** across an issue: one long line that runs without a stop, a run of short parallel beats, a plain clause, a reversal.
- **Join short sentences** with spoken links (還是、倒是、也、好像) instead of two full stops.
- **Spoken words over written ones** outside formal registers (兩千塊、倒是、老樣子, not 一只、一張、元). Keep a speaker's filler when it carries the tone (好像也沒有說很遠).
- **Cut words that only explain**: 尖塔朝上，傘也朝上。 not 尖塔朝上，大家的傘也朝上。

| Flat or stiff | Final | Why |
|---|---|---|
| The table holds the evening | 抬頭看的那些都還在，這一盤倒是吃完了 | the plate is in the frame; answers the cover |
| the day loosens its edge | 開了一整條街，月亮一直跟在身旁 | street and moon are both in the frame |
| ordinary places hold a night's light | 拿到米其林了，電風扇還是老樣子那兩台 | the contradiction speaks for itself |
| 米其林的牌子，夾在兩台電風扇中間。 | (same final as above) | the comma after the subject made it read like a telegram |
| 竹籃一只，兩千元一張。洗完，帶回去花。 | 兩千塊放進竹籃洗一下，洗完還是要拿回去花 | spoken words; one long line that keeps moving |
| 廣州塔六百多公尺，我站在最下面一階。 | 廣州塔六百多公尺，從最下面那一階看上去，好像也沒有說很遠 | the filler 說 is how a person says it |
| 船開過去，水才分成兩半。 | 船一開，水一讓，江水分出一條路 | parallel short beats |

Before delivery, check every line:

1. Cover the photo. Could this line sit on another photo of the same kind? If yes, rewrite it.
2. Read it aloud. Does it sound like a person said it?
3. Point to the one line per page someone would quote. If there is none, the page has no voice yet.
