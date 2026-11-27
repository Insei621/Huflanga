# Langue construite

Une langue construite où **chaque fonction grammaticale est un paramètre discret porté par un trait phonétique** : un mot se lit comme une trame de données, et chaque son y porte un champ. Le temps, l'aspect, le mode, la personne et le rôle se décodent par des grilles, sans aucune forme irrégulière.

```
kakin-pi        il mangea           (racine kaki « manger » + -n « il » + pi « passé, perfectif »)
kakin-xo        il aura mangé       (x = futur, avant la référence ; o = accompli)
kakin-pi-le     il aurait mangé, paraît-il
```

La langue vise une « moyenne mondiale » : ses choix suivent les tendances majoritaires des langues du monde, en comptant **une voix par langue**. Elle est SOV, sans articles, et sa grille de base fait 5 voyelles × 12 consonnes. Elle privilégie la **robustesse à l'oreille** : seuls les traits qu'on distingue bien dans le bruit portent du sens, et une erreur produit de préférence un mot impossible plutôt qu'un autre mot valide.

> Statut : **v0.1**, en cours de conception. La grammaire de base est complète et testée à l'écoute. Le lexique compte 500 racines et environ 300 composés et synonymes.

## Principes

1. **Une fonction = un axe indépendant.** Temps, aspect, antériorité, mode et source de l'information se combinent librement.
2. **Expressivité maximale.** Toute fonction attestée dans les langues du monde doit pouvoir s'exprimer.
3. **Compression à la Huffman.** Les fonctions fréquentes reçoivent les marques les plus courtes, et la valeur par défaut ne se prononce pas.
4. **Robustesse avant densité.** Peu de niveaux par trait, comme une constellation QAM, et de la redondance volontaire.
5. **Des règles, pas des listes.** Tout se déduit des grilles.

## Aperçu

| Élément | Règle | Exemple |
| --- | --- | --- |
| Syllabes | CV uniquement (+ -n de la 3e personne) | ka, ti, mu |
| Verbe | racine + personne + temps/aspect + source/mode | *kaki-pa-ka* = je mangerai |
| Nom | racine + rôle (consonne) + nombre (voyelle), toujours 3 syllabes | *tiju-la* = le fruit (objet) |
| Lieux | grille 3 × 3 : intérieur, surface, proximité × être, aller, venir | *mami-fa* = (entrer) dans la maison |
| Ordre | sujet, lieu, objet, verbe | *pelu-wa mami-pa tiju-la kakin* |
| Canaux spéciaux | un son hors grille = une seule catégorie | consonnes voisées = nombres, ʔ = négation, clics = particules |

La spécification complète se trouve dans [docs/specification.md](docs/specification.md), et le lexique dans [docs/lexique.md](docs/lexique.md).

## Outils

| Outil | Fichier | À quoi il sert | Prérequis |
| --- | --- | --- | --- |
| Atelier | `web/atelier.html` | construire un verbe, un nom ou un nombre ; décoder une phrase mot par mot | un navigateur |
| Page d'écoute | `web/ecoute.html` | entendre les sons et faire les tests d'écoute dans le bruit | un navigateur |
| Traducteur | `langue/interface.py` (fenêtre dans le navigateur) ou `langue/traducteur.py` (ligne de commande) | traduire dans les deux sens (français ↔ langue) et prononcer, hors ligne | Python, spaCy, espeak-ng |
| Générateur de lexique | `langue/generer_lexique.py` | attribuer les racines aux concepts | Python |

Les deux pages web sont autonomes : il suffit de les ouvrir dans un navigateur. On peut aussi les publier avec GitHub Pages.

### Installation (traducteur)

```bash
pip install -r requirements.txt
python -m spacy download fr_core_news_lg    # ~550 Mo ; version légère : fr_core_news_md (~45 Mo)
```

Pour la voix, il faut **espeak-ng** :

- **Windows** : le `.msi` sur https://github.com/espeak-ng/espeak-ng/releases
- **macOS** : `brew install espeak-ng`
- **Linux** : `sudo apt install espeak-ng`

### Utilisation

**Raccourcis** : double-cliquer sur `Traducteur.bat` (onglet Traduire) ou `Construire.bat` (onglet Construire) à la racine du dossier. La fenêtre noire qui s'ouvre fait tourner le traducteur : la fermer l'arrête. Si le traducteur tourne déjà, le raccourci ouvre simplement la page.

**Onglet Construire** : on fabrique une phrase case par case, dans l'ordre de la langue (sujet, moment, lieu, objet, négation, verbe), avec une frise pour placer la référence et l'action dans le temps. À l'inverse, « Décomposer une phrase » remplit les cases à partir d'une phrase de la langue, pour voir quels réglages l'ont produite ; « Ouvrir dans Construire », sous une traduction, fait la même chose. En ligne de commande : `python -m langue.decomposer "phrase"`.

**Exemples** : `web/exemples.html` (double-clic, ou lien « Exemples » dans l'interface) montre toutes les formulations de la langue avec leur traduction : les 45 temps de la trame A sur des frises, la source et le mode, les personnes, et des séries où un seul trait change le sens. Elle se régénère avec `python outils/page_exemples.py`.

**Avec l'interface**, depuis la racine du dépôt :

```bash
python -m langue.interface
```

Le navigateur s'ouvre sur `http://localhost:8765`. On tape une phrase, en français ou dans la langue (le sens est détecté, ou se choisit dans la liste), on clique sur Traduire (ou Ctrl + Entrée), puis sur Écouter. Sous la traduction, **« Comment la phrase est traduite »** surligne chaque fonction de la phrase (sujet, objet, verbe, lieu, temps, négation, subordonnée…) avec la même couleur en français et dans la langue ; survoler une partie allume son équivalent, et un tableau explique chaque choix (« trame -la : objet, singulier », « -ka : futur »…). « Décoder dans l'atelier » ouvre l'analyse mot par mot, et l'historique garde les traductions de la session. Tout reste sur ton ordinateur : c'est un petit serveur local, sans aucune dépendance en plus.

**En ligne de commande** :

```bash
python -m langue.traducteur "Mon frère mangera une pomme."
#   ripa-ka wili-wa ve tiju-la kakin-ka

python -m langue.traducteur --muet "Elle m'a dit qu'il pleuvrait demain."
#   rexa-wa ripa-sa ʘ nowa-ta wutin-ma pali-la talun-pi

python -m langue.traducteur "ripa-ka ʘ ǃ mimi LAma-la lanun VE towu-wa tukin."
#   J'ai un chat qui s'appelle Mimi.
#   (ripa-ka[moi.chez/de.sg] ʘ[⟨prop.] … tukin[exister.il.présent.neutre])

python -m langue.traducteur --inverse "..."   # force langue -> français ; --fr force l'autre sens
python -m langue.traducteur          # mode interactif
```

Le sens est détecté tout seul : clics, ʔ ou ŋ, ou une majorité de mots qui se décodent, et c'est la langue ; des accents français, et c'est du français.

Le son est aussi enregistré dans `derniere_phrase.wav`. Les lignes `!` signalent ce qui n'a pas été traduit.

spaCy n'est utilisé que pour **analyser** le français (nature, fonction, temps, personne de chaque mot). La traduction applique uniquement les règles de la spécification. Un mot absent du lexique est remplacé par le mot connu le plus proche par le sens (vecteurs du modèle `fr_core_news_lg`), et une ligne `!` le signale.

Le sens inverse (`langue/inverse.py`) n'utilise pas spaCy : il découpe chaque mot en syllabes, le décode par les grilles, analyse la phrase (le verbe ferme la proposition, ʘ ouvre les propositions enchâssées), puis produit le français avec un petit conjugueur (`langue/conjugaison.py`). Il donne aussi une glose mot à mot.

### Ajouter des mots

Les racines de 2 syllabes, avec au moins 2 traits de différence entre deux racines, plafonnent vers 540, et il en reste une centaine de libres. Elles sont réservées aux concepts fréquents. Tout le reste se forme par **composition**, avec la grammaire existante.

**Un composé ou un synonyme** : une ligne dans `langue/data/composes.csv` (`mot,composition,classe,genre`). La composition liste des mots du lexique séparés par `+` : les premiers servent d'épithètes (ou d'adverbes devant un verbe), le dernier porte la trame et l'accent. Les particules ǁa (causatif) et ǀ… (phase) peuvent suivre un verbe.

```
aube,début+jour,nom,f           -> lajo PIti-ta = à l'aube
enseigner,apprendre+ǁa,verbe,   -> jaji-pa ǁa = j'enseigne (je fais apprendre)
regarder,voir,verbe,            -> simple synonyme de maka
```

Les deux sens de traduction lisent ce fichier : « lajo PIti-ta » redevient « l'aube ».

**Une nouvelle racine** (concept fréquent seulement) :

1. Ajouter une ligne à la fin de `langue/data/concepts.csv` (rang, concept, classe, genre).
2. `python -m langue.generer_lexique` : le générateur est incrémental, les racines existantes ne bougent pas. `--tout` repart de zéro.
3. `python outils/construire.py` (met à jour l'atelier et `docs/lexique.md`)

Pour regénérer la page d'écoute après un changement de sons : `python outils/page_ecoute.py` (il faut espeak-ng et ffmpeg).

## Structure

```
docs/
  specification.md     grammaire complète
  lexique.md           lexique (généré)
langue/
  interface.py         interface locale du traducteur (navigateur)
  traducteur.py        français -> langue (et choix du sens)
  inverse.py           langue -> français
  conjugaison.py       conjugueur français (pour inverse.py)
  lexique.py           lexique partagé : racines, composés, sens proche
  synth.py             synthèse vocale (espeak-ng + clics synthétiques)
  generer_lexique.py   attribution des racines
  data/
    concepts.csv       concepts classés par fréquence
    lexique.csv        racines (généré)
    composes.csv       composés et synonymes (à la main)
outils/
  construire.py        reconstruit web/atelier.html et docs/lexique.md
  page_ecoute.py       reconstruit web/ecoute.html
web/
  atelier.html         construire / décoder (généré)
  ecoute.html          écoute et tests (généré)
  src/                 modèles des deux pages
```

## Limites connues

- **Traducteur** : spaCy, entraîné sur de la presse, se trompe encore sur certaines phrases. Le traducteur répare les erreurs les plus fréquentes : nom propre en tête de phrase, verbe lu comme nom ou adjectif (« le vent souffle »), « j'irai voir », « je serai content ». Le passé simple des récits (« Pierre mangea », « ils vinrent ») est reconnu à sa forme et rendu par *-pi*. Il reste fragile sur la poésie et les phrases longues, et sur les formes qui existent à deux temps (« il vit » : vivre au présent ou voir au passé simple).
- **Noms propres** : écrits en API selon les règles de lecture du français (Mathieu → matjø). Un nom étranger est donc approximatif. La relecture retrouve la graphie d'origine seulement pour les noms traduits pendant la même session.
- **Sens inverse** : la langue n'a pas d'article. La relecture devine : un pluriel objet nommé pour la première fois devient « des », un nom déjà cité « les », et « de » après une négation. Un composé est relu comme le mot qu'il désigne (*lajo PIti* = l'aube), et une note signale qu'il peut se lire mot à mot. Sans majuscules d'accent, les relatives sont plus difficiles à repérer.
- **Ambiguïté de la langue** : *X-ka … tukin* veut dire à la fois « X a … » et « … est chez / sur X ». « Mes amis sont à la maison » (*ripa-ka sapa-wi mami-ta tuki-ki*) se relit donc « J'ai des amis à la maison ». C'est une question pour la spécification, pas pour le traducteur.
- **Voix** : espeak-ng avec une voix finnoise (la seule qui possède tous les sons), et des clics synthétisés à la main. C'est robotique, mais suffisant pour juger si les sons se distinguent. Les sons API des noms propres sont rapprochés des sons finnois.
- **Lexique** : le classement par fréquence est approximatif. La prochaine version doit utiliser de vraies listes de fréquence, une par langue.

## Feuille de route

- [ ] Lexique « une voix par langue » à partir de listes de fréquence dans de nombreuses langues
- [ ] Continuer les traductions pour trouver les trous de la grammaire
- [ ] Voix plus naturelle

## Licence

MIT, voir [LICENSE](LICENSE).
