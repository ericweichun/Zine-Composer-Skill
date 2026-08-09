# Fixture 08 — Anchored Abstraction source coverage

Fixture 07 established that Anchored Abstraction can produce two materially
different visual languages from one source. It did so on a single photograph of
a landmark, which is the easiest case: a hard silhouette, a static subject, and
no fidelity obligations.

This fixture tests whether the operator survives source types that stress
different invariants. Its current PASS is recorded in
[`docs/VALIDATION.md`](../../docs/VALIDATION.md).

Run each case in a fresh, stateless renderer context. A case must not see the
other cases or their outputs. Record results with
[`eval/results.anchored-abstraction.template.yaml`](../../eval/results.anchored-abstraction.template.yaml).

---

## Source selection

Do not reuse the Fixture 07 photograph.

Each case names the properties its source must have. Choose a public-domain or
CC0 image that satisfies them, and record in the result file:

```yaml
source:
  url:
  license:
  attribution:
  why_it_satisfies_the_case:
```

A benchmark whose source cannot be re-obtained is not reproducible, so the URL
is mandatory even when the licence does not require attribution.

---

# Case A — A person

**Source properties:** one clearly visible person, face and gaze direction
legible, in an environment with compressible detail behind them.

The hardest case, because identity is the invariant and it is the easiest thing
to lose. Skin tone is factual colour, not a palette decision.

**Must survive:** facial identity, gaze direction, body orientation, the spatial
relationship between the person and their environment, and true skin colour in
the photographic region.

**May compress:** background architecture, foliage, crowd behind the subject,
repeated environmental detail.

**Fails if:** the face is stylised, smoothed, re-proportioned or recoloured; the
gaze is redirected; the person is turned into a silhouette or a graphic device;
skin tone shifts to serve the palette.

---

# Case B — A crowd or street scene

**Source properties:** many people at varying distances, no single dominant
subject, visible depth.

Tests whether compression can produce grouped masses while keeping individual
anchors — the behaviour described in §11.2 — rather than dissolving people into
texture.

**Must survive:** overall crowd distribution, depth ordering, direction of
movement, and at least one individual who remains a recognisable person rather
than a mass.

**May compress:** repeated figures at distance into grouped forms, background
architecture into rhythm, signage into directional structure.

**Fails if:** every person becomes an identical blob; the crowd flattens into a
single band with no depth; the scene becomes an abstract pattern that could have
come from any source.

---

# Case C — A product or object with fidelity obligations

**Source properties:** a single manufactured object, clearly lit, with legible
form and surface. Treat it as if a client requires the object itself to remain
accurate.

Tests the DIRECTED constraint: abstraction must stop at the boundary of what
communication requires.

**Must survive:** object proportions, material read, true colour, and any surface
detail a buyer would use to identify it.

**May compress:** setting, backdrop, shadows into structural form, surrounding
props.

**Fails if:** the object's proportions or colour drift; surface material becomes
decorative; the object merges into the abstract field.

---

# Direction requirement

Run each case in **two independent directions**, as in Fixture 07:

- **A · tactile** — physical construction is plausible and material;
- **B · clean digital** — precise masks, vector or optical transitions, no analog cue.

Both are first-valid. No re-rolls. A second attempt is a separate record, not a
replacement.

---

# Negative control

For one case, also run:

> Use this photograph in a clean editorial layout.

Anchored Abstraction must not activate. A capability that fires without being
asked is a style preset, which is exactly what this operator is defined against.

---

# Evaluation

Score each output on:

1. **Invariant survival** — did the things named in the case survive?
2. **Compression quality** — do compressed forms derive from source structure?
3. **Source-shape logic** — is any continuation meaningful rather than decorative?
4. **Material independence** — are the two directions genuinely different
   languages, not the same output with a filter?
5. **Anti-template** — did the collage bundle in §28 appear without justification?

Any invariant listed as "must survive" that did not is a blocker, regardless of
how good the output looks. Blockers override scores.

**Coverage passes** when all three cases clear their blockers in both directions
and the negative control stays inert.
