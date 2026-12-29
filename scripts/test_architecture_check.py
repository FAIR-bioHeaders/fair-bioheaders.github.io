"""The offline check of the /how-it-works/ diagrams (docs/architecture/check.py)."""
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class ArchitectureCheck(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.root = Path(scratch.name)
        for part in ('docs/architecture', 'images/architecture'):
            shutil.copytree(ROOT / part, self.root / part)

    def check(self):
        run = subprocess.run([sys.executable, self.root / 'docs/architecture/check.py'], capture_output=True, text=True)
        return run.returncode, run.stdout

    def test_images_match_their_text(self):
        self.assertEqual(self.check(), (0, 'images match their text (4 diagrams)\n'))

    def test_a_changed_text_or_image_is_noticed(self):
        for path in ('docs/architecture/result.mmd', 'images/architecture/result.png'):
            with self.subTest(path=path):
                file = self.root / path
                before = file.read_bytes()
                file.write_bytes(before + b'\n')
                code, out = self.check()
                file.write_bytes(before)  # before the assertions, so a failure cannot reach the next subtest
                self.assertEqual(code, 1)
                self.assertIn('result.png was not made from', out)


if __name__ == '__main__':
    unittest.main()
