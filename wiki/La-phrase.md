[Accueil](Accueil.md) · [Prononciation](Prononciation.md) · [Phonologie](Phonologie.md) · [Le verbe](Le-verbe.md) · [Le nom](Le-nom.md) · [La phrase](La-phrase.md) · [Nombres](Nombres.md) · [Lexique](Lexique.md) · [Exemples](Exemples.md) · [Avantages](Avantages.md) · [Décisions](Decisions.md) · [Outils](Outils.md)

# La phrase

![L'ordre de la phrase en Huflanga : chaque case, sa trame, et un exemple aligné](images/ordre-de-la-phrase.svg)

*Le schéma se régénère avec `python outils/schema_phrase.py`.*

## Particules de phrase

Le type de phrase s'annonce dès le début, par une particule h + voyelle : on sait tout de suite comment lire la suite. En tête de phrase, aucune trame n'est voisine, donc h ne peut pas être confondu avec x.

tiju = fruit ; pelu = Pierre, raccourci d'exemple.

| Particule | Type de phrase | Exemple |
| --- | --- | --- |
| (rien) | Affirmation | pelu-wa tiju-la kakin = Pierre mange le fruit |
| ha | Question oui/non | ha pelu-wa tiju-la kakin ? |
| he | Ordre | he tiju-la kaki-ta ! = mange le fruit ! |
| hi | Exclamation | hi pelu-wa tiju-la kakin ! |
| ho | Topique (« quant à ») | ho tiju-la, pelu-wa kakin = le fruit, Pierre le mange |
| hu | En réserve (se confond avec la trame xu au milieu d'une phrase) |  |

- **Cumul possible** : ha ho tiju-la, pelu-wa kakin ? = le fruit, Pierre le mange ?
- **Questions ouvertes** : ha + mot interrogatif laissé à sa place, sans déplacement (potu = qui, pona = quoi, pomu = où…).
- **Écartés** : la mélodie de phrase, trop fragile, et la répétition du verbe à la chinoise, qui ferait une deuxième façon de poser une question.

## Phrases complexes

Règles tirées des premières traductions. Elles suivent toutes le principe SOV : ce qui précise vient avant.

| Construction | Règle | Exemple |
| --- | --- | --- |
| Négation | La particule ʔ se place juste devant le verbe, comme 不 en chinois | ʔa telo-pa = je ne suis pas fatigué |
| Condition (« si ») | Aucun mot : le verbe prend le mode hypothétique de la trame B | telo-pa-ka-we = si je suis fatigué (futur) |
| Relative (« que j'ai rencontré ») | Traitée comme une grande épithète : avant le nom, accent sur le mot qui suit | ʘ woni-pa-pi SApa-la = l'ami que j'ai rencontré |
| Temps (« quand, en …ant ») | Proposition + nipa (temps) + trame t, comme 時に en japonais | ʘ noko-pa nipa-ta = quand j'arrive |
| But (« pour ») | Proposition + miki (pour), placé après, comme une postposition | ʘ maka-pa miki = pour voir |
| Ordinal | Nombre après le nom = rang ; avant = quantité | wuji-ta vu = au 9e mois (septembre) ; vu wuji = 9 mois |

- **Superlatif** : qualité + ordinal 1, comme le japonais 一番 (« numéro un »). tupu ve TIju-la = le plus grand fruit ; tupu di = le 2e plus grand. *ha potu-wa tupu ve TIju-la kakin-sa ?* = Qui a mangé le plus grand fruit ?

- **Comparatif** : trame « depuis » (n) sur le terme comparé, comme le japonais より. ripa-na tupun = il est plus grand que moi.
- **Adverbe** : la qualité se place devant le verbe, qui prend l'accent, comme une épithète. mupu KAkin = il mange beaucoup.
- **Cause** : proposition + malu (parce que), placé après, la cause en premier.
- **Frère, sœur** : une seule racine, wili (germain) ; genre par épithète si besoin (luta WIli = frère, tina WIli = sœur).

*ʘ mupu KAkin malu, ripa-ka wili-wa ripa-na tupun.* = Mon frère est plus grand que moi parce qu'il mange beaucoup.

- **Proposition complément (« dire que », « savoir que »)** : proposition + pali (chose) avec sa trame, comme こと en japonais.
- **Racines neutres** : toute racine peut être nom ou verbe ; ce sont la place et les trames qui décident. wuti-la = la pluie, wutin = il pleut.
- **Futur dans le passé** : déjà couvert par la trame A, passé + après la référence (ma).

*rexa-wa ripa-sa ʘ nowa-ta wutin-ma pali-la talun-pi.* = Elle m'a dit qu'il pleuvrait demain.

- **Impératif** : particule he + verbe à la 2e personne (jato-ta ; politesse jato-sa). Pas de forme spéciale.
- **« Et » entre propositions** : tapi, placé entre les deux. Une particule de phrase en tête vaut pour toute la phrase.
- **Réfléchi** : pata (corps) + trame d'objet. pata-la juka-ta = lave-toi.

*he ruta-ka piso-la jato-ta tapi kita-le juka-ta !* = Range ta chambre et lave-toi les mains !

- **Ouverture des propositions enchaîssées** : le clic bilabial ʘ (le « bisou ») en tête de toute proposition enchaîssée (relative, quand, que, pour, parce que). La fin est marquée par le mot de fin (nipa, pali, miki, malu) ou par l'accent du mot suivant. Les imbrications s'entendent : ʘ ʘ = deux niveaux. (hu, d'abord choisi, se confondait avec la trame xu après un verbe.)
- **Avoir** : possesseur en -ka + tuki (exister), comme у меня есть en russe.
- **S'appeler** : la racine lanu (nom) employée comme verbe, le nom propre en objet.
- **Ordre des précisions devant un nom** : possesseur, épithètes et relatives, nombre, nom.

*ripa-ka ʘ ǃ mimi JImi-la lanun VE towu-wa tukin.* = J'ai un chat qui s'appelle Mimi.

- **Pas de passif** : on met l'objet en topique avec ho ; sans auteur, on emploie « on » (trame ku). teke-la suwu-ku-pi = le livre a été écrit.
- **« Ça » renvoyant à une phrase** : mina (cela), du tableau croisé.
- **Valence** : particule après le verbe, clic latéral ǁ + voyelle. ǁa = causatif (faire faire), ǁe = réciproque (l'un l'autre), autres voyelles en réserve. Le causé prend la trame d'objet.

*ho teke-la, ripa-ka liki-wa suwun-pi, tapi mina-wa ripa-la jaken-pi ǁa.* = Le livre a été écrit par mon père, et ça m'a fait pleurer.

Phrase complète : *Demain, si je ne suis pas fatigué, j'irai en cours voir mon ami Mathieu, que j'ai rencontré en arrivant en Chine en septembre.*

*nowa-ta ʔa telo-pa-ka-we, ʘ ʘ ʘ wuji-ta vu ǃ ʈʂʊ́ŋkwǒ NUka-fa noko-pa nipa-ta woni-pa-pi RIpa-ka sapa-la ǃ matjø LAma-la maka-pa miki tifi-fa muni-pa-ka.*

**Noms propres** : prononcés dans leur langue d'origine, écrits en API. Le clic ǃ (le « pop » de bouchon) annonce le nom. Le nom se comporte ensuite comme une épithète devant un mot de catégorie, qui porte la trame et l'accent : c'est cet accent qui marque la fin du nom. Aucune règle nouvelle, seulement le clic.

| Catégorie | Mot | Exemple |
| --- | --- | --- |
| Personne | lama | ǃ matjø LAma-la = Mathieu (objet) |
| Pays, région | nuka (terre) | ǃ ʈʂʊ́ŋkwǒ NUka-fa = vers la Chine |
| Ville | lomu | ǃ ʂâŋxàɪ LOmu-pa = à Shanghai |
| Rivière, montagne, animal | kime, kisu, jimi |  |
| Autre | pali (chose) |  |
