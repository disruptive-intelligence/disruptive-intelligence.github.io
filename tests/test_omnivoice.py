import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import yaml

from hooks import portal


class JournalOmniVoice(unittest.TestCase):
    def test_audio_cache_contract(self):
        def workflow(name):
            path = Path(".github/workflows") / (name + ".yml")
            return yaml.safe_load(path.read_text(encoding="utf-8"))

        source, pages = workflow("journal"), workflow("deploy")
        generation = source["jobs"]["prepare"]["steps"]
        publication = pages["jobs"]["build"]["steps"]

        def key_steps(steps):
            return next(step["run"].strip() for step in steps if step.get("id") == "edition")

        self.assertEqual(key_steps(generation), key_steps(publication))
        audio = next(s["with"] for s in publication if s.get("id") == "audio")
        target = source["jobs"]["assemble"]["steps"][-1]["with"]
        self.assertEqual(audio["path"], target["path"])
        self.assertEqual(audio["key"].split("$")[0], target["key"].split("$")[0])
        self.assertIn(source["name"], pages[True]["workflow_run"]["workflows"])

    def test_male_voice_and_chapters(self):
        with tempfile.TemporaryDirectory() as tmp:
            paths = [Path(tmp) / ("2026-12-20-louis" + suffix) for suffix in (".mp3", "-long.mp3")]
            paths[1].with_suffix(".txt").write_text("0 112.3 210 345", encoding="ascii")
            with patch.dict(portal.STATE, journal="veille/2026/12/2026-12-20.md", audio=paths):
                html = portal.journal_player(portal.STATE["journal"], "index.md")
                self.assertEqual(html.count("<audio"), 1)
                self.assertEqual(html.count("data-seek="), 4)
                self.assertIn("OmniVoice", html)
                self.assertNotIn("Estelle", html)
                for path in paths:
                    self.assertIn("audio/" + path.name, html)
