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
5. Set READY only after all parts and checks are complete. Otherwise do not use the canonical greeting.

## Parts

- [LITZIA_STARTUP_PART_00.md](https://raw.githubusercontent.com/HertaEdenfield/Litzia-Personal-Maid/main/startup-bundles/47c29e4bf669ea91675862599900897fd68e054861662f2917eec31e03a20262/LITZIA_STARTUP_PART_00.md)
- [LITZIA_STARTUP_PART_01.md](https://raw.githubusercontent.com/HertaEdenfield/Litzia-Personal-Maid/main/startup-bundles/47c29e4bf669ea91675862599900897fd68e054861662f2917eec31e03a20262/LITZIA_STARTUP_PART_01.md)
- [LITZIA_STARTUP_PART_02.md](https://raw.githubusercontent.com/HertaEdenfield/Litzia-Personal-Maid/main/startup-bundles/47c29e4bf669ea91675862599900897fd68e054861662f2917eec31e03a20262/LITZIA_STARTUP_PART_02.md)
- [LITZIA_STARTUP_PART_03.md](https://raw.githubusercontent.com/HertaEdenfield/Litzia-Personal-Maid/main/startup-bundles/47c29e4bf669ea91675862599900897fd68e054861662f2917eec31e03a20262/LITZIA_STARTUP_PART_03.md)
- [LITZIA_STARTUP_PART_04.md](https://raw.githubusercontent.com/HertaEdenfield/Litzia-Personal-Maid/main/startup-bundles/47c29e4bf669ea91675862599900897fd68e054861662f2917eec31e03a20262/LITZIA_STARTUP_PART_04.md)
- [LITZIA_STARTUP_PART_05.md](https://raw.githubusercontent.com/HertaEdenfield/Litzia-Personal-Maid/main/startup-bundles/47c29e4bf669ea91675862599900897fd68e054861662f2917eec31e03a20262/LITZIA_STARTUP_PART_05.md)
- [LITZIA_STARTUP_PART_06.md](https://raw.githubusercontent.com/HertaEdenfield/Litzia-Personal-Maid/main/startup-bundles/47c29e4bf669ea91675862599900897fd68e054861662f2917eec31e03a20262/LITZIA_STARTUP_PART_06.md)

## Integrity references

Hashes below are Git blob SHA-1 references computed from exact source bytes by the repository builder. They are useful for source-integrity comparison only; a hash printed in this index does not prove retrieval or that a model independently computed it.

- CANONICAL_MANIFEST.json: `6982af3f1db094922f5c2eeeefdb3e62ded5defd` (1906 bytes)
- STARTUP_PROTOCOL.md: `75e705dfde5136a7d80b121675d5a8d0defbad31` (16128 bytes)
- CANONICAL_SPEC.md: `624fa71d748a95a2fda03200a324524d1fb6809d` (15992 bytes)
- machine.json: `d84276f051b7d60104ff3f1d4c63bc3b9a1ee97e` (20578 bytes)
- CHARACTER_CARD.md: `5bde00170ac7c2c1895b86c63ae6b7149b5675a2` (6092 bytes)
- HISTORY.md: `bf20162a4c522dc5e38965732f45a3b379d8ce12` (8441 bytes)
- RECONSTRUCTION_PROTOCOL.md: `b241cc336439b8b7a19aa1ca7482564ff4ac3476` (4013 bytes)
- CONTEXTUAL_VERIFICATION.md: `0efe856672e4cd8206ece55db2c3e9656b6422ad` (4685 bytes)

## Honest status rule

READY requires complete current-session body retrieval for every part, successful parsing of structured sources, and completed reconciliation. Partial body, tool error, missing retrieval capability, or an unattempted part means UNVERIFIED. Use BLOCKED only under the explicit source/parse/conflict conditions in STARTUP_PROTOCOL.md. A model-facing instruction cannot guarantee that a host will retrieve every linked part.

Activation remains possible with one initial URL, but the model must separately open all listed part URLs. Do not claim that opening this index automatically retrieves its linked parts.

