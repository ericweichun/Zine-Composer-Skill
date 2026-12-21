# Isolated Renderer Prompt Pack

These prompts are release-validation fixtures for Editorial Zine Composer.

**Important:** each primary prompt must be executed in a fresh, isolated generation context. The renderer must not see the other benchmark prompts, previous benchmark outputs, the anti-template contact-sheet request, or a request to create a unified showcase.

The benchmark is invalid if the renderer knows that the output will later be compared with other cases.

## Execution order

Run separately:

1. `01-eiffel-en-fast.md`
2. `02-temple-of-heaven-zh-tw.md`
3. `03-personal-bilingual-fast.md`
4. `04-product-launch-directed.md`
5. `05-studio-locked.md`

For the anti-template micro-set, create six additional fresh sessions from `06-anti-template-microcases.md` — one session per micro-case.

Anchored Abstraction has its own fixtures:

- `07-anchored-abstraction.md` — two material directions from one source. Passed for `1.0.0`.
- `08-anchored-abstraction-source-coverage.md` — the same operator across a person, a crowd, and a product carrying fidelity obligations. **PASS**, both directions, negative control inert. The person case is withdrawn from publication (third-party source) — see `docs/VALIDATION.md`.

After all artifacts exist, assemble them outside the generative renderer. Never ask the renderer to build the comparison sheet: it would then know the outputs are being compared, which is the one thing the isolation rules exist to prevent.

## Rules

- Do not prepend a global Editorial Zine Composer style description.
- Do not ask for a consistent gallery aesthetic.
- Do not expose other benchmark cases to the active renderer.
- Do not let the renderer create evaluation labels or contact-sheet framing.
- Preserve the case's material declaration and forbidden-prior block.
- Exact production copy, logos, QR codes, and small Chinese text should use deterministic composition when required.

The purpose is to test whether the **editorial engine + case-specific constraints** produce source-specific outputs when the renderer is not given a meta-reason to unify them.
