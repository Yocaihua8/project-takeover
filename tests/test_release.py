import hashlib
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest.mock import patch

from scripts import build


class ReleaseTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.temp = Path(tmp.name).resolve()

    def test_portable_prompts(self):
        build.check()
        for path in (build.EN, build.ZH):
            self.assertTrue(path.read_text("utf-8").startswith("# "))

    def test_links_cannot_swallow_instructions(self):
        path = self.temp / "SKILL.md"
        (self.temp / "references").mkdir()
        doc = self.temp / "references/guide.md"
        doc.write_text("## Topic\n\nTest case.", "utf-8")
        link = "[details](references/guide.md)"
        heading = "---\nname: project-takeover\nlicense: LicenseRef-MITNC-1.0\ndescription: test\n---\n# Task\n"
        with patch.object(build, "ROOT", self.temp):
            path.write_text(heading + "Read only.\n" + link + "\nNo installs.", "utf-8")
            self.assertEqual(build.render(), "# Task\nRead only.\n### Topic\n\nTest case.\nNo installs.\n")
            for version in ("No edits. " + link, link + " No edits.", link + link,
                            link + "\n" + link, "missing"):
                with self.subTest(version=version), self.assertRaises(ValueError):
                    path.write_text(heading + version, "utf-8")
                    build.render()

    def test_metadata_lookalikes_are_rejected(self):
        source = (build.ROOT / "SKILL.md").read_text("utf-8")
        with patch.object(build, "ROOT", self.temp):
            for wrong in ("name: project-takeover-copy", "x-name: project-takeover",
                          "name: project-takeover\nname: copy"):
                (self.temp / "SKILL.md").write_text(source.replace("name: project-takeover", wrong), "utf-8")
                with self.subTest(name=wrong), self.assertRaisesRegex(ValueError, "name|metadata"):
                    build.render()

    def test_archive_roundtrip(self):
        sums = build.build(self.temp)
        archive = self.temp / "project-takeover.zip"
        first = archive.read_bytes()
        license_text = (build.ROOT / "LICENSE").read_text("utf-8")
        for prompt in (build.EN, build.ZH):
            packaged = (self.temp / prompt.name).read_text("utf-8")
            self.assertTrue(packaged.startswith(prompt.read_text("utf-8")))
            self.assertIn(license_text, packaged)
        self.assertEqual(sums, build.build(self.temp))
        self.assertEqual(first, archive.read_bytes())
        self.assertEqual(len(sums.splitlines()), 3)
        for line in (self.temp / "SHA256SUMS.txt").read_text().splitlines():
            digest, name = line.split("  ")
            self.assertEqual(hashlib.sha256((self.temp / name).read_bytes()).hexdigest(), digest)
        with zipfile.ZipFile(archive) as z:
            expected = {"project-takeover/" + name for name in build.bundle()}
            self.assertEqual(set(z.namelist()), expected)
            self.assertEqual(len(z.namelist()), len(expected))
            for guide in ("market", "outcomes", "correctness", "architecture", "research",
                          "agent-guidance", "experience", "verification"):
                member = f"project-takeover/references/{guide}.md"
                self.assertIn(member, z.namelist())
                heading = z.read(member).decode().splitlines()[0]
                self.assertEqual(build.render().splitlines().count("#" + heading), 1)
            for item in z.namelist():
                self.assertTrue(item.startswith("project-takeover/"))
                relative = Path(item).relative_to("project-takeover")
                self.assertNotIn("..", relative.parts)
                self.assertEqual(z.read(item).decode(), (build.ROOT / relative).read_text("utf-8"))

    def test_installed_drift_for_every_member(self):
        files = build.bundle()
        for name, data in files.items():
            path = self.temp / name
            path.parent.mkdir(exist_ok=True)
            path.write_bytes(data)
        self.assertEqual(build.check_installed(self.temp), len(files))
        for name, data in files.items():
            path = self.temp / name
            for mutation in (None, data + b" "):
                with self.subTest(name=name, missing=mutation is None):
                    if mutation is None:
                        path.unlink()
                    else:
                        path.write_bytes(mutation)
                    with self.assertRaisesRegex(ValueError, name):
                        build.check_installed(self.temp)
                    if mutation is None:
                        self.assertFalse(path.exists())
                    else:
                        self.assertEqual(path.read_bytes(), mutation)
                    path.write_bytes(data)
        (self.temp / "references/stale.md").write_text("old")
        with self.assertRaisesRegex(ValueError, "stale"):
            build.check_installed(self.temp)

    def test_examples_have_reachable_counterexamples(self):
        from examples.replay import check_examples
        check_examples()
