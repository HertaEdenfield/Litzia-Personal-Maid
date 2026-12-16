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

    def test_outputs_are_deterministic_and_use_immutable_snapshot_paths(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            self.make_sources(root)
            first = builder.render_outputs(root)
            self.assertEqual(first, builder.render_outputs(root))
            self.assertIn("LITZIA_STARTUP_BUNDLE.md", first)
            snapshot_paths = [p for p in first if p.startswith("startup-bundles/")]
            self.assertEqual(len(snapshot_paths), 4)
            snapshot_ids = {p.split("/")[1] for p in snapshot_paths}
            self.assertEqual(len(snapshot_ids), 1)
            snapshot_id = next(iter(snapshot_ids))
            self.assertEqual(len(snapshot_id), 64)
            index = first[f"startup-bundles/{snapshot_id}/LITZIA_STARTUP_BUNDLE.md"]
            part00 = first[f"startup-bundles/{snapshot_id}/LITZIA_STARTUP_PART_00.md"]
            part01 = first[f"startup-bundles/{snapshot_id}/LITZIA_STARTUP_PART_01.md"]
            part02 = first[f"startup-bundles/{snapshot_id}/LITZIA_STARTUP_PART_02.md"]
            self.assertIn(snapshot_id, index)
            self.assertIn(f"startup-bundles/{snapshot_id}/LITZIA_STARTUP_PART_00.md", index)
            self.assertIn("CANONICAL_MANIFEST.json", part00)
            self.assertIn("STARTUP_PROTOCOL.md", part00)
            self.assertIn("SOURCE FILE: CANONICAL_SPEC.md", part01)
            self.assertIn("SOURCE FILE: machine.json", part02)
            self.assertIn(snapshot_id, first["LITZIA_STARTUP_BUNDLE.md"])
            self.assertNotIn("LITZIA_COMPACT.md", "".join(first.values()))

    def test_source_change_creates_a_new_immutable_snapshot(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            self.make_sources(root)
            first = builder.render_outputs(root)
            (root / "STARTUP_PROTOCOL.md").write_text("# Startup changed\n", encoding="utf-8")
            second = builder.render_outputs(root)
            first_id = next(p.split("/")[1] for p in first if p.startswith("startup-bundles/"))
            second_id = next(p.split("/")[1] for p in second if p.startswith("startup-bundles/"))
            self.assertNotEqual(first_id, second_id)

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
