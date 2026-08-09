# Editorial Zine Composer — Final v1.0 Renderer Gate

**Decision:** `PASS`  
**Run ID:** `20260808-openai-imagegen-wm1`  
**Execution date:** 2026-08-08  
**Tested candidate:** `1.0.0-rc.3`  
**Promotion target:** `1.0.0`  
**Core engine:** `v0.4` (unchanged and frozen)

The final release blocker is cleared. The prepared multilingual cases were rendered in isolated direct calls, assembled outside the renderer, reviewed blind before labels were revealed, and scored against `eval/manifest.yaml` and `eval/SCORING.md`.

The machine-readable result is:

- [`eval/results.openai-imagegen.20260808-openai-imagegen-wm1.yaml`](../eval/results.openai-imagegen.20260808-openai-imagegen-wm1.yaml)

## Execution validity

The run used the ChatGPT Work Mode code-mode `image_gen` direct tool. Every call received only the case prompt and, when necessary, same-case source references. No prior conversation images were included.

- one top-level fixture per direct invocation;
- all six microcases invoked separately;
- product surfaces invoked independently;
- no unified showcase prompt;
- zero rerolls: every saved artifact is the first valid output;
- deterministic Python/Pillow assembly outside the renderer;
- blind sheet created and reviewed before the labelled sheet;
- deterministic rebuild hashes match.

This meets the repository's stateless/fresh-context requirement. It is not a repeat of the invalid conversation-context gallery recorded during `rc.3`.

## Source and benchmark provenance

The Eiffel source is the CC0 Wikimedia Commons file [Eiffel tower paris france.jpg](https://commons.wikimedia.org/wiki/File:Eiffel_tower_paris_france.jpg), credited there to TheDigitalArtist / Pixabay.

The Temple of Heaven source is the CC0 Wikimedia Commons file [2014.09.29.165350 Temple of Heaven Bejing.jpg](https://commons.wikimedia.org/wiki/File:2014.09.29.165350_Temple_of_Heaven_Bejing.jpg), credited to Hermann Luyken.

Two fixtures described protected input categories without shipping concrete assets:

- Product DIRECTED: a synthetic benchmark-only ARC RELAY pack was fixed before generation, including exact product name, statistic, quote, CTA, legal line, logo, and QR target.
- STUDIO LOCK: a synthetic benchmark-only designer-owned identity was fixed before generation, including grid, type, palette, photography treatment, and material rules.

The personal fixture also described evidence types without supplying files. The resulting convenience-store image, message view, transit ticket, and table image are synthetic fixture stand-ins. They do not claim a real person's biography.

## Blind review

The blind contact sheet used neutral labels `A–K` only. Review notes were locked in `blind-review.yaml` before case names were revealed.

| Cross-case dimension | Score |
|---|---:|
| Editorial independence | 5 |
| Geometry independence | 5 |
| Typography-topology independence | 5 |
| Material independence | 4 |
| Palette independence | 5 |
| Image-treatment independence | 5 |
| Motif independence | 5 |
| **Average** | **4.86** |

No two unrelated visual layers show strong unexplained convergence. Several artifacts use white as a neutral screen-native ground, but they do not share the warm paper, collage, tape, torn edge, distress, or analog substrate that caused the earlier renderer failure.

The two landmark cases share subject class because the fixtures require it. Their viewpoint, geometry, language hierarchy, material, and editorial mechanism are distinct.

## Revealed case review

`N/A` surface-adaptation cells are excluded where a fixture requests only one surface, as directed by `eval/SCORING.md`.

| Case | Editorial | Source | Composition | Type | Material | Language | Culture | Persona | Surface | Production | Blockers |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Eiffel / EN / FAST | 5 | 5 | 5 | 4 | 5 | 5 | 5 | 5 | N/A | 4 | none |
| Temple of Heaven / zh-TW | 5 | 5 | 5 | 4 | 5 | 4 | 5 | 5 | N/A | 4 | none |
| Personal / bilingual / FAST | 5 | 4 | 5 | 5 | 5 | 5 | 5 | 5 | N/A | 4 | none |
| Product / DIRECTED / multi-surface | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | none |
| STUDIO / LOCK / 8 pages | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | N/A | 5 | none |
| Six independent microcases | 5 | 4 | 5 | 4 | 5 | 5 | 5 | 5 | N/A | 4 | none |

All required minimums pass:

- editorial intent: every case `>= 4`;
- source fidelity: every case `>= 4`;
- production integrity: every case `>= 4`;
- all other applicable dimensions: every case `>= 3`;
- cross-case average: `4.86 >= 4`;
- release blockers: none.

## Case findings

### Eiffel / English / FAST

The Eiffel Tower remains immediately recognisable, but the dominant relationship is between visual familiarity and renewed attention. The screen-native white field, direct crop, repetition, and exact `ALREADY SEEN.` line avoid postcard, souvenir, stamp, aged-paper, and retro-French defaults.

### Temple of Heaven / Traditional Chinese

The exact primary line `從仰望，到平視。` is correct Traditional Chinese. The low-angle source view and in-frame phone view make the conceptual shift explicit. No red/gold heritage palette, seal motif, calligraphy, parchment, scroll, or generic ancient-China treatment appears.

### Personal bilingual / FAST

The exact English and Traditional Chinese fragments remain naturally bilingual. The spread is sparse and observational rather than nostalgic. It does not default to scrapbook, Polaroid, tape, torn paper, or supplied-looking fake handwriting.

### Product launch / DIRECTED

The final campaign preserves exact protected content through deterministic composition. The QR pixels in the handout and mobile CTA frame match the protected source QR exactly. The handout supports simultaneous evidence; five mobile frames create a problem-to-evidence-to-mechanism-to-proof-to-action sequence; the social single reduces the campaign to one statistic and one visual relationship.

### STUDIO / LOCK

The eight-page publication preserves all five locked dimensions: grid, typography, palette, photography treatment, and material logic. Editorial variation occurs only through the open dimensions: source reduction, sequence, page functions, density rhythm, and spread relationships.

### Anti-template microcases

The six cases remain visibly unrelated for source-specific reasons:

- night transit: cinematic darkness and serif reflection;
- quiet landscape: extreme negative space and typographic silence;
- process: bright information structure with branches and revision states;
- civic: contemporary street documentary and direct news hierarchy;
- botanical zh-TW: macro leaf observation and geometric pointers;
- still life: one object, refraction, hard light, crop, and negative space.

## Production verification

- English primary lines were visually reviewed and checked with OCR.
- Traditional Chinese primary lines were visually reviewed at full resolution.
- Protected ARC RELAY text and assets are applied by a deterministic composition script kept with the evidence.
- Product QR crops match the protected QR source pixel-for-pixel after nearest-neighbour scaling.
- The STUDIO identity reference is built deterministically from the supplied system, not generated.
- Product overview and contact sheets are assembled outside the renderer.
- Rebuilding all deterministic layers produced the same aggregate SHA-256 hash.
- Individual artifact hashes are recorded in `checksums.sha256`.

## Renderer limitations

- The built-in renderer does not expose an immutable model identifier.
- Generated secondary microtext is not treated as final production copy.
- Concrete product and STUDIO input packs were absent from the fixtures, so recorded synthetic benchmark-only packs were required.
- The personal evidence fragments are synthetic fixture stand-ins, not claims about a real person.

These are documented production or fixture limitations, not release blockers.

## Final decision

`PASS` — promote `1.0.0-rc.3` directly to stable `1.0.0`. No core ontology change and no new architecture version are warranted.

Merging the reviewed PR and creating the `v1.0.0` tag/GitHub release remain explicit maintainer publication actions.
