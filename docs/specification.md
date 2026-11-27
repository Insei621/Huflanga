# Langue construite — spécification v0.1

26 novembre 2026 · Keryan Taruffi

## Principes de conception

Chaque fonction grammaticale est un paramètre discret, porté par un trait phonétique de l'API : un mot se lit comme une trame de données où chaque son porte plusieurs champs.

1. **Une fonction = un axe indépendant.** Pas de liste de « temps » : temps, aspect, antériorité, mode et évidentialité se combinent librement.
2. **Expressivité maximale.** Toute fonction attestée dans les langues du monde doit pouvoir s'exprimer, au minimum par un mot séparé.
3. **Compression à la Huffman.** Les fonctions les plus fréquentes reçoivent les marques les plus courtes. La valeur la plus fréquente de chaque axe n'est pas marquée.
4. **Robustesse avant densité.** On code uniquement sur les traits que l'oreille distingue de façon fiable, avec peu de niveaux par trait, comme une constellation QAM, et de la redondance volontaire pour détecter les erreurs.
5. **Des règles, pas des listes.** Tout se décode par la grille, comme le tableau API. Aucune forme irrégulière.

## Inventaire phonologique

La v0.1 retient 12 consonnes et 5 voyelles, choisies pour être distinctes dans le bruit et prononçables par la plupart des locuteurs du monde. D'autres sons existent, mais chacun est réservé à un seul usage (voir Canaux spéciaux).

| Mode \ lieu | Lèvres | Avant de la langue | Arrière de la langue |
| --- | --- | --- | --- |
| Occlusive | p | t | k |
| Fricative | f | s | x |
| Nasale | m | n | ŋ |
| Spirante, liquide | w | l | j |

Voyelles : **i e a o u**, le système à cinq voyelles, le plus répandu dans les langues du monde.

- **Trois lieux seulement** : lèvres, avant et arrière de la langue, les trois zones que toutes les oreilles séparent bien.
- **Pas de voisement distinctif** dans la grille de base : ses consonnes sont toutes sourdes ou sonantes. Le voisement se perd trop facilement dans le bruit ou avec un accent, il ne sert donc qu'à signaler les nombres.
- **Pas de ton** dans la grille de base, pour la même raison. Le ton ne sert qu'à signaler la négation, avec le coup de glotte.
- **Syllabes CV uniquement** : 12 × 5 = 60 syllabes possibles. Seule exception : le -n final de la 3e personne du singulier (CVN).

### Canaux spéciaux

En dehors de la grille de base, chaque son ajouté est réservé à une seule catégorie : l'entendre suffit à savoir ce qu'on entend.

| Canal | Sons | Usage | Exemple |
| --- | --- | --- | --- |
| Grille de base | 12 consonnes × 5 voyelles, syllabes CV | Racines, trames A, B et C | kakin-pi = il mangea |
| -n final | n en fin de racine (CVN) | 3e personne du singulier | kakin = il mange |
| Voisement | d, v (chiffres) ; g (puissances) ; b (exposant, virgule, moins) | Nombres | du-ge di-ga vi = 427 |
| Coup de glotte + ton haut | ʔa ʔe ʔi ʔo ʔu | Négation : pas, pas encore, pas du tout, ne… plus, jamais | ʔa = pas |
| ǀ | ǀa ǀe ǀi ǀo ǀu | Phase : début, continuer, finir, arrêter, recommencer | kakin-pi ǀa = il se mit à manger |

h ouvre les particules de phrase et r les pronoms (voir plus bas). Le clic ǃ annonce les noms propres, le clic ǁ porte la valence (ǁa causatif, ǁe réciproque), le clic ʘ ouvre les propositions enchaîssées. Aucune racine ne commence par x, pour que h reste seul en tête de mot ; ǀ, ǁ et ʘ peuvent suivre un verbe ; ils se distinguent bien à l'écoute (test du 26/11/2026). En réserve pour plus tard : ʃ, les voisées z ɣ et les tons montant et descendant.

Trois points de vigilance :

- **-n final** : aucune syllabe ne commence par une voyelle, donc un n suivi d'une voyelle est toujours une attaque (trame), jamais la marque de « il ».
- **Voisement accidentel** : un locuteur sans [p] (en arabe, par exemple) dira « bala » pour « pala ». Le mot reste décodable, car « la » n'est pas un chiffre et un nombre ne mélange jamais chiffres et syllabes ordinaires.
- **ǀ** (clic dental, le « tss ») : il remplace tʃ, qui se confondait avec t et s devant i et u (beaucoup de locuteurs disent « tchi » pour ti, « tsu » pour tu, comme en japonais ou en québécois). Sans tʃ dans la langue, ce chuintement devient un simple accent. Le clic ne ressemble à aucun autre son, et presque toutes les cultures le produisent déjà isolé.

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

## Système nominal

Un nom s'écrit **racine + trame nominale**, soit toujours 3 syllabes. La trame est obligatoire : c'est elle qui permet de découper la phrase en comptant les syllabes. Sa consonne donne le rôle, sa voyelle donne le nombre.

Racines du lexique : tiju = fruit, mami = maison, puwu = pierre. « pelu » = Pierre est un raccourci d'exemple ; la vraie forme suit la règle des noms propres (ǃ pjɛʁ LAma).

### Consonne : le rôle

Les relations de lieu suivent la grille 3 × 3, comme les cas du finnois. La colonne dit quel genre d'endroit, la ligne dit s'il y a mouvement.

|  | Intérieur | Surface | Proximité |
| --- | --- | --- | --- |
| On y est | p : mami-pa = dans la maison | t : puwu-ta = sur la pierre | k : pelu-ka = chez Pierre |
| On y va | f : mami-fa = (entrer) dans la maison | s : puwu-sa = (poser) sur la pierre | x : pelu-xa = (aller) chez Pierre |
| On en vient | m : mami-ma = (sortir) de la maison | n : puwu-na = (enlever) de la pierre | ŋ : pelu-ŋa = (venir) de chez Pierre |

| Consonne | Rôle | Exemple |
| --- | --- | --- |
| w | Sujet | pelu-wa = Pierre (qui fait) |
| l | Objet | tiju-la = le fruit (qu'on mange) |
| j | Avec | pelu-ja = avec Pierre |

- **Double marquage** : le sujet et l'objet sont repérés par l'ordre SOV et par la consonne. Si un mot est mal entendu, ou si un nom passe en topique, on sait encore qui fait quoi.
- **Datif** : « donner à Pierre » = pelu-sa, vers Pierre.
- **Possession** : le possesseur prend k, « chez », et se place devant : pelu-ka tiju-la = le fruit de Pierre. C'est le même procédé que le russe *у меня* ou le finnois *minulla*.
- **Autres relations** : des mots-outils du lexique, placés après le nom comme des postpositions (miki = pour, litu = comme, kini = à cause de).

### Voyelle : le nombre

| Voyelle | Nombre | Exemple |
| --- | --- | --- |
| a | Singulier | tiju-la = le fruit |
| e | Duel | tiju-le = les deux fruits |
| i | Pluriel | tiju-li = les fruits |
| o | Non comptable | (de l'eau, du sable) |
| u | Générique | tiju-lu = les fruits en général |

### Défini et indéfini

Pas d'article, comme en chinois, en russe ou en japonais.

- **« un »** = le chiffre 1 devant le nom : ve tiju-la = un fruit.
- **« le » explicite** = un démonstratif du tableau croisé placé devant le nom comme une épithète (nuna = ceci, mina = cela).
- **Ce qui est connu** passe en topique avec ho.
- **Sinon**, c'est le contexte qui tranche.

Exemple complet : **pelu-wa ****v****e ****tij****u-la ka****ki****n-pi** = Pierre mangea un fruit.

### Ordre dans la phrase

- **Sujet, lieu, objet, verbe** : l'objet reste collé au verbe, avec lequel il forme un bloc. C'est le français lu en miroir après le sujet. pelu-wa mami-pa tiju-la kakin = Pierre mange le fruit dans la maison.
- **Un nombre se place juste devant ce qu'il compte**, après un éventuel possesseur. pelu-ka vo tiju-li = trois fruits de Pierre.

## Qualités

Une racine de qualité (grand, rouge…) s'emploie de deux façons.

- **Comme verbe d'état** (« est rouge ») : elle prend les trames du verbe, comme en chinois. tiju-wa wiwan = le fruit est rouge ; wiwan-pa = il était rouge.
- **Comme épithète** (« le fruit rouge ») : elle reste nue, placée avant le nom, comme le possesseur et le nombre. wiwa tiju-la = le fruit rouge.

**Accent après une épithète** : le mot qui suit une épithète est accentué sur sa première syllabe. C'est ce qui marque où l'épithète s'arrête. Sans lui, wi-wa-ti-ju-la pourrait aussi se lire wiwa-ti | jula (« sur les rouges, sein »).

- wiwa **TI**ju-la = le fruit rouge
- tupu **WI**wa **TI**ju-la = le grand fruit rouge

Point de vigilance : un francophone accentue naturellement la dernière syllabe d'un groupe (wi**WA**), ce qui pourrait brouiller le signal. Test d'écoute concluant au synthé (26/11/2026), à confirmer avec de vraies voix.

## Pronoms

Le verbe porte déjà la personne : le pronom est facultatif et sert à insister ou à ajouter de la redondance. Une seule grille sert à la trame C du verbe et aux pronoms.

### Grille des personnes (trame C)

Le lieu de la consonne donne la personne, son mode donne le genre ou la politesse, la voyelle donne le nombre.

|  | Occlusive | Fricative | Nasale |
| --- | --- | --- | --- |
| 1re (lèvres) | p : je | f : libre | m : libre |
| 2e (avant) | t : tu | s : vous de politesse | n : libre |
| 3e (arrière) | k : il | x : elle | ŋ : ça (chose) |

| Voyelle | Nombre |
| --- | --- |
| a | Singulier |
| e | Duel |
| i | Pluriel (pour la 1re : nous sans toi) |
| o | 1re seulement : nous avec toi |
| u | 3e seulement : on |

Sur le verbe, la 3e personne du singulier reste le -n neutre (kakin = il, elle ou ça mange). Au pluriel, la trame C porte le genre : kaki-ki = ils mangent, kaki-xi = elles mangent.

### Forme des pronoms

Un pronom s'écrit **r + voyelle ****de personne ****+ syllabe de la grille**. La première voyelle dit la personne : i = 1re, u = 2e, et pour la 3e a = masculin, e = féminin, o = chose. Elle double le lieu de la consonne, donc deux pronoms de personnes ou de genres différents diffèrent toujours par deux traits. La voyelle finale donne le nombre, et le r signale à coup sûr un pronom. Comme tout nom, le pronom prend ensuite sa trame nominale.

| Pronom | Sens | Pronom | Sens |
| --- | --- | --- | --- |
| ripa | moi | ripi | nous (sans toi) |
| ruta | toi | ripo | nous (avec toi) |
| rusa | vous (politesse) | ruti | vous |
| raka | lui | raki | eux |
| rexa | elle | rexi | elles |
| roŋa | ça | roŋi | ces choses |
| raku | on | rake, rexe, roŋe | les deux (duel) |

Exemple : ripa-wa kaki-pa = moi, je mange.

La forme sans r (apa, ata…) a été écartée : une voyelle initiale attire un coup de glotte, et « ʔapa » s'entendrait comme la négation ʔa.

### Démonstratifs et interrogatifs

Un tableau croisé inspiré de l'espéranto : une première syllabe donne le type, une seconde la catégorie. Formes fixées par le générateur : types po, nu, mi, ne, ke, ka ; catégories -tu, -na, -mu, -la, -ma, -mo, -si (potu = qui, pomu = où, kala = jamais…). Tableau complet dans [lexique.md](lexique.md).

|  | Personne | Chose | Lieu | Temps | Manière | Quantité | Raison |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Question | qui | quoi | où | quand | comment | combien | pourquoi |
| Proche | celui-ci | ceci | ici | maintenant | ainsi | autant | pour ça |
| Lointain | celui-là | cela | là-bas | alors |  |  |  |
| Quelque | quelqu'un | quelque chose | quelque part | un jour |  |  |  |
| Tout | tout le monde | tout | partout | toujours |  |  |  |
| Aucun | personne | rien | nulle part | jamais |  |  |  |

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

*ʘ** mupu KAkin** malu, ripa-ka wili-wa ripa-na tupun.* = Mon frère est plus grand que moi parce qu'il mange beaucoup.

- **Proposition complément (« dire que », « savoir que »)** : proposition + pali (chose) avec sa trame, comme こと en japonais.
- **Racines neutres** : toute racine peut être nom ou verbe ; ce sont la place et les trames qui décident. wuti-la = la pluie, wutin = il pleut.
- **Futur dans le passé** : déjà couvert par la trame A, passé + après la référence (ma).

*rexa-wa ripa-sa **ʘ** nowa-ta wutin-ma** pali-la talun-pi.* = Elle m'a dit qu'il pleuvrait demain.

- **Impératif** : particule he + verbe à la 2e personne (jato-ta ; politesse jato-sa). Pas de forme spéciale.
- **« Et » entre propositions** : tapi, placé entre les deux. Une particule de phrase en tête vaut pour toute la phrase.
- **Réfléchi** : pata (corps) + trame d'objet. pata-la juka-ta = lave-toi.

*he ruta-ka piso-la jato-ta tapi kita-le juka-ta !* = Range ta chambre et lave-toi les mains !

- **Ouverture des propositions enchaîssées** : le clic bilabial ʘ (le « bisou ») en tête de toute proposition enchaîssée (relative, quand, que, pour, parce que). La fin est marquée par le mot de fin (nipa, pali, miki, malu) ou par l'accent du mot suivant. Les imbrications s'entendent : ʘ ʘ = deux niveaux. (hu, d'abord choisi, se confondait avec la trame xu après un verbe.)
- **Avoir** : possesseur en -ka + tuki (exister), comme у меня есть en russe.
- **S'appeler** : la racine lanu (nom) employée comme verbe, le nom propre en objet.
- **Ordre des précisions devant un nom** : possesseur, épithètes et relatives, nombre, nom.

*ripa-ka **ʘ** ǃ mimi JImi-la lanun VE towu-wa tukin.* = J'ai un chat qui s'appelle Mimi.

- **Pas de passif** : on met l'objet en topique avec ho ; sans auteur, on emploie « on » (trame ku). teke-la suwu-ku-pi = le livre a été écrit.
- **« Ça » renvoyant à une phrase** : mina (cela), du tableau croisé.
- **Valence** : particule après le verbe, clic latéral ǁ + voyelle. ǁa = causatif (faire faire), ǁe = réciproque (l'un l'autre), autres voyelles en réserve. Le causé prend la trame d'objet.

*ho teke-la, ripa-ka liki-wa suwun-pi, tapi mina-wa ripa-la jaken-pi ǁa.* = Le livre a été écrit par mon père, et ça m'a fait pleurer.

Phrase complète : *Demain, si je ne suis pas fatigué, j'irai en cours voir mon ami Mathieu, que j'ai rencontré en arrivant en Chine en septembre.*

**nowa-ta ʔa telo-pa-ka-we, ****ʘ ʘ ʘ**** ****wuji-ta vu ****ǃ ʈʂʊ́ŋkwǒ NUka****-fa noko-pa**** nipa-ta woni-pa-pi RI****pa-ka sapa-la ****ǃ matjø LAma****-la maka-pa miki tifi-fa muni-pa-ka.**

**Noms propres** : prononcés dans leur langue d'origine, écrits en API. Le clic ǃ (le « pop » de bouchon) annonce le nom. Le nom se comporte ensuite comme une épithète devant un mot de catégorie, qui porte la trame et l'accent : c'est cet accent qui marque la fin du nom. Aucune règle nouvelle, seulement le clic.

| Catégorie | Mot | Exemple |
| --- | --- | --- |
| Personne | lama | ǃ matjø LAma-la = Mathieu (objet) |
| Pays, région | nuka (terre) | ǃ ʈʂʊ́ŋkwǒ NUka-fa = vers la Chine |
| Ville | lomu | ǃ ʂâŋxàɪ LOmu-pa = à Shanghai |
| Rivière, montagne, animal | kime, kisu, jimi |  |
| Autre | pali (chose) |  |

## Composition

Les racines de 2 syllabes ne suffisent pas pour tout dire : avec la distance minimale de 2 traits, la grille n'en offre qu'environ 540, et le lexique en utilise 500. Les racines sont donc réservées aux concepts fréquents, et les autres mots se **composent** avec la grammaire déjà en place, sans règle nouvelle.

- **Nom composé** : les premières racines se placent devant la tête comme des épithètes, et la tête porte la trame et l'accent. lajo PIti-ta = à l'aube (début + jour) ; tifi LAma-wa = le professeur (école + personne).
- **Verbe composé** : la précision se place devant le verbe comme un adverbe, et le verbe prend l'accent. lepe PEsun = il blanchit (blanc + devenir).
- **Avec une particule** : la valence ou la phase après le verbe. jaji-pa ǁa = j'enseigne (faire apprendre) ; chaud + ǁa = chauffer ; mawa-pa ǀo = je me réveille (arrêter de dormir).
- **Synonyme** : un mot français rendu par une racine existante (regarder = maka, voir).

La liste vit dans `langue/data/composes.csv`, et le tableau complet est dans [lexique.md](lexique.md). Une suite de racines peut toujours se lire littéralement : lajo PIti, c'est aussi « le début du jour ». Comme en chinois ou en toki pona, c'est le contexte qui tranche.

## Robustesse et détection d'erreurs

Une erreur de prononciation doit produire un mot impossible, donc détectable, plutôt qu'un autre mot valide.

- **Traits fragiles exclus** : ni voisement ni ton dans la grille de base. Ils ne servent que de canaux spéciaux, chacun réservé à une seule catégorie.
- **Peu de niveaux par trait** : 3 lieux, 4 modes, 5 voyelles bien écartées.
- **Séries de consonnes disjointes** : une syllabe de trame B (w, l, j) entendue à la place d'une trame A, ou l'inverse, donne une séquence illégale.
- **Distance minimale entre racines** : deux racines fréquentes ne doivent pas différer d'un seul trait (lieu, mode ou voyelle). On impose une distance de Hamming d'au moins 2 traits lors de la génération du lexique.
- **Piste ****écartée** : une syllabe de contrôle (parité), comme un bit de parité en transmission. Personne ne la calculerait de tête en parlant.

## Exemples décodés

Avec la racine du lexique, *ka**ki* = manger, la même grille produit des nuances que le français et l'anglais rendent chacun à leur façon.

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

## Décisions tranchées

Les six choix sont tranchés :

1. **Pondération des fréquences mondiales** : tranché. Une langue = une voix, sans pondération par nombre de locuteurs.
2. **Négation** : trame dédiée, préfixe ou particule ? Elle est très fréquente, donc candidate à une marque courte et robuste. Tranché : une particule séparée dont la voyelle distingue pas / pas encore / ne… plus / jamais / pas du tout, signalée par des traits exclus du reste de la langue (coup de glotte, ton haut) pour qu'on la reconnaisse à coup sûr.
3. **Personne et nombre** : marqués sur le verbe (accord) ou seulement par les pronoms ? Tranché : sur le verbe, par une trame C juste après la racine (lieu = personne, voyelle = nombre). « Il » se marque par un -n final sur la racine (kakin = il mange). Le pronom reste facultatif, pour insister ou en redondance.
4. **Rôles (qui fait quoi à qui)** : ordre des mots fixe, ou cas sur les noms ? Tranché : ordre fixe SOV (sujet, objet, verbe), avec une seule exception, le topique, mis en tête et introduit par la particule ho (« ho tiju-la, pelu-wa kakin » = le fruit, Pierre le mange).
5. **Voisement et ton** : les réintroduire plus tard pour gagner en densité ? Tranché : pas pour la densité ; on les réserve à quelques catégories pour les faire ressortir dans la phrase, chacune avec son canal spécial distinct : voisement pour les nombres, coup de glotte et ton pour la négation. Nombres : base 10 uniquement, chiffres en syllabes voisées (d pour les pairs, v pour les impairs, voyelles a e i o u en boucle : 0 da, 1 ve, 2 di, 3 vo, 4 du, 5 va, 6 de, 7 vi, 8 do, 9 vu ; d et v diffèrent par le lieu et le mode, pour que deux chiffres jumeaux comme 0 et 5 ne se confondent pas dans le bruit), mots de puissance en g (ga 10, ge 100, gi 10³, go 10⁶, gu 10⁹) groupés par milliers comme le SI : 427 = du-ge di-ga vi. Deux usages, assumés comme exception : les mots de puissance pour compter au quotidien ; chiffres + exposant pour les mesures, les décimales et les grands nombres techniques (ba = × 10 puissance +, bu = × 10 puissance −, suivis de l'exposant) : 3 000 000 = vo ba de, 0,05 = va bu di. Virgule : bi, suivie des chiffres un par un, dans les deux usages : 3,14 = vo bi ve du. Moins : be, devant le nombre : −5 = be va.
6. **Début et fin d'action** : rester sur des verbes auxiliaires, ou ajouter une valeur d'aspect ? Tranché : une particule de phase après le verbe, clic dental réservé ǀ (le « tss ») + voyelle de phase (ǀa début, ǀe continuer, ǀi finir, ǀo arrêter, ǀu recommencer).

## Prochaines étapes

- [x] Système nominal : rôles, nombre, défini/indéfini, possession
- [x] Pronoms et particules de phrase (question, ordre, exclamation)
- [x] Génération du lexique : fréquences des concepts, codage de Huffman, distance minimale entre racines
- [x] Intégration au synthé phonétique pour entendre les mots
- [x] Nombres décimaux (chiffres + exposant, virgule bi)
- [x] Tests d'écoute : chiffres dans le bruit, clics, accent après l'épithète
- [ ] Lexique « une voix par langue » : vraies listes de fréquence dans plusieurs langues
- [x] Lexique étendu à 500 racines (générateur incrémental : les racines existantes ne changent pas) et composition pour le reste
- [x] Traducteur dans les deux sens (langue -> français, avec conjugueur et glose)
- [ ] Continuer les traductions pour trouver les trous restants
- [ ] Meilleur synthé (voix plus naturelle)

Lexique complet : [lexique.md](lexique.md).

Outils : l'atelier (`web/atelier.html`, construire et décoder des phrases), la page d'écoute (`web/ecoute.html`, sons et tests) et le traducteur (`langue/traducteur.py`). Voir le [README](../README.md).
