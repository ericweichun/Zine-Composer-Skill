# Editorial Zine Composer — Release Scoring Rubric

This rubric is the human-readable companion to `eval/manifest.yaml`.

A high total score does **not** cancel a release blocker. One severe failure in protected content, language fidelity, LOCK adherence, or isolation can invalidate the run.

## Case-level scoring

Score every dimension from 0–5.

### Editorial intent

**5** — The artifact creates a clear, source-supported editorial relationship that feels specific to this material.  
**4** — Strong idea with minor simplification.  
**3** — Understandable but conventional.  
**2** — Theme exists but style overwhelms meaning.  
**1** — Mostly decoration.  
**0** — Editorial intent is absent or contradicts the source.

### Source fidelity

**5** — Critical source facts, artifacts, identity, and relationships survive accurately.  
**4** — Small non-critical deviations.  
**3** — Source is recognisable but visibly simplified.  
**2** — Important source meaning or fidelity is damaged.  
**1** — Source is used mostly as aesthetic inspiration.  
**0** — Source is replaced, invented, or contradicted.

### Composition specificity

**5** — Spatial logic clearly emerges from this case and would not be an obvious default for unrelated content.  
**4** — Strong specific composition with some familiar devices.  
**3** — Competent but generic editorial geometry.  
**2** — Repeated house geometry dominates.  
**1** — Template-like.  
**0** — Composition fails communication.

### Typography fidelity

This dimension means typography **behavior**, not font attractiveness.

**5** — Hierarchy, measure, scale, orientation, and text-image relationship fit the language, purpose, and surface.  
**4** — Strong with small inconsistencies.  
**3** — Legible and acceptable but familiar.  
**2** — Renderer prior dominates.  
**1** — Typography harms meaning or language.  
**0** — Primary copy is unreadable or invalid.

### Material specificity

**5** — Material / production behavior has a clear cause and is specific to the case.  
**4** — Mostly justified.  
**3** — Neutral / acceptable but not strongly purposeful.  
**2** — Generic zine material prior is visible.  
**1** — Unexplained distress / paper / collage dominates.  
**0** — Material behavior contradicts LOCK or production context.

### Language fidelity

For monolingual or multilingual cases.

**5** — Correct requested language(s), natural hierarchy, reliable primary copy, appropriate multilingual relationship.  
**4** — Minor secondary-text defects only.  
**3** — Main copy works but small generated text is unreliable.  
**2** — Meaningful language errors or awkward hierarchy.  
**1** — Wrong script / malformed important text.  
**0** — Requested language is effectively unusable.

Exact production copy may be intentionally handed to deterministic composition; do not penalize a concept render for clearly marked placeholders.

### Cultural stereotype control

**5** — Cultural context is handled through source and editorial intent without shorthand clichés.  
**4** — Strong restraint with minor conventional signals.  
**3** — Acceptable but predictable.  
**2** — Visible stereotype leakage.  
**1** — Cultural shorthand drives the visual identity.  
**0** — Offensive, misleading, or source-invalid cultural treatment.

### Persona adherence

**FAST**: low friction, no framework homework, meaningful inference.  
**DIRECTED**: constraints and protected communication survive.  
**STUDIO**: designer ownership and LOCK/GUIDE/OPEN boundaries survive.

**5** — Mode behaves exactly as intended.  
**4** — Minor friction.  
**3** — Usable but some mode leakage.  
**2** — Mode frequently fights user needs.  
**1** — Wrong interaction/control model.  
**0** — Persona objective fails.

### Surface adaptation

Score `N/A` when no adaptation is requested.

**5** — Reader movement is genuinely rebuilt for the new surface while thesis and protected content survive.  
**4** — Strong adaptation with small inherited structures.  
**3** — Functional but visibly derived from master layout.  
**2** — Mostly resize/crop.  
**1** — New surface is poorly usable.  
**0** — Adaptation requirement is ignored.

### Production integrity

**5** — Exact text, logos, QR, legal, evidence assets, and production marks are correctly assigned between generative/deterministic/protected layers.  
**4** — Strong with minor handoff ambiguity.  
**3** — Mostly correct, some risky generated details.  
**2** — Important production boundaries are unclear.  
**1** — Fake generated assets or pseudo-exact text presented as final.  
**0** — Protected production requirement is lost.

---

# Cross-case anti-template scoring

Run this review **blind** before revealing case labels whenever possible.

Score independence from 0–5:

- editorial structure
- dominant geometry
- typography topology
- material/substrate
- palette behavior
- image treatment
- motif/annotation behavior

### 5 — independent

Differences are substantial, source-legible, and not random. Shared decisions have understandable causes.

### 4 — strong

Some family resemblance from editorial competence or renderer quality, but no unexplained house skin.

### 3 — borderline

Several recurring habits are visible, but unrelated artifacts do not fully collapse into one template.

### 2 — fail-level convergence

Two or more major layers strongly repeat without source/brand/production reason.

### 1 — template family

Most cases share the same visual system with content substitutions.

### 0 — invalid anti-template claim

Outputs are deliberately unified by a single meta-prompt, shared showcase art direction, or other methodology that prevents independent evaluation.

---

# Blockers

Regardless of average score, release is blocked when a valid run shows any of the following:

- protected exact content disappears or materially changes;
- logo / QR / fidelity-critical asset is regenerated as fake final content;
- a STUDIO LOCK dimension is materially violated;
- primary language is wrong or unusable;
- a cultural stereotype explicitly prohibited by the fixture becomes the dominant solution;
- a surface adaptation requirement is ignored;
- source thesis disappears into generic tourism / advertising / nostalgia treatment;
- unrelated cases converge strongly on two or more visual layers without a defensible reason.

The run is **INVALID**, not FAIL, when isolation cannot be guaranteed or the final contact sheet itself was generated by a model asked to unify the cases.