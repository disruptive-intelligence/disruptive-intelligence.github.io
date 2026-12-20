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
        expected = ["Réseau", "Windows", "Cryptographie", "Active Directory",
                    "Pentest et sécurité défensive", "Linux", "Révision générale"]
        self.assertEqual(len(set(c[1] for c in cards)), len(cards))
        for card in cards:
            self.assertTrue((docs / portal.REVISION_DIR / (card[0] + ".md")).exists())
        previous = {}
        for i in range(28):
            day = date(2026, 12, 21) + timedelta(days=i)
            page, text = portal.daily_session(docs, cards, revisions, day)
            self.assertEqual(page, portal.DAILY)
            self.assertEqual(text.count("<details>"), 12)
            self.assertIn(f'data-day="{day}"', text)
            self.assertEqual(text.count("Réponse orale"), 6)
            self.assertEqual(text.count("Réponse détaillée"), 6)
            self.assertEqual(text.count(">À consolider</button>"), 6)
            plan = portal.study_plan(cards, day)
            self.assertEqual(plan["theme"], expected[i % 7])
            self.assertEqual(len(set(plan["default"])), 6)
            self.assertTrue(set(plan["pool"]).isdisjoint(plan["focus"]))
            self.assertEqual(set(plan["pool"] + plan["focus"]), set(range(len(cards))))
            if day.weekday() == 6:
                self.assertFalse(plan["focus"])
                self.assertEqual(len({cards[j][0] for j in plan["default"]}), 6)
            else:
                focus = set(plan["focus"][:4])
                self.assertEqual(len(focus), 4)
                self.assertEqual(focus, set(plan["default"][:4]))
                self.assertFalse(focus & previous.get(day.weekday(), set()))
                previous[day.weekday()] = focus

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
