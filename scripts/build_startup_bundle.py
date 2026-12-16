#!/usr/bin/env python3
"""Build deterministic, document-boundary startup parts and a compact index."""
from __future__ import annotations
import argparse, hashlib, json, re, sys
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
MANIFEST_NAME = "CANONICAL_MANIFEST.json"
STARTUP_NAME = "STARTUP_PROTOCOL.md"
INDEX_NAME = "LITZIA_STARTUP_BUNDLE.md"
PART_PREFIX = "LITZIA_STARTUP_PART_"
BT = chr(96)

def git_blob_sha1(data: bytes) -> str:
    return hashlib.sha1(f"blob {len(data)}\\0".encode("ascii") + data).hexdigest()

def safe_relative_path(value: object) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError("Manifest document path must be a non-empty string")
    path = PurePosixPath(value)
    if path.is_absolute() or any(part in ("", ".", "..") for part in path.parts) or chr(92) in value:
        raise ValueError(f"Unsafe manifest path: {value!r}")
    return value

def load_sources(root: Path = ROOT):
    manifest = json.loads((root / MANIFEST_NAME).read_text(encoding="utf-8"))
    if not isinstance(manifest, dict):
        raise ValueError("Canonical manifest must be a JSON object")
    required = manifest.get("required_documents")
    if not isinstance(required, list) or not required:
        raise ValueError("Manifest required_documents must be a non-empty array")
    required_paths = []
    for item in required:
        if not isinstance(item, dict):
            raise ValueError("Each required_documents entry must be an object")
        required_paths.append(safe_relative_path(item.get("path")))
    if len(required_paths) != len(set(required_paths)):
        raise ValueError("Manifest contains duplicate required document paths")
    if MANIFEST_NAME in required_paths or STARTUP_NAME in required_paths or "LITZIA_COMPACT.md" in required_paths:
        raise ValueError("Manifest, startup protocol, and compact fallback must not be required documents")
    ordered = [MANIFEST_NAME, STARTUP_NAME, *required_paths]
    sources = []
    for name in ordered:
        path = root / safe_relative_path(name)
        if not path.is_file():
            raise ValueError(f"Required startup source is missing: {name}")
        sources.append((name, path.read_bytes()))
    by_name = dict(sources)
    machine = json.loads(by_name["machine.json"].decode("utf-8"))
    canonical = by_name["CANONICAL_SPEC.md"].decode("utf-8")
    match = re.search(r"Versi kanonik:\s*\*\*([^*]+)\*\*", canonical)
    versions = (manifest.get("persona_version"), machine.get("version"), match.group(1).strip() if match else None)
    if not all(isinstance(v, str) and v for v in versions) or len(set(versions)) != 1:
        raise ValueError(f"Persona-version conflict or missing declaration: manifest={versions[0]!r}, machine={versions[1]!r}, canonical_spec={versions[2]!r}")
    if machine.get("reconstruction", {}).get("files") != required_paths:
        raise ValueError("machine.json reconstruction.files does not match manifest required_documents order")
    return manifest, required_paths, sources

def render_outputs(root: Path = ROOT) -> dict[str, str]:
    manifest, required, sources = load_sources(root)
    groups = [[sources[0], sources[1]], *[[item] for item in sources[2:]]]
    outputs = {}
    part_names = []
    for index, group in enumerate(groups):
        filename = f"{PART_PREFIX}{index:02d}.md"
        part_names.append(filename)
        lines = [
            f"# Litzia Startup Part {index:02d}", "",
            f"- Persona version: **{manifest['persona_version']}**",
            "- Retrieval rule: inspect the complete body of this part in the current session.",
            "- This part is one segment of a multi-part startup; it cannot establish READY by itself.", ""
        ]
        for name, data in group:
            source_text = data.decode("utf-8")
            runs = re.findall(re.escape(BT) + r"+", source_text)
            fence = BT * max(5, max((len(run) for run in runs), default=0) + 1)
            language = "json" if name.endswith(".json") else "text"
            lines.extend([
                f"## SOURCE FILE: {name}", "",
                f"- GitHub blob SHA-1: {BT}{git_blob_sha1(data)}{BT}",
                f"- UTF-8 bytes: {len(data)}", "",
                f"{fence}{language}", source_text.rstrip("\\n"), fence, ""
            ])
        outputs[filename] = "\\n".join(lines).rstrip() + "\\n"

    base = "https://raw.githubusercontent.com/HertaEdenfield/Litzia-Personal-Maid/main/"
    lines = [
        "<!-- GENERATED FILE. DO NOT EDIT BY HAND. Run: python scripts/build_startup_bundle.py --write -->",
        "# Litzia Startup Bundle — Retrieval Index", "",
        f"- Persona version: **{manifest['persona_version']}**",
        f"- Required document count: **{len(required)}** (derived from the canonical manifest).",
        f"- Parts: **{len(part_names)}**; part 00 contains the manifest and startup protocol, and each remaining part contains one required document.",
        "- The parts preserve complete document boundaries. No source document is split across parts.",
        "- A part's presence, link, title, or hash is not evidence that its body was retrieved.", "",
        "## Required retrieval sequence", "",
        "1. Retrieve and inspect every part listed below in this session.",
        "2. For each part, confirm that its complete body is available; if a part is truncated or unavailable, record it as incomplete and keep startup UNVERIFIED unless explicit source evidence justifies BLOCKED.",
        "3. Parse the manifest and machine.json; derive the required paths from the retrieved manifest, not from this index.",
        "4. Confirm that every manifest-required document appears exactly once, then reconcile current persona-version declarations and source consistency.",
        "5. Set READY only after all parts and checks are complete. Otherwise do not use the canonical greeting.", "",
        "## Parts", ""
    ]
    for filename in part_names:
        lines.append(f"- [{filename}]({base}{filename})")
    lines.extend(["", "## Integrity references", "",
        "Hashes below are Git blob SHA-1 references computed from exact source bytes by the repository builder. They are useful for source-integrity comparison only; a hash printed in this index does not prove retrieval or that a model independently computed it.", ""])
    for name, data in sources:
        lines.append(f"- {name}: {BT}{git_blob_sha1(data)}{BT} ({len(data)} bytes)")
    lines.extend(["", "## Honest status rule", "",
        "READY requires complete current-session body retrieval for every part, successful parsing of structured sources, and completed reconciliation. Partial body, tool error, missing retrieval capability, or an unattempted part means UNVERIFIED. Use BLOCKED only under the explicit source/parse/conflict conditions in STARTUP_PROTOCOL.md. A model-facing instruction cannot guarantee that a host will retrieve every linked part.", "",
        "Activation remains possible with one initial URL, but the model must separately open all listed part URLs. Do not claim that opening this index automatically retrieves its linked parts.", ""])
    outputs[INDEX_NAME] = "\\n".join(lines)
    return outputs

def render_bundle(root: Path = ROOT) -> str:
    return render_outputs(root)[INDEX_NAME]

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--write", action="store_true")
    mode.add_argument("--check", action="store_true")
    args = parser.parse_args()
    try:
        generated = render_outputs()
    except (OSError, UnicodeDecodeError, json.JSONDecodeError, ValueError) as exc:
        print(f"Chunked Retrieval Gate build failed: {exc}", file=sys.stderr)
        return 1
    expected = set(generated)
    existing_parts = {p.name for p in ROOT.glob(f"{PART_PREFIX}*.md")}
    if args.write:
        for name, content in generated.items():
            (ROOT / name).write_text(content, encoding="utf-8", newline="\\n")
        for stale in existing_parts - expected:
            (ROOT / stale).unlink()
        print(f"Generated {len(generated)} files: compact index and {len(generated)-1} complete-document parts.")
        return 0
    stale_content = [name for name, content in generated.items()
                     if not (ROOT / name).is_file() or (ROOT / name).read_text(encoding="utf-8") != content]
    obsolete = sorted(existing_parts - expected)
    if stale_content or obsolete:
        print(f"Chunked Retrieval Gate check failed: stale/missing={stale_content}; obsolete={obsolete}. Run --write.", file=sys.stderr)
        return 1
    print(f"Chunked Retrieval Gate check passed: {len(generated)} generated files are current.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
