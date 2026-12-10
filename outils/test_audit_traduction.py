"""Vérifie l'exclusion d'une racine dans l'audit.

    python outils/test_audit_traduction.py
"""
import hashlib
import sys
import unittest
from pathlib import Path

RACINE_PROJET = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RACINE_PROJET))
sys.path.insert(0, str(RACINE_PROJET / "outils"))

import audit_traduction as audit  # noqa: E402
from langue.lexique import COMPOSES, chercher  # noqa: E402


def empreintes():
    return {f.name: hashlib.sha256(f.read_bytes()).hexdigest() for f in (RACINE_PROJET / "langue" / "data").glob("*.csv")}


class Exclusion(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.traducteur = audit.Traducteur()

    def sans(self, nom, phrase):
        exclue = audit.trouver_racine(nom)
        avant, notes_avant = self.traducteur.traduire(phrase)
        with audit.sans_racine(self.traducteur, exclue):
            apres, notes_apres = self.traducteur.traduire(phrase)
        self.assertIn(exclue, audit.racines_de(avant), avant)
        return exclue, avant, apres, audit.comparer(avant, notes_avant, apres, notes_apres, exclue)

    def test_emploi_direct(self):
        exclue, _, apres, effets = self.sans("manger", "Le chat mange une pomme.")
        self.assertNotIn(exclue, audit.racines_de(apres))
        self.assertIn("approximation", dict(effets))

    def test_compose(self):
        self.assertEqual(COMPOSES["hôpital"]["parties"], ["sone", "mami"])     # guérir + maison
        exclue, _, apres, effets = self.sans("maison", "Mon père est à l'hôpital.")
        self.assertNotIn(exclue, audit.racines_de(apres), apres)
        self.assertTrue(effets)

    def test_candidats_de_remplacement(self):
        exclue = audit.trouver_racine("manger")
        with audit.sans_racine(self.traducteur, exclue):
            self.assertTrue(self.traducteur.voisins.cles)
            for mot in self.traducteur.voisins.cles:
                self.assertNotIn(exclue, chercher(mot), mot)

    def test_postposition_marquee_et_non_supprimee(self):
        _, _, apres, effets = self.sans("pour", "Je travaille pour mon père.")
        self.assertIn("«pour»", apres)
        self.assertIn("intraduisible", dict(effets))

    def test_mot_en_dur_signale(self):
        exclue, _, apres, effets = self.sans("pata", "Je me lave.")
        self.assertIn(exclue, audit.racines_de(apres), apres)
        self.assertIn("réapparition", dict(effets))

    def test_restauration(self):
        phrase = "Je mange pour vivre dans la maison."
        avant = self.traducteur.traduire(phrase)
        with self.assertRaises(RuntimeError):
            with audit.sans_racine(self.traducteur, audit.trouver_racine("manger")):
                raise RuntimeError
        self.assertEqual(avant, self.traducteur.traduire(phrase))

    def test_dictionnaire_intact(self):
        avant = empreintes()
        audit.rapport_exclusion("Les enfants boivent de l'eau.", self.traducteur, [audit.trouver_racine("eau")])
        self.assertEqual(avant, empreintes())

    def test_nom_propre_non_compte(self):
        # les syllabes d'un nom en API ne sont pas des racines ; seule la catégorie compte
        self.assertEqual(audit.racines_de("ǃ kaki LAma-wa"), {"lama"})

    def test_racine_inconnue(self):
        with self.assertRaises(ValueError):
            audit.trouver_racine("hôpital")


if __name__ == "__main__":
    unittest.main()
