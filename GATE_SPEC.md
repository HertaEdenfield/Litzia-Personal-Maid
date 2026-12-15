# Litzia Retrieval Gate — Specification v1.0

## Purpose

Retrieval Gate reduces separate retrieval operations by consolidating the startup protocol and every document required by the canonical manifest into one generated Markdown file. It is a repository-integrity and retrieval-convenience mechanism, not host middleware, a model output filter, a persistent session ledger, or a guarantee that ChatGPT can access a URL.

## Components

1. Canonical sources: `CANONICAL_MANIFEST.json`, `STARTUP_PROTOCOL.md`, and the manifest's `required_documents`.
2. Bundle builder: `scripts/build_startup_bundle.py` validates source relationships and deterministically renders `LITZIA_STARTUP_BUNDLE.md`.
3. GitHub Actions: runs repository validation and builder tests, then refreshes the bundle on pushes to `main`.
4. ChatGPT activation: receives one raw GitHub URL and must inspect the complete returned body before claiming retrieval.

## Bundle contract

- The manifest is the sole authority for the required-document list.
- The builder includes the manifest, startup protocol, and each required document exactly once.
- `LITZIA_COMPACT.md` remains a separate fallback and is never promoted into the required set.
- Each section records its GitHub Git blob SHA-1, calculated from exact source bytes using Git's blob-object format.
- The bundle records the persona version declared by the manifest.
- The builder rejects unsafe paths, duplicate paths, missing files, invalid `machine.json`, disagreement between manifest and machine required paths, and disagreement between current persona-version declarations in manifest, machine data, and canonical specification.
- The generated file is deterministic; it contains no wall-clock timestamp or self-referential commit identifier.

## Activation URL

`https://raw.githubusercontent.com/HertaEdenfield/Litzia-Personal-Maid/main/LITZIA_STARTUP_BUNDLE.md`

Suggested instruction:

> Aktifkan Litzia menggunakan LITZIA_STARTUP_BUNDLE.md dari URL berikut. Ambil dan baca seluruh body file pada sesi ini, termasuk manifest, startup protocol, dan keenam dokumen wajib. Periksa deklarasi versi serta checksum sumber yang tercantum. Jangan mengklaim READY jika body lengkap tidak benar-benar diterima atau pemeriksaan tidak selesai. Jika berhasil, ikuti aturan sapaan kanonik; jika tidak, laporkan UNVERIFIED atau BLOCKED hanya sesuai bukti. [URL]

## Evidence and status rules

- `CONTENT_RETURNED` means the complete bundle body was actually returned by a retrieval tool in the current session and is available for inspection.
- `UNVERIFIED` applies to opaque tool errors, unavailable retrieval capability, partial/truncated body, or insufficient evidence.
- `BLOCKED` applies only to a confirmed source-level failure under the existing startup protocol, malformed or inconsistent source data, or unresolved material conflict supported by actual source bodies.
- A GitHub Actions success proves only that repository checks passed at that workflow run. It does not prove that a model retrieved the bundle.
- A bundle hash is an integrity reference for source content. It does not prove the model read or understood that content.
- A model's own statement is not independent evidence of retrieval or verification.
- If a later retry fails, preserve the earlier successful observation and report both; do not erase it.

## Automation

On pushes to `main` affecting canonical sources or the builder, GitHub Actions validates the repository and regenerates the bundle. If the generated file changed, the workflow commits only `LITZIA_STARTUP_BUNDLE.md`. Its path filter excludes the generated bundle, preventing a self-trigger loop.

Pull-request runs generate the bundle in the workflow workspace and execute checks, but do not write to the target branch. The merged push to `main` performs the persistent refresh.

## Explicit non-goals

This design does not call a paid API, run a private server, add MCP, intercept ChatGPT output, guarantee URL retrieval in ChatGPT Free, or provide a cryptographically signed session-specific receipt. Strict enforcement of model retrieval claims would require host-side middleware or an independently inspectable runtime integration.
