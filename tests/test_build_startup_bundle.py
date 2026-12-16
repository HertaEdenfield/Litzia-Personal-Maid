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

    def make_sources(self, root):
        (root / "CANONICAL_MANIFEST.json").write_text(json.dumps({
            "persona_version": "1.0",
            "required_documents": [{"path": "CANONICAL_SPEC.md"}, {"path": "machine.json"}],
        }), encoding="utf-8")
        (root / "STARTUP_PROTOCOL.md").write_text("# Startup\n", encoding="utf-8")
        (root / "CANONICAL_SPEC.md").write_text("Versi kanonik: **1.0**\n", encoding="utf-8")
        (root / "machine.json").write_text(json.dumps({
            "version": "1.0", "reconstruction": {"files": ["CANONICAL_SPEC.md", "machine.json"]}
        }), encoding="utf-8")

    def test_outputs_are_deterministic_and_preserve_document_boundaries(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            self.make_sources(root)
            first = builder.render_outputs(root)
            self.assertEqual(first, builder.render_outputs(root))
            self.assertEqual(set(first), {
                "LITZIA_STARTUP_BUNDLE.md",
                "LITZIA_STARTUP_PART_00.md",
                "LITZIA_STARTUP_PART_01.md",
                "LITZIA_STARTUP_PART_02.md",
            })
            self.assertIn("STARTUP_PROTOCOL.md", first["LITZIA_STARTUP_PART_00.md"])
            self.assertIn("CANONICAL_MANIFEST.json", first["LITZIA_STARTUP_PART_00.md"])
            self.assertIn("SOURCE FILE: CANONICAL_SPEC.md", first["LITZIA_STARTUP_PART_01.md"])
            self.assertIn("SOURCE FILE: machine.json", first["LITZIA_STARTUP_PART_02.md"])
            self.assertIn("LITZIA_STARTUP_PART_00.md", first["LITZIA_STARTUP_BUNDLE.md"])
            self.assertIn("must separately open all listed part URLs", first["LITZIA_STARTUP_BUNDLE.md"])
            self.assertNotIn("LITZIA_COMPACT.md", "".join(first.values()))

    def test_rejects_persona_version_mismatch(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            self.make_sources(root)
            machine = json.loads((root / "machine.json").read_text(encoding="utf-8"))
            machine["version"] = "2.0"
            (root / "machine.json").write_text(json.dumps(machine), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Persona-version conflict"):
                builder.render_outputs(root)


if __name__ == "__main__":
    unittest.main()
