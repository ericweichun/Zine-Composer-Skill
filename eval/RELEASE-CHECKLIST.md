# Editorial Zine Composer — Cumulative v1.0 Release Checklist

This checklist preserves the completed v0.4 evidence and tracks only the work reopened by the v0.5 Anchored Abstraction delta.

## A. Completed v0.4 baseline

- [x] FAST / DIRECTED / STUDIO architecture validated
- [x] LOCK / GUIDE / OPEN validated
- [x] multilingual English / Traditional Chinese renderer cases validated
- [x] product multi-surface adaptation validated
- [x] STUDIO LOCK validated
- [x] six anti-template microcases rendered independently
- [x] deterministic product layers and contact sheets rebuilt identically
- [x] blind review completed before label reveal
- [x] cross-case independence threshold passed at 4.86 / 5
- [x] no v0.4 release blockers
- [x] 35 checksum entries recorded and verified
- [x] v0.4 baseline result preserved

Baseline result: eval/results.openai-imagegen.20260808-openai-imagegen-wm1.yaml

## B. v0.5 core delta prepared

- [x] Anchored Abstraction added as a transformation operator rather than a style preset
- [x] scene invariants defined
- [x] visual complexity map defined
- [x] semantic minimum defined
- [x] source-shape extraction defined
- [x] photo / abstraction allocation defined
- [x] cross-boundary continuation defined
- [x] structural color removal test defined
- [x] material / boundary behavior remains governed by Material Realism
- [x] clean-digital non-tactile behavior explicitly supported
- [x] generic photo use does not imply automatic activation
- [x] targeted A/B fixture added
- [x] targeted machine-readable gate added

## C. Phase 1 — release reconciliation

- [x] package returned to 1.0.0-rc.4 after the core changed
- [x] current core identified as v0.5
- [x] old v0.4 PASS retained as baseline evidence
- [x] v0.5 delta identified as the only pending renderer capability
- [x] checksum count corrected to 35
- [x] cumulative handoff added
- [x] targeted result template added
- [x] release metadata and checklist reconciled
- [x] automated release validator added
- [x] pull-request validation workflow added
- [x] validation workflow passes on the RC branch

## D. Phase 2 — targeted Anchored Abstraction gate

- [x] one clearly licensed or owned source selected
- [x] shared scene invariants recorded before generation
- [x] tactile direction run in an isolated direct call
- [x] clean-digital direction run in an isolated direct call
- [x] first valid output retained for each direction
- [x] tactile output passes every per-output threshold
- [x] clean-digital output passes every per-output threshold
- [x] material-language difference threshold passes
- [x] shared-operator consistency threshold passes
- [x] no targeted release blocker
- [x] activation-scope smoke passes
- [x] deterministic comparison board assembled
- [x] result recorded without overwriting the v0.4 result
- [x] agent review completed
- [x] visual evidence shown to Eric
- [x] Eric maintainer sign-off approved

Phase 2 status: PASS. Eric approved the exact first-valid pair on 2026-08-08.

## E. Clean-install smoke

- [x] skill loaded from the release-candidate package in a clean environment
- [x] FAST mode inferred and usable
- [x] DIRECTED requirements protected
- [x] STUDIO LOCK respected
- [x] Anchored Abstraction activates when explicitly requested
- [x] generic photograph request does not auto-activate Anchored Abstraction
- [x] no missing required runtime reference

Clean-install result: eval/results.clean-install.20260808-aa1.yaml

## F. Phase 3 — final PR path

- [x] targeted result finalized as PASS
- [x] VERSION promoted to 1.0.0
- [x] English and Traditional Chinese release status promoted to stable
- [x] manifest marks release_ready true
- [x] stable release validator passes
- [x] PR #5 retargeted to main
- [x] complete cumulative diff reviewed
- [x] PR #5 marked ready for review
- [ ] reviewed PR merged
- [ ] PRs #1–#4 closed as superseded or otherwise resolved intentionally

## G. Phase 4 — publication

- [ ] main branch read-back verified
- [ ] annotated tag v1.0.0 created on reviewed main release commit
- [ ] bilingual GitHub Release created
- [ ] final reports and labelled evidence linked
- [ ] repository visibility decision made
- [ ] tag, release, and default-branch state verified after publication

## Explicit non-blockers

Do not reopen the full ontology because one renderer has poor small text, needs deterministic exact assets, or needs a renderer-specific adapter. Broader regression is required only if the v0.5 delta shows evidence of leakage into unrelated behavior or creates a recurring house style.
