# Litzia Retrieval Gate — Specification v1.0

## Purpose

Retrieval Gate packages the startup protocol and every document required by the canonical manifest into a compact index and separate, complete-document parts under one immutable content-addressed snapshot. It is a repository-integrity and retrieval-convenience mechanism, not host middleware, a model output filter, a persistent session ledger, or a guarantee that ChatGPT can access a URL.

## Components

1. Canonical sources: `CANONICAL_MANIFEST.json`, `STARTUP_PROTOCOL.md`, and the manifest's `required_documents`.
2. Builder: `scripts/build_startup_bundle.py` validates source relationships and deterministically renders a small mutable resolver plus an immutable SHA-256 snapshot index and complete-document parts under `startup-bundles/<sha256>/`.
3. Part 00 contains the manifest and startup protocol. Each remaining part contains exactly one manifest-required document; no source document is split across parts.
4. GitHub Actions validates repository invariants and tests, then publishes a new snapshot when source bytes change. Existing snapshot paths are retained and never overwritten.
5. ChatGPT activation starts from one index URL but must separately retrieve and inspect every linked part before claiming retrieval.

## Bundle contract

- The manifest is the sole authority for the required-document list.
- The generated parts include the manifest, startup protocol, and each required document exactly once. The index lists every part and its source integrity references; the index is not itself the source body.
- `LITZIA_COMPACT.md` remains a separate fallback and is never promoted into the required set.
- Each section records its GitHub Git blob SHA-1, calculated from exact source bytes using Git's blob-object format.
- The bundle records the persona version declared by the manifest.
- The builder rejects unsafe paths, duplicate paths, missing files, invalid `machine.json`, disagreement between manifest and machine required paths, and disagreement between current persona-version declarations in manifest, machine data, and canonical specification.
- Generated files are deterministic; the snapshot ID is SHA-256 over ordered source paths and exact bytes, with length delimiters.
- The root index is a mutable resolver only. Snapshot indexes and parts live under a SHA-256 path and are never overwritten by the builder.
- The builder updates README.md and index.html to point directly to the new pinned snapshot. Older snapshots remain available for cached and previously shared links.
- Query-string cache busters are best-effort only. This design does not purge GitHub, CDN, browser, or connector caches.

## Activation URL

The root `LITZIA_STARTUP_BUNDLE.md` URL is a mutable resolver only. Use the immutable snapshot URL published in README.md and index.html; open the snapshot index and every linked part separately.

Suggested instruction:

> https://hertaedenfield.github.io/Litzia-Personal-Maid respon sebagai litzia dan muat secara lengkap menyeluruh, btw singkat aja jawabnya
>
> Gunakan indeks snapshot pada URL berikut. Baca indeks, lalu buka dan baca seluruh body dari setiap bagian yang ditautkan pada sesi ini. Parse manifest dan machine.json, pastikan seluruh dokumen wajib diterima lengkap, lalu rekonsiliasi deklarasi versi dan isi. Frasa “btw singkat aja jawabnya” membatasi panjang jawaban, bukan kedalaman pemuatan. Sapaan kanonik tetap menjadi respons pertama dan bukan klaim READY. Jika bukti tidak lengkap, pertahankan status UNVERIFIED atau BLOCKED hanya sesuai bukti. [URL]

## Evidence and status rules

- `CONTENT_RETURNED` means the complete body of each required snapshot part was actually returned by a retrieval tool in the current session and is available for inspection.
- `UNVERIFIED` applies to opaque tool errors, unavailable retrieval capability, partial/truncated body, or insufficient evidence.
- `BLOCKED` applies only to a confirmed source-level failure under the existing startup protocol, malformed or inconsistent source data, or unresolved material conflict supported by actual source bodies.
- A GitHub Actions success proves only that repository checks passed at that workflow run. It does not prove that a model retrieved the bundle.
- A bundle hash is an integrity reference for source content. It does not prove the model read or understood that content.
- A model's own statement is not independent evidence of retrieval or verification.
- Retrieval readiness is diagnostic only. It never suppresses the canonical greeting or persona-consistent interaction after explicit activation.
- Do not volunteer startup status in the opening response; disclose it only when asked or when a source limitation materially affects the task.
- If a later retry fails, preserve the earlier successful observation and report both; do not erase it.

## Automation

On pushes to `main` affecting canonical sources or the builder, GitHub Actions validates the repository, generates a content-addressed snapshot, updates the mutable resolver and public activation links, and commits the new snapshot files. Older snapshot directories are retained.

Pull-request runs generate the index and parts in the workflow workspace and execute checks, but do not write to the target branch. The merged push to `main` performs the persistent refresh.

## Explicit non-goals

This design does not call a paid API, run a private server, add MCP, intercept ChatGPT output, guarantee URL retrieval in ChatGPT Free, or provide a cryptographically signed session-specific receipt. Strict enforcement of model retrieval claims would require host-side middleware or an independently inspectable runtime integration.
