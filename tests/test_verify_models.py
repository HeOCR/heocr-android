import hashlib
import json
from pathlib import Path
import tempfile
import unittest

from tools.verify_models import verify


class ModelVerificationTest(unittest.TestCase):
    def test_accepts_only_expected_bytes(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            data = b"invented model fixture"
            manifest = root / "manifest.json"
            manifest.write_text(json.dumps({"models": [{"name": "fixture", "file": "fixture.bin", "size": len(data), "sha256": hashlib.sha256(data).hexdigest()}]}))
            self.assertTrue(verify(root, manifest))
            (root / "fixture.bin").write_bytes(data)
            self.assertEqual(verify(root, manifest), [])
            (root / "fixture.bin").write_bytes(b"x" * len(data))
            self.assertTrue(verify(root, manifest))
            (root / "fixture.bin").write_bytes(data + b"x")
            self.assertTrue(verify(root, manifest))

    def test_manifest_has_all_five_unique_models(self):
        root = Path(__file__).resolve().parents[1]
        entries = json.loads((root / "models/manifest.json").read_text())["models"]
        self.assertEqual({entry["name"] for entry in entries}, {"heocr_modern_measured", "ppocrv5_mobile_det", "heocr_lines_modern", "order", "uvdoc_flat_int8"})
        self.assertEqual(len({entry["file"] for entry in entries}), 5)


if __name__ == "__main__":
    unittest.main()
