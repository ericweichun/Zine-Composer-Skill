# Editorial Zine Composer — Production Handoff

Editorial Zine Composer separates **editorial concept generation** from **production accuracy**.

A visually convincing concept is not automatically a finished production file.

## Four-layer handoff

```text
Generative visual layer
+ Deterministic text layer
+ Protected asset layer
+ Production marks layer
```

## 1. Generative visual layer

Appropriate for:

- illustrative fields;
- non-critical imagery;
- composition concepts;
- abstract shapes;
- atmosphere;
- material texture when justified;
- collage relationships;
- crop / scale exploration.

This layer may be regenerated during visual iteration.

## 2. Deterministic text layer

Use deterministic layout / typesetting for anything that must remain exact:

- headline when exact wording matters;
- body copy;
- quotes;
- statistics;
- product names;
- legal text;
- attribution;
- captions;
- dates, prices, URLs, or identifiers.

Do not treat AI-rendered pseudo-text as final copy.

## 3. Protected asset layer

Keep supplied assets intact when fidelity matters:

- logos;
- QR codes;
- product screenshots;
- product photography;
- evidence photographs;
- charts / diagrams;
- source documents;
- certification marks.

Protected assets may be cropped or positioned according to the brief when allowed, but should not be generatively redrawn.

## 4. Production marks layer

Depending on the output, add deterministically:

- bleed;
- trim;
- safe area;
- fold marks;
- binding / gutter logic;
- registration marks;
- export metadata.

The skill is not prepress or imposition software. Use proper production tooling for final files.

---

# Example — Campaign handout

## Brief

Create an A4 folded event handout.

Protected requirements:

- product name: `NOVA GRID`
- statistic: `37%`
- customer quote: `"We cut investigation time without removing human review."`
- CTA: `Scan to request a demo`
- official logo
- QR code

## Editorial plan

```text
Panel 1 — Statement
Why the investigation bottleneck exists

Panel 2 — Evidence
37% statistic + product screenshot

Panel 3 — Product Artifact
NOVA GRID + customer quote

Panel 4 — Closure / CTA
Scan to request a demo
```

## Generative layer brief

Generate:

- overall visual field;
- image relationships;
- background / material behavior;
- compositional zones;
- decorative non-critical shapes;
- crop and scale direction.

Do **not** ask the image generator to produce the official logo, QR, quote, or exact statistic.

## Deterministic layer

Place afterward:

```text
NOVA GRID
37%
"We cut investigation time without removing human review."
Scan to request a demo
```

Verify spelling, line breaks, hierarchy, minimum readable size, and contrast.

## Protected layer

Place the real:

- official logo file;
- QR code;
- supplied screenshot / product image.

## Production marks

Add fold / bleed / safe-area guidance using the final production tool.

---

# Example — Mobile carousel

The same campaign should **not** reuse the print geometry.

Possible sequence:

```text
Frame 1 — one immediate proposition
Frame 2 — 37% evidence
Frame 3 — product / workflow artifact
Frame 4 — customer quote
Frame 5 — CTA + logo + QR / link behavior
```

The protected content stays the same; reader movement changes.

---

# Handoff checklist

Before calling an artifact final:

- [ ] Exact text is deterministic.
- [ ] Logo is the official asset.
- [ ] QR is functional and not generated imagery.
- [ ] Evidence photographs remain faithful.
- [ ] Statistics match the source.
- [ ] Legal / attribution is complete.
- [ ] Important copy is readable at actual size.
- [ ] The final composition still matches the editorial thesis.
- [ ] Surface-specific hierarchy has been preserved.
- [ ] Print / export requirements are validated in appropriate production software.

## Concept render vs. final artwork

It is acceptable for an image-generated concept render to contain placeholder zones rather than final copy.

Label it mentally and operationally as:

> **visual concept / art-direction reference**

not:

> **final production artwork**

That distinction is a feature of the workflow, not a limitation to hide.
