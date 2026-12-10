[Accueil](Accueil.md) · [Prononciation](Prononciation.md) · [Phonologie](Phonologie.md) · [Le verbe](Le-verbe.md) · [Le nom](Le-nom.md) · [La phrase](La-phrase.md) · [Nombres](Nombres.md) · [Lexique](Lexique.md) · [Exemples](Exemples.md) · [Avantages](Avantages.md) · [Couverture](Couverture.md) · [Décisions](Decisions.md) · [Outils](Outils.md)

# Huflanga

*Huflanga* tient son nom de **David Huffman** : comme dans son codage, les fonctions les plus fréquentes reçoivent les marques les plus courtes, et la valeur la plus fréquente ne se prononce pas du tout (principe 3).

Une langue construite où **chaque fonction grammaticale est un paramètre discret porté par un trait phonétique** :
un mot se lit comme une trame de données, et chaque son y porte un champ. Le temps, l'aspect, le mode, la personne
et le rôle se décodent par des grilles, sans aucune forme irrégulière.

```
kakin-pi        il mangea           (racine kaki « manger » + -n « il » + pi « passé, perfectif »)
kakin-xo        il aura mangé       (x = futur, avant la référence ; o = accompli)
kakin-pi-le     il aurait mangé, paraît-il
```

La langue vise une « moyenne mondiale » : ses choix suivent les tendances majoritaires des langues du monde, en
comptant **une voix par langue**. Elle est SOV, sans articles, et sa grille de base fait 5 voyelles × 12 consonnes.
Elle privilégie la **robustesse à l'oreille** : seuls les traits qu'on distingue bien dans le bruit portent du sens,
et une erreur produit de préférence un mot impossible plutôt qu'un autre mot valide.

> Huflanga · conçue par Keryan Taruffi · **v0.1**, en cours de conception. La grammaire de base est complète et testée à l'écoute. Le lexique compte
> 489 racines et plus de 2400 composés et synonymes.

## Principes de conception

Chaque fonction grammaticale est un paramètre discret, porté par un trait phonétique de l'API : un mot se lit comme une trame de données où chaque son porte plusieurs champs.

1. **Une fonction = un axe indépendant.** Pas de liste de « temps » : temps, aspect, antériorité, mode et évidentialité se combinent librement.
2. **Expressivité maximale.** Toute fonction attestée dans les langues du monde doit pouvoir s'exprimer, au minimum par un mot séparé.
3. **Compression à la Huffman.** Les fonctions les plus fréquentes reçoivent les marques les plus courtes. La valeur la plus fréquente de chaque axe n'est pas marquée.
4. **Robustesse avant densité.** On code uniquement sur les traits que l'oreille distingue de façon fiable, avec peu de niveaux par trait, comme une constellation QAM, et de la redondance volontaire pour détecter les erreurs.
5. **Des règles, pas des listes.** Tout se décode par la grille, comme le tableau API. Aucune forme irrégulière.

## Par où commencer

| Pour… | Lire |
| --- | --- |
| Prononcer, sans connaître l'alphabet phonétique | [Prononciation](Prononciation.md) |
| Comprendre pourquoi ces sons (robustesse, canaux spéciaux) | [Phonologie](Phonologie.md) |
| Conjuguer : personne, temps, aspect, source, mode | [Le verbe](Le-verbe.md) |
| Nommer : rôle, nombre, possession, pronoms, noms propres | [Le nom](Le-nom.md) |
| Construire une phrase : question, ordre, « quand », « si », relatives… | [La phrase](La-phrase.md) |
| Compter | [Nombres](Nombres.md) |
| Trouver un mot | [Lexique](Lexique.md) |
| Voir la différence de sens, exemple par exemple | [Exemples](Exemples.md) |
| Comprendre ce que la langue fait mieux que le français | [Avantages](Avantages.md) |
| Savoir pourquoi tel choix a été fait | [Décisions](Decisions.md) |
| Traduire, construire, écouter | [Outils](Outils.md) |

## Aperçu

| Élément | Règle | Exemple |
| --- | --- | --- |
| Syllabes | CV uniquement (+ -n de la 3e personne) | ka, ti, mu |
| Verbe | racine + personne + temps/aspect + source/mode | *kaki-pa-ka* = je mangerai |
| Nom | racine + rôle (consonne) + nombre (voyelle), toujours 3 syllabes | *tiju-la* = le fruit (objet) |
| Lieux | grille 3 × 3 : intérieur, surface, proximité × être, aller, venir | *mami-fa* = (entrer) dans la maison |
| Ordre | sujet, lieu, objet, verbe | *pelu-wa mami-pa tiju-la kakin* |
| Canaux spéciaux | un son hors grille = une seule catégorie | consonnes voisées = nombres, ʔ = négation, clics = particules |

## Feuille de route

- [x] Système nominal : rôles, nombre, défini/indéfini, possession
- [x] Pronoms et particules de phrase (question, ordre, exclamation)
- [x] Génération du lexique : fréquences des concepts, codage de Huffman, distance minimale entre racines
- [x] Intégration au synthé phonétique pour entendre les mots
- [x] Nombres décimaux (chiffres + exposant, virgule bi)
- [x] Tests d'écoute : chiffres dans le bruit, clics, accent après l'épithète
- [ ] Lexique « une voix par langue » : vraies listes de fréquence dans plusieurs langues
- [x] Lexique étendu à environ 500 racines (générateur incrémental : les racines existantes ne changent pas) et composition pour le reste
- [x] Traducteur dans les deux sens (langue -> français, avec conjugueur et glose)
- [ ] Continuer les traductions pour trouver les trous restants
- [x] Meilleur synthé (voix neuronale Piper ; espeak-ng en secours)

Lexique complet : [Lexique](Lexique.md).

Outils : l'interface (`Traducteur.bat` / `Construire.bat` : traduire, construire et décomposer des phrases), la page d'écoute (`web/ecoute.html`, sons et tests) et le traducteur (`langue/traducteur.py`). Voir le [README](../README.md).
