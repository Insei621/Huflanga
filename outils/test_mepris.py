"""Le tu de mépris (runa, verbe en -na) se lit en français avec une note."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from langue import inverse                       # noqa: E402
from langue.decomposer import decomposer        # noqa: E402


class Mepris(unittest.TestCase):
    def test_lecture(self):
        for lc, fr in (("runa-wa kaki-na", "Toi, tu manges."), ("kaki-na", "Tu manges."),
                       ("runi-wa kaki-ni", "Vous, vous mangez.")):
            with self.subTest(lc):
                traduction, notes, _ = inverse.traduire(lc)
                self.assertEqual(traduction, fr)
                self.assertTrue(any("mépris" in n for n in notes))

    def test_pas_de_note_pour_tu_ordinaire(self):
        self.assertFalse(any("mépris" in n for n in inverse.traduire("kaki-ta")[1]))

    def test_decomposer(self):
        self.assertEqual(decomposer("kaki-na")[0]["pers"], "na")


if __name__ == "__main__":
    unittest.main()
