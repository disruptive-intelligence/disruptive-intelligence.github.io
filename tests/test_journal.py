import unittest
from datetime import date

from pathlib import Path
from scripts.journal import narration, long_narration


class JournalTests(unittest.TestCase):
    def test_long_editions(self):
        for day in range(15, 21):
            edition = date(2026, 12, day)
            source = Path(f"docs/veille/2026/12/{edition}.md").read_text(encoding="utf-8")
            lines = long_narration(source, edition)
            self.assertEqual(len(lines), 20)
            self.assertTrue(lines[10].startswith("Cybersécurité."))
            self.assertNotIn("<!--", " ".join(lines))
            with self.assertRaises(ValueError):
                long_narration(source.replace("### ▸ ", "", 1), edition)

    def render(self, extra="", day="2026-12-15"):
        source = f"""---
date: 2026-12-15
kind: veille
{extra}
---
!!! abstract "L'essentiel"

    - L'UE se réunit.
    - La RDC.
    - **IA**.

## Tech
Autre sujet
"""
        return narration(source, date.fromisoformat(day))

    def test_journal(self):
        narration = self.render('journal_audio: "Un.\\nDeux.\\nTrois."')
        self.assertIn("trois points", narration[0])
        self.assertEqual(narration[1:], ["Un.", "Deux.", "Trois."])

    def test_fallback(self):
        for extra in ("", "journal_audio: Incomplet"):
            self.assertEqual(self.render(extra)[1:], ["L’Union européenne se réunit.",
                "La République démocratique du Congo.", "intelligence artificielle."])

    def test_date(self):
        with self.assertRaises(ValueError):
            self.render(day="2026-12-16")
