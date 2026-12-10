[Accueil](Accueil.md) · [Prononciation](Prononciation.md) · [Phonologie](Phonologie.md) · [Le verbe](Le-verbe.md) · [Le nom](Le-nom.md) · [La phrase](La-phrase.md) · [Nombres](Nombres.md) · [Lexique](Lexique.md) · [Exemples](Exemples.md) · [Avantages](Avantages.md) · [Couverture](Couverture.md) · [Décisions](Decisions.md) · [Outils](Outils.md)

# Outils

| Outil | Fichier | À quoi il sert | Prérequis |
| --- | --- | --- | --- |
| Traducteur | `Traducteur.bat`, `langue/interface.py` | traduire dans les deux sens et prononcer ; voir comment chaque fonction est traduite | Python, spaCy, espeak-ng |
| Construire | `Construire.bat` (onglet de l'interface) | fabriquer une phrase case par case, dans l'ordre de la langue ; retrouver les réglages d'une phrase | idem |
| Exemples | `web/exemples.html` | toutes les formulations, avec la nuance de sens | un navigateur |
| Constellation | `web/constellation.html` | les 60 syllabes comme une constellation QAM, avec un curseur de bruit | un navigateur |
| Page d'écoute | `web/ecoute.html` | entendre les sons, tests d'écoute dans le bruit | un navigateur |
| Générateur de lexique | `langue/generer_lexique.py` | attribuer les racines aux concepts | Python |

## Installation

```bash
pip install -r requirements.txt
python -m spacy download fr_core_news_lg    # ~550 Mo ; version légère : fr_core_news_md (~45 Mo)
```

Pour la voix, il faut **espeak-ng** : le `.msi` sur https://github.com/espeak-ng/espeak-ng/releases (Windows),
`brew install espeak-ng` (macOS), `sudo apt install espeak-ng` (Linux).

Voix naturelle (facultatif, recommandé) : **Piper**, une voix neuronale finnoise qui tourne hors ligne.

```bash
pip install piper-tts
# la voix (~63 Mo), à mettre dans langue/data/externe/voix/ (dossier non versionné)
curl -L -o langue/data/externe/voix/fi_FI-harri-medium.onnx https://huggingface.co/rhasspy/piper-voices/resolve/main/fi/fi_FI/harri/medium/fi_FI-harri-medium.onnx
curl -L -o langue/data/externe/voix/fi_FI-harri-medium.onnx.json https://huggingface.co/rhasspy/piper-voices/resolve/main/fi/fi_FI/harri/medium/fi_FI-harri-medium.onnx.json
```

Si Piper ou la voix manque, `langue/synth.py` reprend espeak-ng tout seul. Pour forcer espeak :
variable d'environnement `HUFLANGA_VOIX=espeak`.

## Le traducteur

**Raccourcis** : double-cliquer sur `Traducteur.bat` (onglet Traduire) ou `Construire.bat` (onglet Construire) à la
racine du dossier. La fenêtre noire qui s'ouvre fait tourner le traducteur : la fermer l'arrête. Si le traducteur
tourne déjà, le raccourci ouvre simplement la page. Sans raccourci : `python -m langue.interface`.

- **Traduire** : une phrase en français ou dans la langue (le sens est détecté). Sous la traduction, « Comment la
  phrase est traduite » surligne chaque fonction avec la même couleur dans les deux langues, et un tableau explique
  chaque choix. « Ouvrir dans Construire » montre les réglages de la phrase.
- **Construire** : les cases dans l'ordre de la langue (sujet, moment, lieu, objet, négation, verbe), une frise
  pour placer la référence et l'action, les propositions « quand », « si », « que », « parce que », « pour », les
  relatives, les noms propres. « Décomposer une phrase » fait l'inverse : il remplit les cases à partir d'une
  phrase.

**En ligne de commande** :

```bash
python -m langue.traducteur "Mon frère mangera une pomme."     # ripa-ka wili-wa ve tiju-la kakin-ka
python -m langue.traducteur "ripa-ka ʘ ǃ mimi LAma-la lanun VE towu-wa tukin."   # J'ai un chat qui s'appelle Mimi.
python -m langue.decomposer "hi ǃ lermite KOwe-ka mami-fa losi SUje-pa-ni-wi"   # réglages de la phrase
```

spaCy n'est utilisé que pour **analyser** le français ; la traduction applique uniquement les règles de la
langue. Un mot absent du lexique est remplacé par le mot connu le plus proche par le sens, et une note le signale.
Le sens inverse (`langue/inverse.py`) n'utilise pas spaCy : il décode chaque mot par les grilles.

## Ajouter des mots

Les racines de 2 syllabes plafonnent vers 540 et sont réservées aux concepts fréquents. Tout le reste se forme par
**composition** : une ligne dans `langue/data/composes.csv` (`mot,composition,classe,genre`).

```
aube,commencer+jour,nom,f           -> kosa PIti-ta = à l'aube
enseigner,apprendre+ǁa,verbe,   -> jaji-pa ǁa = j'enseigne (je fais apprendre)
regarder,voir,verbe,            -> simple synonyme de maka
```

Puis `python outils/construire.py` (lexique) et `python outils/page_exemples.py` (exemples).

**Une nouvelle racine** (concept fréquent seulement) : une ligne à la fin de `langue/data/concepts.csv`, puis
`python -m langue.generer_lexique` (incrémental : les racines existantes ne bougent pas ; ne jamais utiliser
`--tout`), puis `python outils/construire.py`.

## Compléter le lexique à partir des mots fréquents

1. `python outils/manquants.py 3000` : cherche les 3000 mots français les plus fréquents absents du lexique (la
   fréquence vient de l'ordre des vecteurs spaCy, rien n'est téléchargé) et écrit `langue/data/propositions.csv`.
   Colonne « source » :
   - **dérivé** : même racine qu'un mot du lexique (*rencontre* ← rencontrer, *rapidement* ← rapide), presque
     toujours juste, mais à vérifier (*parlement* ← parler est faux) ;
   - **dérivé ?** : nom court tiré d'un verbe (*saut* ← sauter, mais *coup* ← couper est faux) ;
   - **sens proche** : le mot du lexique le plus proche par le sens (*démontrer* → prouver), à vérifier ;
   - **composition proposée** : la paire de racines dont le sens combiné approche le mot (*centre* = ville + milieu),
     avec deux autres idées dans la colonne « autres » ; une piste, souvent à corriger ;
   - **à composer** : aucune piste trouvée.
2. Ouvrir le fichier dans un tableur et remplir la colonne **decision** : `o` pour accepter la proposition, une
   composition (`aller+outil`) pour en mettre une autre, rien pour passer.
3. `python outils/integrer.py --essai` pour voir ce qui serait ajouté, puis `python outils/integrer.py` pour
   l'ajouter (chaque ligne est vérifiée ; les lignes ajoutées sortent du fichier).
4. `python outils/construire.py` et `python outils/page_exemples.py`.

## Régénérer les pages

| Commande | Met à jour |
| --- | --- |
| `python outils/construire.py` | `wiki/Lexique.md` |
| `python outils/page_exemples.py` | `wiki/Exemples.md`, `wiki/Avantages.md`, `web/exemples.html` |
| `python outils/page_ecoute.py` | `web/ecoute.html` (il faut espeak-ng et ffmpeg) |

## Structure du dossier

```
wiki/                  ce wiki (Lexique, Exemples, Avantages : générés)
langue/
  interface.py         interface locale (Traduire, Construire)
  traducteur.py        français -> langue
  inverse.py           langue -> français
  decomposer.py        phrase -> réglages de Construire
  horaires.py          heures, jours, dates, style télégraphique
  conjugaison.py       conjugueur français
  lexique.py           lexique partagé, noms propres en API
  synth.py             synthèse vocale (Piper, espeak-ng en secours)
  generer_lexique.py   attribution des racines
  data/                concepts, racines, composés
outils/                générateurs de pages
web/                   pages autonomes (écoute, exemples)
```

## Limites connues

- **Traducteur** : spaCy se trompe encore sur certaines phrases ; le traducteur répare les erreurs fréquentes
  (nom propre en tête, verbe lu comme nom, « j'irai voir », passé simple…). Il reste fragile sur la poésie, les
  phrases longues et les formes qui existent à deux temps (« il vit » : vivre ou voir).
- **Noms propres** : la transcription en API suit les règles de lecture du français ; un nom étranger est approximatif.
- **Sens inverse** : sans articles dans la langue, la relecture devine « des » / « les » / « de ».
- **Voix** : Piper (voix neuronale finnoise). Le finnois n'a ni `w`, ni `x`, ni `ʔ` : ils sont rendus par `v`, `h` et
  une attaque franche. Les clics sont synthétisés à part et collés entre les morceaux, ce qui coupe un peu la mélodie de
  la phrase. La négation reste dans le fil de la phrase, accentuée : c'est l'accent qui la fait monter (le ton haut n'est pas réglable avec Piper). Secours : espeak-ng, robotique.

## Tester la langue sur des textes (hors ligne)

| Raccourci | Ce qu'il fait |
| --- | --- |
| `Analyser textes.bat` | traduit les textes du dossier `textes/` et écrit dans `resultats/` les mots manquants à décider |
| `Ajouter mes choix.bat` | ajoute au lexique les mots acceptés dans `resultats/a_decider.csv` |
| `Chercher les erreurs.bat` | aller-retour sur `textes/` et `livres/`, liste les phrases suspectes dans `resultats/erreurs.md` |

- `python outils/audit_traduction.py --sans-racine MOT texte.txt` : retire une racine pour voir ce qui en dépend,
  sans toucher au dictionnaire.
- `python outils/obsidian.py` : régénère le graphe des mots pour Obsidian.
- Vérifications : `python outils/test_traducteur.py`, `test_familles.py`, `test_horaires.py`,
  `test_audit_traduction.py`, `test_analyser_textes.py`, `test_mepris.py`.
