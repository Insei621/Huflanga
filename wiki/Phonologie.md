[Accueil](Accueil.md) · [Prononciation](Prononciation.md) · [Phonologie](Phonologie.md) · [Le verbe](Le-verbe.md) · [Le nom](Le-nom.md) · [La phrase](La-phrase.md) · [Nombres](Nombres.md) · [Lexique](Lexique.md) · [Exemples](Exemples.md) · [Avantages](Avantages.md) · [Couverture](Couverture.md) · [Décisions](Decisions.md) · [Outils](Outils.md)

# Phonologie

> Pour savoir **comment prononcer** chaque lettre sans connaître l'API, voir [Prononciation](Prononciation.md). Cette page-ci explique **pourquoi** ces sons ont été choisis.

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

## Robustesse et détection d'erreurs

Une erreur de prononciation doit produire un mot impossible, donc détectable, plutôt qu'un autre mot valide.

- **Traits fragiles exclus** : ni voisement ni ton dans la grille de base. Ils ne servent que de canaux spéciaux, chacun réservé à une seule catégorie.
- **Peu de niveaux par trait** : 3 lieux, 4 modes, 5 voyelles bien écartées.
- **Séries de consonnes disjointes** : une syllabe de trame B (w, l, j) entendue à la place d'une trame A, ou l'inverse, donne une séquence illégale.
- **Distance minimale entre racines** : deux racines fréquentes ne doivent pas différer d'un seul trait (lieu, mode ou voyelle). On impose une distance de Hamming d'au moins 2 traits lors de la génération du lexique.
- **Piste écartée** : une syllabe de contrôle (parité), comme un bit de parité en transmission. Personne ne la calculerait de tête en parlant.

## La constellation

Pour voir la grille comme une modulation QAM, ouvrir `web/constellation.html` : les 60 syllabes y sont placées
comme des symboles (consonne = case, voyelle = position acoustique dans la case). Un curseur de bruit montre quelles
syllabes se confondent quand l'écoute se dégrade : surtout *o / u* et *e / i*, d'où la règle des deux traits de
différence entre racines.
