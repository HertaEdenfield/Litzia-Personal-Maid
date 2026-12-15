#!/usr/bin/env python3
"""Build and validate Litzia's deterministic, consolidated startup bundle."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
MANIFEST_NAME = "CANONICAL_MANIFEST.json"
STARTUP_NAME = "STARTUP_PROTOCOL.md"
BUNDLE_NAME = "LITZIA_STARTUP_BUNDLE.md"
BT = chr(96)


def git_blob_sha1(data: bytes) -> str:
    """Return Git's SHA-1 for a blob, including the canonical object header."""
    header = f"blob {len(data)}\0".encode("ascii")
    return hashlib.sha1(header + data).hexdigest()


def safe_relative_path(value: object) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError("Manifest document path must be a non-empty string")
    path = PurePosixPath(value)
    if path.is_absolute() or any(part in ("", ".", "..") for part in path.parts):
        raise ValueError(f"Unsafe manifest path: {value!r}")
    if chr(92) in value:
        raise ValueError(f"Backslashes are not allowed in manifest paths: {value!r}")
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
    if MANIFEST_NAME in required_paths or STARTUP_NAME in required_paths:
        raise ValueError("Manifest and startup protocol are bundled separately")
    if "LITZIA_COMPACT.md" in required_paths:
        raise ValueError("LITZIA_COMPACT.md is a fallback, not a required startup document")

    ordered_paths = [MANIFEST_NAME, STARTUP_NAME, *required_paths]
    sources = []
    for relative in ordered_paths:
        safe_relative_path(relative)
        path = root / relative
        if not path.is_file():
            raise ValueError(f"Required bundle source is missing: {relative}")
        sources.append((relative, path.read_bytes()))

    by_name = dict(sources)
    try:
        machine = json.loads(by_name["machine.json"].decode("utf-8"))
        canonical_text = by_name["CANONICAL_SPEC.md"].decode("utf-8")
    except (KeyError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ValueError(f"machine.json or CANONICAL_SPEC.md is missing/invalid: {exc}") from exc

    manifest_version = manifest.get("persona_version")
    machine_version = machine.get("version")
    match = re.search(r"Versi kanonik:\s*\*\*([^*]+)\*\*", canonical_text)
    canonical_version = match.group(1).strip() if match else None
    versions = (manifest_version, machine_version, canonical_version)
    if not all(isinstance(v, str) and v for v in versions):
        raise ValueError("Could not read all three current persona-version declarations")
    if len(set(versions)) != 1:
        raise ValueError(
            "Persona-version conflict: "
            f"manifest={manifest_version!r}, machine={machine_version!r}, "
            f"canonical_spec={canonical_version!r}"
        )
    if machine.get("reconstruction", {}).get("files") != required_paths:
        raise ValueError("machine.json reconstruction.files does not match manifest required_documents order")
    return manifest, required_paths, sources


def render_bundle(root: Path = ROOT) -> str:
    manifest, _required_paths, sources = load_sources(root)
    lines = [
        "<!-- GENERATED FILE. DO NOT EDIT BY HAND. Run: python scripts/build_startup_bundle.py --write -->",
        "# Litzia Startup Bundle",
        "",
        f"- Persona version: **{manifest['persona_version']}**",
        f"- Source: {BT}HertaEdenfield/Litzia-Personal-Maid{BT} branch {BT}main{BT}",
        "- Contents: canonical manifest, startup protocol, and every required startup document listed by that manifest.",
        "- Integrity: each section records its GitHub Git blob SHA-1, calculated from exact source bytes.",
        "- Limitation: this bundle is not proof that an AI model retrieved or read it in a particular session.",
        "",
        "> Retrieval evidence requires the complete body to be returned and inspected in the current session. A URL, title, filename, preview, or model assertion is insufficient.",
        "",
        "---",
        "",
    ]
    for relative, data in sources:
        text = data.decode("utf-8")
        runs = re.findall(re.escape(BT) + r"+", text)
        longest = max((len(run) for run in runs), default=0)
        fence = BT * max(5, longest + 1)
        language = "json" if relative.endswith(".json") else "text"
        lines.extend([
            f"## SOURCE FILE: {relative}",
            "",
            f"- GitHub blob SHA-1: {BT}{git_blob_sha1(data)}{BT}",
            "",
            f"{fence}{language}",
            text.rstrip("\n"),
            fence,
            "",
            "---",
            "",
        ])
    return "\n".join(lines).rstrip() + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--write", action="store_true", help="Write the generated bundle.")
    mode.add_argument("--check", action="store_true", help="Fail if the checked-in bundle is stale.")
    args = parser.parse_args()
    try:
        generated = render_bundle()
    except (OSError, UnicodeDecodeError, json.JSONDecodeError, ValueError) as exc:
        print(f"Retrieval Gate build failed: {exc}", file=sys.stderr)
        return 1

    target = ROOT / BUNDLE_NAME
    if args.write:
        target.write_text(generated, encoding="utf-8", newline="\n")
        print(f"Generated {BUNDLE_NAME} ({len(generated.encode('utf-8'))} bytes).")
        return 0
    if not target.is_file():
        print(f"Retrieval Gate check failed: {BUNDLE_NAME} is missing.", file=sys.stderr)
        return 1
    if target.read_text(encoding="utf-8") != generated:
        print(f"Retrieval Gate check failed: {BUNDLE_NAME} is stale. Run python scripts/build_startup_bundle.py --write.", file=sys.stderr)
        return 1
    print(f"Retrieval Gate check passed: {BUNDLE_NAME} is current.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
