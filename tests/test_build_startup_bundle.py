import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "build_startup_bundle.py"
SPEC = importlib.util.spec_from_file_location("litzia_bundle_builder", SCRIPT)
builder = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(builder)


class BundleBuilderTests(unittest.TestCase):
    def test_rejects_path_traversal(self):
        with self.assertRaises(ValueError):
            builder.safe_relative_path("../outside.md")

    def test_rejects_absolute_path(self):
        with self.assertRaises(ValueError):
            builder.safe_relative_path("/etc/passwd")

    def test_git_blob_hash_matches_known_empty_blob(self):
        self.assertEqual(builder.git_blob_sha1(b""), "e69de29bb2d1d6434b8b29ae775ad8c2e48c5391")

    def test_bundle_is_deterministic_and_contains_hashes(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "CANONICAL_MANIFEST.json").write_text(json.dumps({
                "persona_version": "1.0",
                "required_documents": [{"path": "CANONICAL_SPEC.md"}, {"path": "machine.json"}],
            }), encoding="utf-8")
            (root / "STARTUP_PROTOCOL.md").write_text("# Startup\n", encoding="utf-8")
            (root / "CANONICAL_SPEC.md").write_text("Versi kanonik: **1.0**\n", encoding="utf-8")
            (root / "machine.json").write_text(json.dumps({
                "version": "1.0", "reconstruction": {"files": ["CANONICAL_SPEC.md", "machine.json"]}
            }), encoding="utf-8")
            first = builder.render_bundle(root)
            self.assertEqual(first, builder.render_bundle(root))
            self.assertIn("## SOURCE FILE: STARTUP_PROTOCOL.md", first)
            self.assertIn("## SOURCE FILE: machine.json", first)
            self.assertIn("GitHub blob SHA-1:", first)
            self.assertNotIn("LITZIA_COMPACT.md", first)

    def test_rejects_persona_version_mismatch(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "CANONICAL_MANIFEST.json").write_text(json.dumps({
                "persona_version": "1.0",
                "required_documents": [{"path": "CANONICAL_SPEC.md"}, {"path": "machine.json"}],
            }), encoding="utf-8")
            (root / "STARTUP_PROTOCOL.md").write_text("# Startup\n", encoding="utf-8")
            (root / "CANONICAL_SPEC.md").write_text("Versi kanonik: **1.0**\n", encoding="utf-8")
            (root / "machine.json").write_text(json.dumps({
                "version": "2.0", "reconstruction": {"files": ["CANONICAL_SPEC.md", "machine.json"]}
            }), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Persona-version conflict"):
                builder.render_bundle(root)


if __name__ == "__main__":
    unittest.main()
