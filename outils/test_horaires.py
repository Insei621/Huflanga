"""Heures, jours, dates et style télégraphique : aller et retour."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from langue import inverse                       # noqa: E402
from langue.traducteur import Traducteur        # noqa: E402

TR = Traducteur()


def aller_retour(phrase):
    lc = TR.traduire(phrase)[0]
    return lc, inverse.traduire(lc)[0]


class Horaires(unittest.TestCase):
    def verifier(self, cas):
        for phrase, retour in cas:
            with self.subTest(phrase):
                self.assertEqual(aller_retour(phrase)[1], retour)

    def test_heures(self):
        self.verifier([("Il est huit heures.", "Il est 8 heures."),
                       ("Il arriva à huit heures.", "À 8 heures, il est arrivé."),
                       ("Le train part à huit heures et quart.", "À 8 heures et quart, le train part."),
                       ("Il vint à midi et demi.", "À midi et demie, il est venu.")])

    def test_jours_et_dates(self):
        self.verifier([("Il viendra lundi.", "Lundi, il viendra."),
                       ("Nous partirons jeudi matin.", "Jeudi matin, nous partirons."),
                       ("Nous sommes lundi.", "Nous sommes lundi."),
                       ("Il est parti le 2 octobre.", "Le 2 octobre, il part."),
                       ("J'aime le lundi.", "J'aime le lundi.")])

    def test_les_sept_jours(self):
        for jour in ("lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"):
            with self.subTest(jour):
                self.assertEqual(aller_retour(f"Nous sommes {jour}.")[1], f"Nous sommes {jour}.")

    def test_adverbes_de_temps(self):
        for mot, fr in (("nula", "Maintenant"), ("nowa", "Demain"), ("kela", "Toujours")):
            for lc in (f"{mot}, kakin", f"{mot}-ta, kakin"):
                with self.subTest(lc):
                    self.assertEqual(inverse.traduire(lc)[0], f"{fr}, il mange.")
        self.assertNotIn("sur", inverse.traduire("raka-wa nula-ta kakin")[0])
        self.assertEqual(inverse.traduire("kiwa nipa-ta, kakin")[0], "Bientôt, il mange.")

    def test_telegraphique(self):
        lc, fr = aller_retour("Quitté Londres, mercredi 2 octobre, 8 heures 45 soir.")
        self.assertEqual(fr, "Mercredi 2 octobre à 8 heures 45 du soir, on est parti Londres.")
        self.assertIn("laka PIti-ta", lc)      # mercredi = enfant + jour

    def test_durees_non_touchees(self):
        for phrase in ("Il a marché huit heures.", "Il est parti avant huit heures.",
                       "La ville est à deux heures de marche."):
            with self.subTest(phrase):
                self.assertNotIn("tome-ta", TR.traduire(phrase)[0])


if __name__ == "__main__":
    unittest.main()
