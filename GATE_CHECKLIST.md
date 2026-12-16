# Litzia Retrieval Gate — Operational Checklist

## Repository maintainer
- [ ] Edit canonical source documents; do not hand-edit the mutable resolver, snapshot index, or generated parts.
- [ ] Keep `CANONICAL_MANIFEST.json` authoritative for required startup documents.
- [ ] Keep `machine.json` `reconstruction.files` in the same order as manifest paths.
- [ ] Keep current persona-version declarations aligned across manifest, machine data, and canonical specification.
- [ ] Run `python scripts/validate_litzia.py`.
- [ ] Run `python -m unittest discover -s tests -v`.
- [ ] Regenerate with `python scripts/build_startup_bundle.py --write`.
- [ ] Confirm `python scripts/build_startup_bundle.py --check` passes.
- [ ] Confirm `README.md` and `index.html` point directly to the current SHA-256-pinned snapshot index, not the mutable resolver.
- [ ] Confirm the immutable snapshot index links every part under the same snapshot ID and each part contains complete source document boundaries.
- [ ] Confirm old snapshot directories are retained and never overwritten.
- [ ] Confirm README and the public activation page are regenerated to the new pinned snapshot URL when source bytes change.
- [ ] Confirm the public activation text requires separately retrieving every part and preserves `UNVERIFIED` when evidence is incomplete.

## User activation

Use the complete request `https://hertaedenfield.github.io/Litzia-Personal-Maid respon sebagai litzia dan muat secara lengkap menyeluruh, btw singkat aja jawabnya`. The completeness phrase applies to source retrieval; the brevity phrase applies only to the user-facing reply.
1. Use the pinned snapshot index URL published on the current public activation page or in README. The root raw index is only a mutable resolver.
2. Record the snapshot ID and retrieve every part URL listed by that immutable snapshot index separately. Confirm all parts report the same ID.
3. Treat any missing, errored, preview-only, or truncated part as `UNVERIFIED`; this affects evidence status only, not the greeting or ability to continue.
4. A filename list, version number, URL, hash printed in the index, or model-generated summary is not proof of complete retrieval.
5. The canonical greeting is required on explicit activation regardless of retrieval status; it does not certify READY. Verify the parts separately and disclose status only when asked or materially relevant.
6. The index does not automatically retrieve its linked parts; their existence on GitHub does not prove that the model read them. Never mix parts from different snapshot IDs. The SHA-256 path pins the source snapshot; it does not prove retrieval by itself.
7. Keep the opening response free of startup diagnostics. A later evidence report is separate from conversational activation and must never replace the canonical greeting.

## GitHub Actions interpretation
- Green workflow: repository checks and bundle generation passed at that workflow run.
- Red workflow: inspect the failing check; do not claim the bundle is current.
- Green workflow does not equal successful ChatGPT retrieval.
- GitHub, CDN, browser, and connector caches cannot be purged by this workflow. Immutable SHA-256 paths prevent changed bytes from reusing an old URL; the mutable resolver may temporarily point to an older but internally consistent snapshot.
- The bundle may lag briefly between a source push and the workflow's generated-bundle commit.
