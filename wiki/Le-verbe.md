[Accueil](Accueil.md) · [Prononciation](Prononciation.md) · [Phonologie](Phonologie.md) · [Le verbe](Le-verbe.md) · [Le nom](Le-nom.md) · [La phrase](La-phrase.md) · [Nombres](Nombres.md) · [Lexique](Lexique.md) · [Exemples](Exemples.md) · [Avantages](Avantages.md) · [Couverture](Couverture.md) · [Décisions](Decisions.md) · [Outils](Outils.md)

# Le verbe

## Structure des mots

Un verbe s'écrit racine + trame C (personne, voir Pronoms) + **trame A + trame B**. La trame C est obligatoire, sauf à la 3e personne du singulier, marquée par un -n final sur la racine. Les trames A et B font une syllabe chacune et s'omettent quand toutes leurs valeurs sont celles par défaut.

| Bloc | Longueur | Contenu |
| --- | --- | --- |
| Racine | 2 syllabes (v0.1) | Le sens lexical : 60 × 60 = 3 600 racines possibles |
| Trame A, cadre temporel | 1 syllabe, consonne occlusive, fricative ou nasale | Temps, antériorité, aspect |
| Trame B, attitude | 1 syllabe, consonne spirante (w, l, j) | Évidentialité, mode |

- **Longueur fixe des racines** : on sait toujours où la racine s'arrête, sans marqueur supplémentaire. Les racines restent toutes à 2 syllabes : c'est ce qui permet de découper les noms en comptant. Huffman joue sur la facilité des sons, pas sur la longueur.
- **Trames auto-identifiantes** : les consonnes de la trame A et celles de la trame B appartiennent à des séries disjointes. On sait donc laquelle on entend, même si l'autre est omise. La trame C réutilise les consonnes de la trame A, mais elle se reconnaît à sa place : toujours juste après la racine.
- **Le défaut ne se prononce pas** : seules les trames A et B s'omettent. kakin = il mange (présent, aspect neutre, réel, constaté).
- **Le -n de « il » reste devant les trames** : kakin-ka = il mangera, pas kaki-ka. Sans lui, la syllabe après la racine serait lue comme la personne (trame C) : kaki-pa serait à la fois « je mange » et « il mangea ».

## Trame verbale

Les trames A et B, deux syllabes, codent cinq axes indépendants, soit 3 × 3 × 5 × 3 × 5 = 675 combinaisons, contre une quinzaine de formes en français, avant même la personne portée par la trame C.

### Trame A : temps, antériorité, aspect

| Trait | Valeurs | Fonction |
| --- | --- | --- |
| Lieu de la consonne | lèvres / avant / arrière | passé / présent / futur |
| Mode de la consonne | occlusive / fricative / nasale | aucune antériorité / avant la référence / après la référence |
| Voyelle | a / i / e / o / u | neutre / perfectif / en cours / accompli / habituel |

Grille des consonnes de la trame A :

| Antériorité \ temps | Passé | Présent | Futur |
| --- | --- | --- | --- |
| Aucune | p | t | k |
| Avant la référence | f | s | x |
| Après la référence | m | n | ŋ |

Le modèle de Reichenbach se lit directement : *fo* = passé, avant la référence, accompli, c'est-à-dire le plus-que-parfait.

### Trame B : évidentialité, mode

| Trait | Valeurs | Fonction |
| --- | --- | --- |
| Consonne | w / l / j | constaté / ouï-dire / déduit |
| Voyelle | a / e / i / o / u | réel / hypothétique / souhaité / possible / obligatoire |

L'ordre (impératif) n'est pas dans la trame B : c'est un type de phrase, comme la question, porté par la particule de début de phrase he (voir Particules de phrase).

Le début et la fin d'une action (« se mettre à », « finir de ») passent par une particule de phase placée après le verbe (ǀ + voyelle), faute de place dans les cinq voyelles : kakin-pi ǀa = il se mit à manger.

## Lire le temps : maintenant, référence, action

La trame A place trois moments sur une ligne :

- **maintenant** : le moment où l'on parle ;
- **la référence** : le moment dont parle la phrase (« demain à 8 h », « quand il est arrivé… ») ;
- **l'action** : le moment où l'action a lieu.

Le **lieu** de la consonne place la référence par rapport à maintenant (passé, présent, futur). Son **mode** place
l'action par rapport à la référence (pile, avant, après). La voyelle donne l'aspect.

| Avec la référence « demain à 8 h » | Trame | Français |
| --- | --- | --- |
| l'action est pile sur la référence | *-ka* | Demain à 8 h, je **mangerai**. |
| l'action est avant la référence | *-xa* (*-xo* si accompli) | Demain à 8 h, j'**aurai mangé**. |
| l'action est après la référence | *-ŋa* | Demain à 8 h, je **serai sur le point de manger**. |

| Avec la référence au présent | Trame | Français |
| --- | --- | --- |
| pile | (rien) | je mange |
| avant | *-sa* | j'ai mangé (c'est fait, maintenant) |
| après | *-na* | je **vais** manger (futur proche) |

**Pour choisir** : se demander d'abord « je parle de quel moment ? » (la référence), puis « l'action est-elle déjà
faite à ce moment-là, en train, ou à venir ? » (avant, pile, après).

Les 45 formes, chacune avec un exemple en contexte et une frise : [Exemples](Exemples.md#le-temps--trame-a).

## Exemples décodés

Avec la racine du lexique, *kaki* = manger, la même grille produit des nuances que le français et l'anglais rendent chacun à leur façon.

| Mot | Décodage | Français |
| --- | --- | --- |
| kakin | (tout par défaut) | il mange |
| kakin-pi | passé, perfectif | il mangea |
| kakin-pe | passé, en cours | il mangeait (à ce moment-là) |
| kakin-pu | passé, habituel | il mangeait (d'habitude) |
| kakin-sa | présent, avant la référence | il a mangé |
| kakin-fo | passé, avant la référence, accompli | il avait mangé |
| kakin-xo | futur, avant la référence, accompli | il aura mangé |
| kakin-ja | déduit | il mange, à ce que je déduis |
| kakin-pi-le | passé, perfectif, ouï-dire, hypothétique | il aurait mangé, paraît-il |
| kakin-ku-lu | futur, habituel, ouï-dire, obligatoire | il paraît qu'il devra manger régulièrement |

Les deux sens de l'imparfait français (*pe* et *pu*) sont distincts ici, comme en anglais (*was eating* / *used to eat*).

## La personne : trame C

La grille des personnes (trame C) et la forme des pronoms sont décrites dans [Le nom → Pronoms](Le-nom.md#pronoms).
