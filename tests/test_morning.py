import re
import unittest
from datetime import date, timedelta
from pathlib import Path
from unittest.mock import patch

from hooks import portal


class MorningTests(unittest.TestCase):
    def test_rotation(self):
        docs = Path("docs")
        cards = portal.load_yaml(Path("data/revision-jour.yml"), [])
        revisions = portal.load_revisions(docs, [])
        previous = None
        seen = set()
        for i in range(18):
            day = date(2026, 12, 20) + timedelta(days=i)
            page, text = portal.daily_session(docs, cards, revisions, day)
            self.assertEqual(page, portal.DAILY)
            self.assertEqual(text.count("<details>"), 12)
            self.assertIn(f'data-day="{day}"', text)
            self.assertEqual(text.count("Réponse orale"), 6)
            self.assertEqual(text.count("Réponse détaillée"), 6)
            self.assertNotIn("entretien", text.lower())
            pair = set(re.findall(r"<h2>0[1-6] · (.*?)</h2>", text))
            self.assertEqual(len(pair), 6)
            if previous:
                self.assertFalse(pair & previous)
            previous = pair
            seen.update(pair)
        self.assertEqual(len(seen), len(cards))

    def test_tracks_are_independent(self):
        brief = "veille/2026/12/2026-12-20.md"
        with patch.dict(portal.STATE, journal=brief, audio=[Path("2026-12-20.mp3")]):
            html = portal.journal_player(brief, "index.md")
            self.assertEqual(html.count("<audio"), 1)
            self.assertNotIn("-long.mp3", html)
            self.assertFalse(portal.journal_player("old.md", "index.md"))
            portal.STATE["audio"].append(Path("2026-12-20-long.mp3"))
            html = portal.journal_player(brief, brief)
            self.assertEqual(html.count("<audio"), 1)
            self.assertEqual(html.count("<option"), 2)
            self.assertIn("-long.mp3", html)
