import unittest
import zipfile
from pathlib import Path
from scripts import build


class ReleaseTests(unittest.TestCase):
    def test_portable_prompts(self):
        build.check()
        for path in (build.EN, build.ZH):
            self.assertTrue(path.read_text("utf-8").startswith("# "))

    def test_archive_roundtrip(self):
        build.build()
        archive = build.ROOT / "dist/project-takeover.zip"
        first = archive.read_bytes()
        license_text = (build.ROOT / "LICENSE").read_text("utf-8")
        for prompt in (build.EN, build.ZH):
            packaged = (archive.parent / prompt.name).read_text("utf-8")
            self.assertTrue(packaged.startswith(prompt.read_text("utf-8")))
            self.assertIn(license_text, packaged)
        build.build()
        self.assertEqual(first, archive.read_bytes())
        with zipfile.ZipFile(archive) as z:
            self.assertEqual(len(z.namelist()), 9)
            for item in z.namelist():
                self.assertTrue(item.startswith("project-takeover/"))
                relative = Path(item).relative_to("project-takeover")
                self.assertNotIn("..", relative.parts)
                self.assertEqual(z.read(item).decode(), (build.ROOT / relative).read_text("utf-8"))

    def test_examples_have_reachable_counterexamples(self):
        from examples.replay import check_examples
        check_examples()
