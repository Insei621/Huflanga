"""Erreurs de traduction déjà corrigées : elles ne doivent pas revenir.

    python outils/test_traducteur.py
"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from langue import inverse  # noqa: E402
from langue.traducteur import Traducteur  # noqa: E402


class Corrections(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.traducteur = Traducteur()

    def verifier(self, phrase, retour):
        traduction, notes = self.traducteur.traduire(phrase)
        self.assertEqual([], notes, traduction)
        self.assertEqual(retour, inverse.traduire(traduction)[0], traduction)

    def test_verbe_mal_lu(self):
        self.verifier("Elle porte un bébé.", "Elle porte un bébé.")
        self.verifier("Le chat tue la souris.", "Le chat tue la souris.")
        self.verifier("La cloche sonne.", "La cloche sonne.")
        self.verifier("Tu l'aimes.", "Tu l'aimes.")

    def test_pronom_et_trait_d_union(self):
        self.verifier("Je veux manger avec toi.", "Je veux manger avec toi.")
        self.verifier("Mes grands-parents viennent chez nous.", "Mes grands-parents viennent chez nous.")

    def test_beaucoup_de_garde_le_nom(self):
        for phrase, quantite in (("Beaucoup de familles ont perdu leur maison.", "mupu FAme"),
                                 ("Elle boit beaucoup d'eau.", "mupu LApu")):
            traduction, notes = self.traducteur.traduire(phrase)
            self.assertIn(quantite, traduction)
            self.assertEqual([], notes)

    def test_regles_de_phase(self):
        self.verifier("Le ciel devient noir.", "Le ciel noircit.")
        self.assertTrue(self.traducteur.traduire("Mes jambes sont encore faibles.")[0].endswith("ǀe"))
        self.assertTrue(self.traducteur.traduire("Il a encore menti.")[0].endswith("ǀu"))
        self.assertIn("ʔe", self.traducteur.traduire("Je n'ai pas encore mangé.")[0])

    def test_un_peu(self):
        self.verifier("Ma mère pleure un peu.", "Ma mère pleure un peu.")


if __name__ == "__main__":
    unittest.main()
