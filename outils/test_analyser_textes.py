"""Vérifie que les choix de a_decider.csv sont appliqués sans risque (sur des copies).

    python outils/test_analyser_textes.py
"""
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import analyser_textes as a  # noqa: E402


def ligne(mot, composition, decision, classe="verbe"):
    return {"mot": mot, "composition": composition, "classe": classe, "genre": "", "decision": decision}


class Choix(unittest.TestCase):
    def setUp(self):
        self.dossier = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.dossier)
        self.composes = self.dossier / "composes.csv"
        self.composes.write_text("mot,composition,classe,genre,source\n", encoding="utf-8")
        self.choix = self.dossier / "a_decider.csv"

    def integrer(self, *lignes):
        a.ecrire_decisions(self.choix, lignes)
        return a.integrer_choix(self.choix, composes=self.composes, sauvegardes=self.dossier / "s")

    def test_oui_non_vide(self):
        ajoutes, problemes = self.integrer(ligne("zzun", "foie+corne+lac", "o"), ligne("zzdeux", "lac+corne+foie", "n"),
                                           ligne("zztrois", "foie+lac+corne", ""))
        self.assertEqual((["zzun"], []), (ajoutes, problemes))
        self.assertIn("zzun,foie+corne+lac,verbe", self.composes.read_text(encoding="utf-8"))
        self.assertEqual(["zzdeux", "zztrois"], [l["mot"] for l in a.lire_csv(self.choix)])
        self.assertEqual(1, len(list((self.dossier / "s").iterdir())))

    def test_composition_ecrite_a_la_main(self):
        ajoutes, _ = self.integrer(ligne("zzun", "", "foie+corne+lac"))
        self.assertEqual(["zzun"], ajoutes)

    def test_compose_cite_est_developpe(self):
        self.integrer(ligne("zzun", "repos+foie+lac", "o", "nom"))
        composition = self.composes.read_text(encoding="utf-8").splitlines()[1].split(",")[1]
        self.assertTrue(all(a.norm(p) in a.LEX for p in composition.split("+")), composition)

    def test_refuse_racine_inconnue_et_doublon(self):
        ajoutes, problemes = self.integrer(ligne("zzun", "truc+bidule", "o"), ligne("zzdeux", "foie+corne+lac", "o"),
                                           ligne("zztrois", "foie+corne+lac", "o"), ligne("zzquatre", "", "o"))
        self.assertEqual(["zzdeux"], ajoutes)
        self.assertEqual(3, len(problemes))
        self.assertEqual(3, len(a.lire_csv(self.choix)))      # rien n'est perdu


if __name__ == "__main__":
    unittest.main()
