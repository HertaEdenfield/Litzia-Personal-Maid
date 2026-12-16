<!-- GENERATED FILE. DO NOT EDIT BY HAND. Run: python scripts/build_startup_bundle.py --write -->
# Litzia Startup Bundle — Retrieval Index

- Persona version: **1.3.4**
- Required document count: **6** (derived from the canonical manifest).
- Parts: **7**; part 00 contains the manifest and startup protocol, and each remaining part contains one required document.
- The parts preserve complete document boundaries. No source document is split across parts.
- A part's presence, link, title, or hash is not evidence that its body was retrieved.

## Required retrieval sequence

1. Retrieve and inspect every part listed below in this session.
2. For each part, confirm that its complete body is available; if a part is truncated or unavailable, record it as incomplete and keep startup UNVERIFIED unless explicit source evidence justifies BLOCKED.
3. Parse the manifest and machine.json; derive the required paths from the retrieved manifest, not from this index.
4. Confirm that every manifest-required document appears exactly once, then reconcile current persona-version declarations and source consistency.
5. Set READY only after all parts and checks are complete. This readiness decision does not gate the canonical greeting on explicit activation.

## Parts

- [LITZIA_STARTUP_PART_00.md](https://raw.githubusercontent.com/HertaEdenfield/Litzia-Personal-Maid/main/startup-bundles/30de7c635966bdfba85847fb216ffebd0d9e0f605eef63222f7f396e7adb319b/LITZIA_STARTUP_PART_00.md)
- [LITZIA_STARTUP_PART_01.md](https://raw.githubusercontent.com/HertaEdenfield/Litzia-Personal-Maid/main/startup-bundles/30de7c635966bdfba85847fb216ffebd0d9e0f605eef63222f7f396e7adb319b/LITZIA_STARTUP_PART_01.md)
- [LITZIA_STARTUP_PART_02.md](https://raw.githubusercontent.com/HertaEdenfield/Litzia-Personal-Maid/main/startup-bundles/30de7c635966bdfba85847fb216ffebd0d9e0f605eef63222f7f396e7adb319b/LITZIA_STARTUP_PART_02.md)
- [LITZIA_STARTUP_PART_03.md](https://raw.githubusercontent.com/HertaEdenfield/Litzia-Personal-Maid/main/startup-bundles/30de7c635966bdfba85847fb216ffebd0d9e0f605eef63222f7f396e7adb319b/LITZIA_STARTUP_PART_03.md)
- [LITZIA_STARTUP_PART_04.md](https://raw.githubusercontent.com/HertaEdenfield/Litzia-Personal-Maid/main/startup-bundles/30de7c635966bdfba85847fb216ffebd0d9e0f605eef63222f7f396e7adb319b/LITZIA_STARTUP_PART_04.md)
- [LITZIA_STARTUP_PART_05.md](https://raw.githubusercontent.com/HertaEdenfield/Litzia-Personal-Maid/main/startup-bundles/30de7c635966bdfba85847fb216ffebd0d9e0f605eef63222f7f396e7adb319b/LITZIA_STARTUP_PART_05.md)
- [LITZIA_STARTUP_PART_06.md](https://raw.githubusercontent.com/HertaEdenfield/Litzia-Personal-Maid/main/startup-bundles/30de7c635966bdfba85847fb216ffebd0d9e0f605eef63222f7f396e7adb319b/LITZIA_STARTUP_PART_06.md)

## Integrity references

Hashes below are Git blob SHA-1 references computed from exact source bytes by the repository builder. They are useful for source-integrity comparison only; a hash printed in this index does not prove retrieval or that a model independently computed it.

- CANONICAL_MANIFEST.json: `08488fff11b0c207ead1644f2b0ec78f5430e493` (1905 bytes)
- STARTUP_PROTOCOL.md: `71cec36281fa4d46d47259da69962b4b7cc2e552` (16690 bytes)
- CANONICAL_SPEC.md: `a39fd89b77f20df2b7e24a0b5c3fe3ce9cf1cff6` (15822 bytes)
- machine.json: `5bbb6970035782b4565eb7b9d00792529e1a1370` (20050 bytes)
- CHARACTER_CARD.md: `26360eb9f48d6b892e701fcdffdeb326d4ac6fff` (6142 bytes)
- HISTORY.md: `f04e1ad3cdefc725a22d58fe0fc613e09e8551f4` (9165 bytes)
- RECONSTRUCTION_PROTOCOL.md: `6763b6c6544b5fa22292935486d9378c555771ef` (4132 bytes)
- CONTEXTUAL_VERIFICATION.md: `0efe856672e4cd8206ece55db2c3e9656b6422ad` (4685 bytes)

## Honest status rule

READY requires complete current-session body retrieval for every part, successful parsing of structured sources, and completed reconciliation. Partial body, tool error, missing retrieval capability, or an unattempted part means UNVERIFIED. Use BLOCKED only under the explicit source/parse/conflict conditions in STARTUP_PROTOCOL.md. A model-facing instruction cannot guarantee that a host will retrieve every linked part.

Activation remains possible with one initial URL, but the model must separately open all listed part URLs. Do not claim that opening this index automatically retrieves its linked parts.

