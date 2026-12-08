# Huflanga

*Nommée d'après David Huffman, dont le codage inspire sa compression : les fonctions fréquentes ont les marques les plus courtes.*

Une langue construite où **chaque fonction grammaticale est un paramètre discret porté par un trait phonétique** : un mot se lit comme une trame de données, et chaque son y porte un champ. Le temps, l'aspect, le mode, la personne et le rôle se décodent par des grilles, sans aucune forme irrégulière.

```
kakin-pi        il mangea           (racine kaki « manger » + -n « il » + pi « passé, perfectif »)
kakin-xo        il aura mangé       (x = futur, avant la référence ; o = accompli)
kakin-pi-le     il aurait mangé, paraît-il
```

> Statut : **v0.1**, en cours de conception. La grammaire de base est complète et testée à l'écoute. Le lexique compte 500 racines et plus de 400 composés et synonymes.

## Le wiki

Toute la langue est décrite dans le dossier [`wiki/`](wiki/Accueil.md) :

| Page | Contenu |
| --- | --- |
| [Accueil](wiki/Accueil.md) | présentation, principes, aperçu, feuille de route |
| [Prononciation](wiki/Prononciation.md) | comment prononcer, sans connaître l'API |
| [Phonologie](wiki/Phonologie.md) | sons, canaux spéciaux, robustesse |
| [Le verbe](wiki/Le-verbe.md) | trames A (temps), B (source, mode), lire la frise |
| [Le nom](wiki/Le-nom.md) | rôles, nombre, possession, pronoms, noms propres, lieux |
| [La phrase](wiki/La-phrase.md) | particules, propositions, relatives, comparatif… |
| [Nombres](wiki/Nombres.md) | chiffres, puissances, mesures |
| [Lexique](wiki/Lexique.md) | racines, composés, synonymes (généré) |
| [Exemples](wiki/Exemples.md) | chaque forme en contexte, ce qui change le sens (généré) |
| [Avantages](wiki/Avantages.md) | ce que la langue fait mieux que le français (généré) |
| [Décisions](wiki/Decisions.md) | les choix faits et pourquoi, questions ouvertes |
| [Outils](wiki/Outils.md) | installation, traducteur, Construire, scripts |

## Démarrer

**Sans rien installer :** [essayer Construire en ligne](https://insei621.github.io/Huflanga/) (fabriquer et décomposer des phrases ; le premier chargement peut prendre quelques minutes).

Double-cliquer sur **`Traducteur.bat`** ou **`Construire.bat`** (il faut Python 3.13, spaCy et espeak-ng : voir [Outils](wiki/Outils.md#installation)). Les pages `web/exemples.html`, `web/atelier.html` et `web/ecoute.html` s'ouvrent directement dans un navigateur.

## Licence

MIT, voir [LICENSE](LICENSE).
