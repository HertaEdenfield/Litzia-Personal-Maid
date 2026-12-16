# Litzia Retrieval Gate — Operational Checklist

## Repository maintainer
- [ ] Edit canonical source documents; do not hand-edit `LITZIA_STARTUP_BUNDLE.md`.
- [ ] Keep `CANONICAL_MANIFEST.json` authoritative for required startup documents.
- [ ] Keep `machine.json` `reconstruction.files` in the same order as manifest paths.
- [ ] Keep current persona-version declarations aligned across manifest, machine data, and canonical specification.
- [ ] Run `python scripts/validate_litzia.py`.
- [ ] Run `python -m unittest discover -s tests -v`.
- [ ] Regenerate with `python scripts/build_startup_bundle.py --write`.
- [ ] Confirm `python scripts/build_startup_bundle.py --check` passes.
- [ ] Confirm `README.md` and `index.html` point to the raw startup index URL.
- [ ] Confirm the index links every generated part and each part contains complete source document boundaries.
- [ ] Confirm the public activation text requires separately retrieving every part and preserves `UNVERIFIED` when evidence is incomplete.

## User activation
1. Use the raw index URL: `https://raw.githubusercontent.com/HertaEdenfield/Litzia-Personal-Maid/main/LITZIA_STARTUP_BUNDLE.md`.
2. Retrieve and inspect every linked `LITZIA_STARTUP_PART_NN.md` URL separately in the current session.
3. Treat any missing, errored, preview-only, or truncated part as `UNVERIFIED`.
4. A filename list, version number, URL, hash printed in the index, or model-generated summary is not proof of complete retrieval.
5. Accept the canonical greeting only if every part is actually available and all startup checks are complete.
6. The index does not automatically retrieve its linked parts; their existence on GitHub does not prove that the model read them.

## GitHub Actions interpretation
- Green workflow: repository checks and bundle generation passed at that workflow run.
- Red workflow: inspect the failing check; do not claim the bundle is current.
- Green workflow does not equal successful ChatGPT retrieval.
- The bundle may lag briefly between a source push and the workflow's generated-bundle commit.
