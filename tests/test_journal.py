import unittest
from datetime import date

from scripts.journal import narration


class JournalTests(unittest.TestCase):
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
