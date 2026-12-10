"""Familles d'erreurs trouvées sur un livre : réponses, incises, « ce », « y », « il y a », heures.

    python outils/test_familles.py
"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from langue import inverse  # noqa: E402
from langue.lexique import chercher  # noqa: E402
from langue.traducteur import Traducteur  # noqa: E402


class Familles(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.traducteur = Traducteur()

    def retour(self, phrase):
        traduction, notes = self.traducteur.traduire(phrase)
        self.assertEqual([], notes, traduction)
        return inverse.traduire(traduction)[0]

    def test_reponse_et_interpellation(self):
        self.assertEqual("Oui, l'homme.", self.retour("Oui, monsieur."))
        self.assertEqual("Non, l'homme.", self.retour("Non, monsieur."))

    def test_incise(self):
        self.assertEqual("Le juge dit.", self.retour("dit le juge."))
        self.assertEqual("Elle dit.", self.retour("dit-elle."))

    def test_ce(self):
        self.assertEqual("Cela est un homme.", self.traducteur and inverse.traduire(
            self.traducteur.traduire("C'est un homme.")[0])[0])

    def test_y_en(self):
        self.retour("J'y vais.")
        self.retour("Il en parle.")

    def test_pronom_objet(self):
        for phrase in ("Je l'espère.", "Il la regarde."):
            traduction, notes = self.traducteur.traduire(phrase)
            self.assertEqual([], notes, traduction)

    def test_ne_que_veut_dire_seulement(self):
        for phrase in ("Il n'a que deux amis.", "Je ne mange que du pain.", "Elle ne vient qu'à midi.",
                       "Il n'y a que des hommes."):
            traduction = self.traducteur.traduire(phrase)[0]
            self.assertNotIn("ʔ", traduction, phrase)
            self.assertIn(chercher("seulement")[0], traduction.lower(), f"{phrase} -> {traduction}")

    def test_negations_gardees(self):
        for phrase in ("Je n'ai point d'amis.", "N'êtes-vous pas mon ami ?", "Il ne savait que faire.",
                       "Il ne pouvait parler.", "Il commençait à ne plus comprendre."):
            traduction = self.traducteur.traduire(phrase)[0]
            self.assertIn("ʔ", traduction, f"{phrase} -> {traduction}")

    def test_il_y_a(self):
        traduction = self.traducteur.traduire("Il y a deux chats.")[0]
        self.assertIn("di ", traduction)
        self.assertIn("tuki", traduction.lower())

    def test_heures_et_minutes(self):
        self.assertIn("du-ga", self.traducteur.traduire("Il arriva à 8 heures 40.")[0])


if __name__ == "__main__":
    unittest.main()
