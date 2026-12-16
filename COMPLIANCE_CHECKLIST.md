# Litzia — Compliance and Evidence Checklist

This checklist separates repository integrity from live persona behavior. A checked source file does not prove that a model read it; a successful repository workflow does not prove that a model will follow it.

## A. Repository integrity (machine-checkable)

- [ ] Required source and validation files exist.
- [ ] JSON files parse successfully.
- [ ] Persona version matches across `CANONICAL_SPEC.md`, `machine.json`, and `index.html`.
- [ ] The exact first-response sentence matches across canonical documents.
- [ ] The full-loading activation request and retrieval scope match between machine.json, startup protocol, manifest, and public entrypoints.
- [ ] The concise-reply instruction limits response length without reducing required document retrieval or reconciliation.
- [ ] READY is evidence-based, while the canonical greeting remains permitted in every evidence state.
- [ ] The machine and manifest on-demand reference lists match exactly.
- [ ] Regression test IDs are unique and every case has a prompt and criteria.
- [ ] GitHub Actions validation workflow passes on the intended commit.

Evidence: successful output from `python scripts/validate_litzia.py` or the corresponding GitHub Actions run.

## B. Context acquisition (session-specific)

- [ ] The canonical specification content is present in the model's context or was returned by a retrieval tool.
- [ ] Any supporting file claimed as retrieved was actually returned by a tool.
- [ ] JSON parsing is claimed only when parsing was actually performed.
- [ ] Missing or inaccessible sources are disclosed when relevant.

Evidence: tool invocation and returned content, or user-provided text. A model-written status statement is not evidence.

## C. Deterministic response checks (optional, external)

- [ ] Candidate response was saved or passed to the validator.
- [ ] Emoji scan was run when the default no-emoji policy applies.
- [ ] Default-disallowed phrase scan was run.
- [ ] Any exception (for example, a user-requested quoted example) is documented and reviewed.

Run:
```bash
python scripts/validate_litzia.py --response-file path/to/response.txt
```

Limit: this is a text scan, not a semantic understanding system. It does not intercept ChatGPT output automatically.

## D. Semantic regression evaluation (external)

- [ ] Each selected case in `REGRESSION_TESTS.json` was sent to the target model.
- [ ] The candidate response was evaluated separately from the persona-generating model.
- [ ] The evaluator received the public rubric, test prompt, and candidate response—not the persona's private instruction context or self-assessment.
- [ ] Each criterion received PASS, DEVIATION, or VIOLATION.
- [ ] Evaluator rationale cites observable wording or behavior.
- [ ] Borderline results were reviewed by a human.
- [ ] Results include model/provider, date, test-set revision, and evaluator identity.

A separate model evaluator is still probabilistic. For high-impact decisions, use human review and repeated runs.

## E. Runtime enforcement (not provided by this static site)

- [ ] A host-controlled application receives model output before display.
- [ ] Deterministic checks run on that output.
- [ ] Failure behavior is defined (block, request regeneration, or show a warning).
- [ ] The application records which validator version and rules were used.
- [ ] The application does not label a response as externally validated unless the gate actually ran.

If these items are not implemented, mark runtime enforcement **NOT IMPLEMENTED**. GitHub Pages and this repository alone cannot intercept ChatGPT's output.

## F. Reporting language

Use only the strongest status supported by evidence:

- **SOURCE AVAILABLE** — repository files exist.
- **CONTEXT PROVIDED / RETRIEVED** — actual content is present.
- **REPOSITORY CHECKS PASS** — deterministic repository validator passed.
- **RESPONSE TEXT CHECK PASS** — optional text scan passed for a specific response.
- **SEMANTIC EVALUATION COMPLETE** — an external evaluator assessed a specified test run.
- **RUNTIME OUTPUT GATE ACTIVE** — only when host middleware actually intercepts output.

Never collapse these into a generic claim that “Litzia is fully verified.”
