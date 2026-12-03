import tempfile, unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import patchdiary

class PatchDiaryTests(unittest.TestCase):
    def test_next_context_contains_prior_patch(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            patchdiary.apply_patch(root, "Add the gate", ["app.py"])
            patchdiary.apply_patch(root, "Cover the gate", ["test_app.py"])
            text = patchdiary.next_context(root)
            self.assertIn("Add the gate", text)
            self.assertIn("test_app.py", text)

    def test_empty_repo_has_empty_context(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(patchdiary.next_context(Path(tmp)), "")

    def test_blank_summary_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                patchdiary.apply_patch(Path(tmp), " ", ["app.py"])

    def test_empty_file_list_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                patchdiary.apply_patch(Path(tmp), "Change", [])

if __name__ == "__main__":
    unittest.main()
