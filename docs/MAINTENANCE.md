# ENG-11: protection and pinned role update

Owner-approved maintenance; target: `andrasiuk/factory-pilot`.
The existing branch-slug product contract and implementation stay unchanged.
Reuse the accepted Python-only architecture; no new service or runtime boundary.

## Candidate scope and readiness

- Carry forward the independently reviewed publication scanner, hooks, check
  runner and CI execution guard from protection source `99ff090`.
- Upgrade the existing five selected roles from pre.1 to **1.0.0-pre.4** using
  the installer from factory commit `a5c1627977d8d93841bf65643d44cdb91e83b762`.
- The installer verified every old managed-file hash before changing files.
  The new manifest records every managed-file SHA-256. No role was added.
- Record fresh independent review/QA for this candidate and hosted CI after
  publication; prior protection-only review does not approve the new role pack.
- Observe linked PR events for ENG-6. No event may automatically advance Linear
  state. Concrete owner approval is required before merge; ENG-11 stays open.

Tech Lead readiness: requirements and acceptance checks are defined in ENG-11;
DevOps performs this maintenance using the existing accepted design. Relevant
security checks are publication refusal and controlled managed writes. HTTP,
Docker, authentication and persistent storage are N/A to this unchanged CLI.
Job Search remains paused and its installed pack is untouched.

## Provenance and verification

See [source receipt](evidence/role-pack-pre4.json). The role candidate has prior
central instruction review and deterministic checks, not completed professional
behavioral acceptance. ENG-4 remains open; this update does not close it.

Run `python3 scripts/check.py` and the staged/tree/history publication checks.
Verify installed files against the manifest and against the pinned source pack.
Review and QA must record the exact final commit separately. Passing product
unit tests does not establish that the updated roles perform professional work.

## Controlled rollback

Before merging, discard or revise this candidate through its task branch.
After merging, propose a new reviewed rollback PR: restore only the managed
files listed in `.factory/manifest.json` plus that manifest from previous pilot
commit `6c6defd6e21c05dcef4de776f5334ca5a3322437`. Preserve unrelated application
changes and protection fixes, run checks, and obtain owner approval. Do not reset
shared history or silently edit generated role files. Reconcile this receipt and
ENG-11 with the observed rollback result.
