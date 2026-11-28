[Accueil](Accueil.md) · [Prononciation](Prononciation.md) · [Phonologie](Phonologie.md) · [Le verbe](Le-verbe.md) · [Le nom](Le-nom.md) · [La phrase](La-phrase.md) · [Nombres](Nombres.md) · [Lexique](Lexique.md) · [Exemples](Exemples.md) · [Avantages](Avantages.md) · [Couverture](Couverture.md) · [Décisions](Decisions.md) · [Outils](Outils.md)

# Lexique

## Comment se forment les mots

Les racines de 2 syllabes ne suffisent pas pour tout dire : avec la distance minimale de 2 traits, la grille n'en offre qu'environ 540, et le lexique en utilise 500. Les racines sont donc réservées aux concepts fréquents, et les autres mots se **composent** avec la grammaire déjà en place, sans règle nouvelle.

- **Nom composé** : les premières racines se placent devant la tête comme des épithètes, et la tête porte la trame et l'accent. kosa PIti-ta = à l'aube (commencer + jour) ; tifi LAma-wa = le professeur (école + personne).
- **Verbe composé** : la précision se place devant le verbe comme un adverbe, et le verbe prend l'accent. lepe PEsun = il blanchit (blanc + devenir).
- **Avec une particule** : la valence ou la phase après le verbe. jaji-pa ǁa = j'enseigne (faire apprendre) ; chaud + ǁa = chauffer ; mawa-pa ǀo = je me réveille (arrêter de dormir).
- **Synonyme** : un mot français rendu par une racine existante (regarder = maka, voir).
- **Nom ou verbe** : comme toute racine, un composé peut servir de nom ou de verbe (calcul / calculer = nombre + penser).

La liste vit dans `langue/data/composes.csv`. Une suite de racines peut toujours se lire littéralement : kosa PIti, c'est aussi « le début du jour ». Comme en chinois ou en toki pona, c'est le contexte qui tranche.

## Les racines

495 racines générées par `langue/generer_lexique.py` à partir de `langue/data/concepts.csv`. Racines de 2 syllabes prises dans la grille de base, au moins 2 traits de différence entre deux racines, sons les plus simples pour les concepts les plus fréquents, aucune racine commençant par x. Fichier généré par `outils/construire.py` : ne pas modifier à la main.

## Tableau croisé (démonstratifs et interrogatifs)

| | personne (-tu) | chose (-na) | lieu (-mu) | temps (-la) | manière (-ma) | quantité (-mo) | raison (-si) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| question (po-) | potu : qui | pona : quoi | pomu : où | pola : quand | poma : comment | pomo : combien | posi : pourquoi |
| proche (nu-) | nutu : celui-ci | nuna : ceci | numu : ici | nula : maintenant | numa : ainsi | numo : autant | nusi : pour ça |
| lointain (mi-) | mitu : celui-là | mina : cela | mimu : là-bas | mila : alors | mima : de cette façon-là | mimo : tant que ça | misi : pour cette raison-là |
| quelque (ne-) | netu : quelqu'un | nena : quelque chose | nemu : quelque part | nela : un jour | nema : d'une façon ou d'une autre | nemo : un peu | nesi : pour une raison quelconque |
| tout (ke-) | ketu : tout le monde | kena : tout | kemu : partout | kela : toujours | kema : de toutes les façons | kemo : en entier | kesi : pour toutes les raisons |
| aucun (ka-) | katu : personne | kana : rien | kamu : nulle part | kala : jamais | kama : en aucune façon | kamo : pas une miette | kasi : sans raison |

## Concepts

| Rang | Concept | Classe | Racine |
| --- | --- | --- | --- |
| 1 | être (copule) | verbe | niti |
| 2 | exister / y avoir | verbe | tuki |
| 3 | faire | verbe | papu |
| 4 | dire | verbe | talu |
| 5 | aller | verbe | muni |
| 6 | voir | verbe | maka |
| 7 | savoir | verbe | kupa |
| 8 | venir | verbe | tika |
| 9 | donner | verbe | kiku |
| 10 | prendre | verbe | nani |
| 11 | et | outil | tapi |
| 12 | ou | outil | pimi |
| 13 | mais | outil | kunu |
| 14 | si | outil | pilu |
| 15 | parce que | outil | malu |
| 16 | pour | outil | miki |
| 17 | comme | outil | litu |
| 18 | à cause de | outil | kini |
| 19 | chose | nom | pali |
| 20 | personne (être humain) | nom | lama |
| 21 | homme | nom | luta |
| 22 | femme | nom | tina |
| 23 | enfant | nom | laka |
| 24 | jour | nom | piti |
| 25 | temps | nom | nipa |
| 26 | main | nom | kita |
| 27 | œil | nom | lati |
| 28 | eau | nom | lapu |
| 29 | maison | nom | mami |
| 30 | nom | nom | lanu |
| 31 | grand | qualité | tupu |
| 32 | petit | qualité | pupi |
| 33 | bon | qualité | panu |
| 34 | mauvais | qualité | kuti |
| 35 | nouveau | qualité | muta |
| 36 | vieux | qualité | taku |
| 37 | beaucoup | qualité | mupu |
| 38 | peu | qualité | lupi |
| 39 | autre | qualité | puka |
| 40 | même | qualité | nata |
| 41 | manger | verbe | kaki |
| 42 | boire | verbe | nilu |
| 43 | mettre | verbe | niku |
| 44 | penser | verbe | tuni |
| 45 | vivre | verbe | kumi |
| 46 | mourir | verbe | mati |
| 47 | entendre | verbe | tili |
| 48 | parler | verbe | lini |
| 49 | travailler | verbe | naki |
| 50 | aimer | verbe | pipa |
| 51 | mère | nom | kipi |
| 52 | père | nom | liki |
| 53 | tête | nom | luku |
| 54 | cœur | nom | timu |
| 55 | corps | nom | pata |
| 56 | terre | nom | nuka |
| 57 | feu | nom | nimi |
| 58 | soleil | nom | kaju |
| 59 | nuit | nom | waku |
| 60 | année | nom | wuna |
| 61 | chemin | nom | nalo |
| 62 | mot | nom | tuto |
| 63 | ville | nom | lomu |
| 64 | ami | nom | sapa |
| 65 | long | qualité | jumu |
| 66 | court | qualité | piji |
| 67 | chaud | qualité | kawi |
| 68 | froid | qualité | pike |
| 69 | plein | qualité | sipu |
| 70 | vrai | qualité | moku |
| 71 | droit (à droite) | qualité | kuko |
| 72 | gauche | qualité | puno |
| 73 | près | qualité | kiwa |
| 74 | loin | qualité | lime |
| 75 | dormir | verbe | mawa |
| 76 | marcher | verbe | kopu |
| 77 | tenir | verbe | wipu |
| 78 | tuer | verbe | napo |
| 79 | frapper | verbe | nuji |
| 80 | couper | verbe | tota |
| 81 | ouvrir | verbe | sumi |
| 82 | tomber | verbe | tonu |
| 83 | s'asseoir | verbe | suti |
| 84 | se tenir debout | verbe | jutu |
| 85 | être couché | verbe | mano |
| 86 | courir | verbe | wupa |
| 87 | jouer | verbe | wapi |
| 88 | chanter | verbe | naju |
| 89 | compter | verbe | kuji |
| 90 | connaître | verbe | tusu |
| 91 | sentir (odeur) | verbe | mipe |
| 92 | craindre | verbe | meli |
| 93 | rire | verbe | pume |
| 94 | voler (dans l'air) | verbe | lila |
| 95 | nager | verbe | pine |
| 96 | tirer | verbe | jinu |
| 97 | pousser | verbe | tasa |
| 98 | jeter | verbe | taji |
| 99 | lier | verbe | nupe |
| 100 | coudre | verbe | temi |
| 101 | laver | verbe | juka |
| 102 | essuyer | verbe | lopa |
| 103 | gratter | verbe | miwi |
| 104 | creuser | verbe | wamu |
| 105 | fendre | verbe | pusa |
| 106 | percer | verbe | mepi |
| 107 | mordre | verbe | menu |
| 108 | sucer | verbe | luno |
| 109 | cracher | verbe | nawi |
| 110 | vomir | verbe | wita |
| 111 | souffler | verbe | kilo |
| 112 | respirer | verbe | japa |
| 113 | flotter | verbe | paja |
| 114 | couler (liquide) | verbe | tawa |
| 115 | geler | verbe | jani |
| 116 | gonfler | verbe | samu |
| 117 | brûler | verbe | muke |
| 118 | tourner | verbe | tepa |
| 119 | serrer | verbe | sunu |
| 120 | chasser | verbe | koka |
| 121 | lune | nom | tate |
| 122 | étoile | nom | sita |
| 123 | ciel | nom | pako |
| 124 | vent | nom | noli |
| 125 | pluie | nom | wuti |
| 126 | nuage | nom | tule |
| 127 | brouillard | nom | mulo |
| 128 | neige | nom | tipe |
| 129 | glace | nom | name |
| 130 | pierre | nom | puwu |
| 131 | sable | nom | masa |
| 132 | poussière | nom | wumi |
| 133 | montagne | nom | kisu |
| 134 | mer | nom | tuja |
| 135 | lac | nom | nisa |
| 136 | rivière | nom | kime |
| 137 | fumée | nom | peki |
| 138 | cendre | nom | nine |
| 139 | arbre | nom | sana |
| 140 | forêt | nom | muja |
| 141 | bâton | nom | peni |
| 142 | fruit | nom | tiju |
| 143 | graine | nom | mopa |
| 144 | feuille | nom | maji |
| 145 | racine | nom | satu |
| 146 | écorce | nom | tano |
| 147 | fleur | nom | miju |
| 148 | herbe | nom | tuwi |
| 149 | corde | nom | kape |
| 150 | animal | nom | jimi |
| 151 | poisson | nom | jiti |
| 152 | oiseau | nom | teti |
| 153 | chien | nom | nopu |
| 154 | pou | nom | kolu |
| 155 | serpent | nom | musu |
| 156 | ver | nom | lona |
| 157 | œuf | nom | nija |
| 158 | plume | nom | luli |
| 159 | corne | nom | sima |
| 160 | queue | nom | nasu |
| 161 | aile | nom | lipo |
| 162 | peau | nom | pute |
| 163 | viande | nom | wulu |
| 164 | sang | nom | jusi |
| 165 | os | nom | jija |
| 166 | graisse | nom | kuwo |
| 167 | cheveu | nom | juwi |
| 168 | oreille | nom | sopi |
| 169 | nez | nom | nafa |
| 170 | bouche | nom | joki |
| 171 | dent | nom | jiwu |
| 172 | langue (organe) | nom | mome |
| 173 | ongle | nom | wasi |
| 174 | pied | nom | leko |
| 175 | jambe | nom | wiko |
| 176 | genou | nom | tise |
| 177 | bras | nom | sali |
| 178 | ventre | nom | fuku |
| 179 | intestins | nom | piwe |
| 180 | cou | nom | mufi |
| 181 | dos | nom | pepo |
| 182 | sein | nom | jula |
| 183 | foie | nom | sike |
| 184 | épouse | nom | seni |
| 185 | mari | nom | pafi |
| 186 | sel | nom | tene |
| 187 | lourd | qualité | pujo |
| 188 | large | qualité | suko |
| 189 | épais | qualité | peju |
| 190 | mince | qualité | jeku |
| 191 | étroit | qualité | pewa |
| 192 | mouillé | qualité | jepi |
| 193 | sec | qualité | saja |
| 194 | lisse | qualité | powi |
| 195 | droit (rectiligne) | qualité | nifu |
| 196 | rond | qualité | kuse |
| 197 | tranchant | qualité | fini |
| 198 | émoussé | qualité | lelu |
| 199 | sale | qualité | note |
| 200 | pourri | qualité | kone |
| 201 | rouge | qualité | wiwa |
| 202 | vert | qualité | topo |
| 203 | jaune | qualité | jisa |
| 204 | blanc | qualité | lepe |
| 205 | noir | qualité | liwi |
| 206 | couleur | nom | wala |
| 207 | côté | nom | seka |
| 208 | aujourd'hui | nom | wino |
| 209 | demain | nom | nowa |
| 210 | hier | nom | kufu |
| 211 | fatigué | qualité | telo |
| 212 | école / cours | nom | tifi |
| 213 | rencontrer | verbe | woni |
| 214 | arriver | verbe | noko |
| 215 | mois | nom | wuji |
| 216 | frère / sœur | nom | wili |
| 217 | ranger | verbe | jato |
| 218 | chambre / pièce | nom | piso |
| 219 | chat | nom | towu |
| 220 | livre | nom | teke |
| 221 | écrire | verbe | suwu |
| 222 | pleurer | verbe | jake |
| 223 | vouloir | verbe | wisu |
| 224 | partir | verbe | tiwo |
| 225 | trouver | verbe | pawo |
| 226 | chercher | verbe | jipe |
| 227 | attendre | verbe | sisu |
| 228 | rester / demeurer | verbe | fuma |
| 229 | oui | outil | sino |
| 230 | non | outil | kije |
| 231 | heure | nom | tome |
| 232 | matin | nom | june |
| 233 | soir | nom | luwa |
| 234 | demander | verbe | tafu |
| 235 | répondre | verbe | jeta |
| 236 | comprendre | verbe | weka |
| 237 | croire | verbe | pele |
| 238 | devenir | verbe | pesu |
| 239 | commencer | verbe | kosa |
| 240 | finir | verbe | meto |
| 241 | porter | verbe | fika |
| 242 | laisser | verbe | wate |
| 243 | passer | verbe | loto |
| 244 | suivre | verbe | pase |
| 245 | aider | verbe | lale |
| 246 | perdre | verbe | siji |
| 247 | montrer | verbe | jupo |
| 248 | apprendre / étudier | verbe | jaji |
| 249 | oublier | verbe | jasu |
| 250 | sembler | verbe | niwe |
| 251 | changer | verbe | susa |
| 252 | sans | outil | loke |
| 253 | avant | outil | mewu |
| 254 | après | outil | jame |
| 255 | pendant | outil | pifu |
| 256 | aussi | outil | koto |
| 257 | très | outil | mole |
| 258 | seulement | outil | mafu |
| 259 | heureux | qualité | soku |
| 260 | triste | qualité | faki |
| 261 | seul | qualité | tufa |
| 262 | beau | qualité | muwe |
| 263 | facile | qualité | pope |
| 264 | difficile | qualité | sola |
| 265 | fort | qualité | lije |
| 266 | faible | qualité | wetu |
| 267 | rapide / vite | qualité | losi |
| 268 | lent | qualité | loja |
| 269 | jeune | qualité | leji |
| 270 | monde | nom | jile |
| 271 | pays | nom | fipi |
| 272 | endroit / lieu | nom | joma |
| 273 | fois | nom | liso |
| 274 | manière / façon | nom | jeli |
| 275 | raison | nom | sulo |
| 278 | porte | nom | luse |
| 279 | route / rue | nom | lesa |
| 281 | argent | nom | mejo |
| 282 | famille | nom | fame |
| 283 | roi / chef | nom | wuso |
| 284 | peuple | nom | toje |
| 285 | dieu | nom | tewe |
| 286 | esprit / âme | nom | wuwo |
| 287 | idée | nom | fito |
| 288 | bruit / son | nom | fune |
| 289 | voix | nom | kixi |
| 290 | lumière | nom | foti |
| 291 | ombre | nom | kuxa |
| 292 | air | nom | mefa |
| 293 | visage | nom | saso |
| 294 | doigt | nom | waje |
| 295 | nourriture | nom | jufa |
| 296 | pain | nom | mese |
| 297 | semaine | nom | femu |
| 298 | saison | nom | nixi |
| 299 | campagne | nom | mowo |
| 300 | champ | nom | fusi |
| 301 | jardin | nom | seme |
| 302 | village | nom | kowe |
| 303 | devant | nom | fomi |
| 304 | derrière | nom | jolo |
| 305 | dessus | nom | seto |
| 306 | dessous | nom | fopu |
| 307 | milieu | nom | jeno |
| 308 | bord | nom | wowu |
| 309 | dehors | nom | fena |
| 310 | haut | qualité | jujo |
| 311 | bas | qualité | wene |
| 312 | premier | qualité | wosa |
| 313 | dernier | qualité | nofi |
| 314 | tôt | qualité | faju |
| 315 | tard | qualité | lewo |
| 316 | acheter | verbe | fula |
| 317 | vendre | verbe | joju |
| 318 | payer | verbe | puxi |
| 319 | envoyer | verbe | fonu |
| 320 | recevoir | verbe | pufo |
| 321 | lire | verbe | sewi |
| 322 | crier | verbe | neje |
| 323 | toucher | verbe | sawe |
| 324 | fermer | verbe | kifo |
| 325 | cacher | verbe | fupo |
| 326 | garder | verbe | nono |
| 327 | choisir | verbe | seju |
| 328 | gagner | verbe | jewa |
| 329 | essayer | verbe | lafi |
| 330 | monter | verbe | jote |
| 331 | descendre | verbe | welo |
| 332 | retourner / revenir | verbe | suje |
| 333 | entrer | verbe | kofi |
| 334 | sortir | verbe | fisa |
| 335 | construire / fabriquer | verbe | kojo |
| 336 | casser | verbe | fuwi |
| 337 | réparer | verbe | lowe |
| 338 | cuire | verbe | lufu |
| 339 | utiliser / se servir | verbe | mixa |
| 340 | ressentir | verbe | wifi |
| 341 | souffrir | verbe | wafa |
| 342 | guérir | verbe | sone |
| 343 | naître | verbe | wopo |
| 344 | espérer | verbe | moso |
| 345 | rêver | verbe | somo |
| 346 | combattre / se battre | verbe | fepa |
| 347 | remplir | verbe | fasu |
| 348 | couvrir | verbe | wewi |
| 349 | ajouter | verbe | nuxu |
| 350 | enlever / retirer | verbe | paxu |
| 351 | partager | verbe | toso |
| 352 | conduire / guider | verbe | fiwu |
| 353 | voyager | verbe | lifa |
| 354 | réussir | verbe | falo |
| 355 | permettre | verbe | jawo |
| 356 | refuser | verbe | ŋuku |
| 357 | accepter | verbe | taxo |
| 358 | promettre | verbe | maxe |
| 359 | mentir | verbe | suxi |
| 360 | décider | verbe | juxu |
| 361 | préparer | verbe | ŋanu |
| 362 | se souvenir | verbe | lixu |
| 363 | remercier / merci | verbe | foko |
| 364 | saluer / bonjour | verbe | pefe |
| 365 | embrasser | verbe | toxu |
| 366 | danser | verbe | naŋa |
| 367 | sauter | verbe | jefu |
| 368 | lever | verbe | sufe |
| 369 | plier | verbe | wufe |
| 370 | mélanger | verbe | felu |
| 371 | verser | verbe | luxa |
| 372 | planter / cultiver | verbe | ŋapi |
| 373 | goûter | verbe | fowa |
| 374 | détester / haïr | verbe | texa |
| 375 | manquer | verbe | foji |
| 376 | ressembler | verbe | mexu |
| 377 | se marier | verbe | kexu |
| 378 | dérober | verbe | noxa |
| 379 | riche | qualité | paŋi |
| 380 | pauvre | qualité | sefa |
| 381 | malade | qualité | sifo |
| 382 | important | qualité | ŋipu |
| 383 | propre | qualité | tiŋi |
| 384 | libre | qualité | sofu |
| 385 | prêt | qualité | puŋu |
| 386 | vide | qualité | lofo |
| 387 | sûr / certain | qualité | fije |
| 388 | calme | qualité | ŋika |
| 389 | doux | qualité | fete |
| 390 | dur | qualité | kaxe |
| 391 | mou | qualité | muxo |
| 392 | clair | qualité | wojo |
| 393 | sombre | qualité | tefo |
| 394 | bleu | qualité | maŋu |
| 395 | profond | qualité | moxi |
| 396 | étranger / inconnu | qualité | piŋa |
| 397 | courbe / courbé | qualité | sojo |
| 398 | ensemble | qualité | jese |
| 399 | donc | outil | poxa |
| 400 | puis / ensuite | outil | tuxe |
| 401 | entre | outil | sixa |
| 402 | contre | outil | nefe |
| 403 | trop | outil | saxu |
| 404 | assez | outil | feja |
| 405 | presque | outil | ŋali |
| 406 | table | nom | fewe |
| 407 | lit | nom | feso |
| 408 | mur | nom | jeje |
| 409 | toit | nom | laŋi |
| 410 | fenêtre | nom | fose |
| 411 | vêtement | nom | jofe |
| 412 | chaussure | nom | nexo |
| 413 | sac | nom | sese |
| 414 | boîte | nom | jaxa |
| 415 | couteau | nom | ŋito |
| 416 | outil | nom | ŋoni |
| 417 | arme | nom | fafo |
| 418 | bateau | nom | neŋi |
| 419 | voiture | nom | wexi |
| 420 | roue | nom | jixo |
| 421 | bois | nom | ŋute |
| 422 | métal / fer | nom | miŋe |
| 423 | papier | nom | meŋa |
| 424 | image | nom | ŋemi |
| 425 | signe | nom | niŋo |
| 426 | fête | nom | ŋume |
| 427 | marché | nom | ŋomu |
| 428 | histoire / récit | nom | fife |
| 429 | langage | nom | ŋepa |
| 430 | nombre | nom | ŋota |
| 431 | partie | nom | ŋeti |
| 432 | bébé | nom | toŋa |
| 433 | ennemi | nom | koŋu |
| 434 | voisin | nom | fefi |
| 435 | joie | nom | teŋu |
| 436 | colère | nom | ŋulu |
| 438 | faim | nom | waxo |
| 439 | soif | nom | ŋuno |
| 441 | guerre | nom | woxu |
| 442 | paix | nom | kuŋe |
| 443 | loi | nom | taŋe |
| 444 | lait | nom | keŋi |
| 445 | riz | nom | tuŋo |
| 446 | légume | nom | nuŋe |
| 447 | sucre | nom | noŋu |
| 448 | huile | nom | ŋako |
| 449 | cheval | nom | laxe |
| 450 | vache | nom | fixu |
| 451 | mouton | nom | jaŋu |
| 452 | poule | nom | ŋiji |
| 453 | cochon | nom | ŋuwa |
| 454 | insecte | nom | wixe |
| 455 | île | nom | ŋusa |
| 456 | trou | nom | siŋu |
| 457 | été | nom | wiŋi |
| 458 | hiver | nom | fuxa |

## Composés

245 mots formés de plusieurs racines, d'après `langue/data/composes.csv`. Les premières racines sont des épithètes (ou des adverbes devant un verbe), la dernière porte la trame et l'accent ; ǁa (causatif) et ǀ… (phase) se placent après le verbe.

| Mot | Composition | Forme | Classe |
| --- | --- | --- | --- |
| acide | mordre + eau | menu LApu | nom |
| aigle | grand + oiseau | tupu TEti | nom |
| aimant | métal + tirer | miŋe JInu | nom |
| allumer | brûler + ǁa | muke ǁa | verbe |
| analyse | partie + voir | ŋeti MAka | nom |
| analyser | partie + voir | ŋeti MAka | verbe |
| approcher | près + aller | kiwa MUni | verbe |
| astronomie | étoile + savoir | sita KUpa | nom |
| atome | petit + partie | pupi ŊEti | nom |
| aube | commencer + jour | kosa PIti | nom |
| aurore | commencer + jour | kosa PIti | nom |
| automne | vieux + saison | taku NIxi | nom |
| autour | tourner + bord | tepa WOwu | nom |
| autrefois | vieux + temps | taku NIpa | nom |
| avion | voler + bateau | lila NEŋi | nom |
| bactérie | petit + vivre | pupi KUmi | nom |
| barbe | visage + cheveu | saso JUwi | nom |
| barrage | eau + mur | lapu JEje | nom |
| batterie | métal + feu + boîte | miŋe nimi JAxa | nom |
| bibliothèque | livre + maison | teke MAmi | nom |
| bientôt | près + temps | kiwa NIpa | nom |
| biologie | vivre + savoir | kumi KUpa | nom |
| blanchir | blanc + devenir | lepe PEsu | verbe |
| blesser | souffrir + faire | wafa PApu | verbe |
| boue | mouillé + terre | jepi NUka | nom |
| boutique | vendre + maison | joju MAmi | nom |
| branche | arbre + bras | sana SAli | nom |
| brise | petit + vent | pupi NOli | nom |
| buisson | petit + arbre | pupi SAna | nom |
| bureau | travailler + chambre | naki PIso | nom |
| bâtiment | grand + maison | tupu MAmi | nom |
| caillou | petit + pierre | pupi PUwu | nom |
| calcul | nombre + penser | ŋota TUni | nom |
| calculatrice | compter + outil | kuji ŊOni | nom |
| calculer | nombre + penser | ŋota TUni | verbe |
| canard | eau + oiseau | lapu TEti | nom |
| capitale | chef + ville | wuso LOmu | nom |
| capteur | ressentir + outil | wifi ŊOni | nom |
| cellule | petit + boîte | pupi JAxa | nom |
| cercle | rond + chemin | kuse NAlo | nom |
| cerveau | penser + tête | tuni LUku | nom |
| chaise | s'asseoir + outil | suti ŊOni | nom |
| chanteur | chanter + personne | naju KAtu | nom |
| chapeau | tête + vêtement | luku JOfe | nom |
| charbon | feu + pierre | nimi PUwu | nom |
| chasseur | chasser + personne | koka KAtu | nom |
| chauffer | chaud + ǁa | kawi ǁa | verbe |
| chercheur | chercher + personne | jipe KAtu | nom |
| chimie | mélanger + savoir | felu KUpa | nom |
| château | roi + maison | wuso MAmi | nom |
| climat | air + saison | mefa NIxi | nom |
| clé | porte + outil | luse ŊOni | nom |
| code | signe + langage | niŋo ŊEpa | nom |
| colline | petit + montagne | pupi KIsu | nom |
| conception | penser + construire | tuni KOjo | nom |
| concevoir | penser + construire | tuni KOjo | verbe |
| continuer | faire + ǀe | papu ǀe | verbe |
| crépuscule | finir + jour | meto PIti | nom |
| cuillère | manger + outil | kaki ŊOni | nom |
| cuisine | cuire + chambre | lufu PIso | nom |
| côte | mer + bord | tuja WOwu | nom |
| dessin | image + faire | ŋemi PApu | nom |
| dessiner | image + faire | ŋemi PApu | verbe |
| donnée | nombre + chose | ŋota PAli | nom |
| désert | sec + terre | saja NUka | nom |
| enseigner | apprendre + ǁa | jaji ǁa | verbe |
| ermite | seul + personne | tufa KAtu | nom |
| escalier | monter + chemin | jote NAlo | nom |
| espace | vide + endroit | lofo JOma | nom |
| espèce | vivre + famille | kumi FAme | nom |
| expliquer | comprendre + ǁa | weka ǁa | verbe |
| expérience | essayer + chose | lafi PAli | nom |
| expérimenter | essayer + chose | lafi PAli | verbe |
| fil | métal + corde | miŋe KApe | nom |
| fille | femme + enfant | tina LAka | nom |
| fils | homme + enfant | luta LAka | nom |
| fleuve | grand + rivière | tupu KIme | nom |
| foule | beaucoup + personne | mupu KAtu | nom |
| four | cuire + boîte | lufu JAxa | nom |
| fraction | partie + nombre | ŋeti ŊOta | nom |
| frontière | pays + bord | fipi WOwu | nom |
| galaxie | étoile + famille | sita FAme | nom |
| gant | main + vêtement | kita JOfe | nom |
| garçon | homme + enfant | luta LAka | nom |
| gaz | air + chose | mefa PAli | nom |
| grand-mère | vieux + mère | taku KIpi | nom |
| grand-père | vieux + père | taku LIki | nom |
| grandir | grand + devenir | tupu PEsu | verbe |
| gravité | terre + tirer | nuka JInu | nom |
| gène | graine + signe | mopa NIŋo | nom |
| hypothèse | essayer + idée | lafi FIto | nom |
| hôpital | guérir + maison | sone MAmi | nom |
| hôtel | dormir + maison | mawa MAmi | nom |
| infini | sans + finir | loke MEto | qualité |
| information | savoir + chose | kupa PAli | nom |
| ingénierie | construire + savoir | kojo KUpa | nom |
| ingénieur | construire + personne | kojo KAtu | nom |
| internet | monde + lier + corde | jile nupe KApe | nom |
| inventer | nouveau + faire | muta PApu | verbe |
| jaunir | jaune + devenir | jisa PEsu | verbe |
| laboratoire | essayer + maison | lafi MAmi | nom |
| lampe | lumière + outil | foti ŊOni | nom |
| larme | œil + eau | lati LApu | nom |
| lettre | écrire + papier | suwu MEŋa | nom |
| levier | lever + bâton | sufe PEni | nom |
| ligne | mince + chemin | jeku NAlo | nom |
| liquide | couler + chose | tawa PAli | nom |
| longtemps | long + temps | jumu NIpa | nom |
| loup | forêt + chien | muja NOpu | nom |
| lèvre | bouche + bord | joki WOwu | nom |
| machine | travailler + outil | naki ŊOni | nom |
| magasin | vendre + maison | joju MAmi | nom |
| manteau | froid + vêtement | pike JOfe | nom |
| marchand | vendre + personne | joju KAtu | nom |
| masse | lourd + chose | pujo PAli | nom |
| mathématiques | nombre + savoir | ŋota KUpa | nom |
| matériau | construire + chose | kojo PAli | nom |
| mesure | grand + compter | tupu KUji | nom |
| mesurer | grand + compter | tupu KUji | verbe |
| midi | milieu + jour | jeno PIti | nom |
| minuit | milieu + nuit | jeno WAku | nom |
| minute | petit + heure | pupi TOme | nom |
| modèle | petit + image | pupi ŊEmi | nom |
| moitié | milieu + partie | jeno ŊEti | nom |
| molécule | lier + partie | nupe ŊEti | nom |
| moteur | tourner + outil | tepa ŊOni | nom |
| mouiller | mouillé + ǁa | jepi ǁa | verbe |
| mouvement | changer + endroit | susa JOma | nom |
| multiplication | beaucoup + ajouter | mupu NUxu | nom |
| multiplier | beaucoup + ajouter | mupu NUxu | verbe |
| murmurer | doux + parler | fete LIni | verbe |
| muscle | fort + viande | lije WUlu | nom |
| médecin | guérir + personne | sone KAtu | nom |
| médecine | guérir + savoir | sone KUpa | nom |
| médicament | guérir + chose | sone PAli | nom |
| méthode | savoir + chemin | kupa NAlo | nom |
| nerf | ressentir + corde | wifi KApe | nom |
| nettoyer | propre + ǁa | tiŋi ǁa | verbe |
| noircir | noir + devenir | liwi PEsu | verbe |
| nourrir | manger + ǁa | kaki ǁa | verbe |
| nouvelle | nouveau + mot | muta TUto | nom |
| océan | grand + mer | tupu TUja | nom |
| onde | tourner + chemin | tepa NAlo | nom |
| orage | fort + pluie | lije WUti | nom |
| ordinateur | penser + boîte | tuni JAxa | nom |
| organe | corps + partie | pata ŊEti | nom |
| orteil | pied + doigt | leko WAje | nom |
| ouvrier | travailler + personne | naki KAtu | nom |
| oxygène | vivre + air | kumi MEfa | nom |
| pantalon | jambe + vêtement | wiko JOfe | nom |
| paysan | champ + personne | fusi KAtu | nom |
| peindre | couleur + mettre | wala NIku | verbe |
| physique | chose + savoir | pali KUpa | nom |
| plage | mer + bord | tuja WOwu | nom |
| plan | construire + image | kojo ŊEmi | nom |
| planète | ciel + terre | pako NUka | nom |
| point | petit + signe | pupi NIŋo | nom |
| pont | rivière + chemin | kime NAlo | nom |
| port | bateau + endroit | neŋi JOma | nom |
| pouce | grand + doigt | tupu WAje | nom |
| preuve | vrai + signe | moku NIŋo | nom |
| printemps | nouveau + saison | muta NIxi | nom |
| problème | difficile + chose | sola PAli | nom |
| professeur | école + personne | tifi KAtu | nom |
| programme | écrire + chemin | suwu NAlo | nom |
| programmer | écrire + chemin | suwu NAlo | verbe |
| prouver | vrai + montrer | moku JUpo | verbe |
| pâlir | blanc + devenir | lepe PEsu | verbe |
| pêcheur | poisson + personne | jiti KAtu | nom |
| raconter | histoire + dire | fife TAlu | verbe |
| radio | loin + son | lime FUne | nom |
| refroidir | froid + ǁa | pike ǁa | verbe |
| reine | femme + roi | tina WUso | nom |
| restaurant | manger + maison | kaki MAmi | nom |
| rive | rivière + bord | kime WOwu | nom |
| robot | métal + personne | miŋe KAtu | nom |
| rocher | grand + pierre | tupu PUwu | nom |
| rougir | rouge + devenir | wiwa PEsu | verbe |
| ruisseau | petit + rivière | pupi KIme | nom |
| réchauffer | chaud + ǁa | kawi ǁa | verbe |
| réseau | lier + corde | nupe KApe | nom |
| résultat | finir + chose | meto PAli | nom |
| réveiller | dormir + ǀo + ǁa | mawa ǀo ǁa | verbe |
| s'approcher | près + aller | kiwa MUni | verbe |
| s'assombrir | sombre + devenir | tefo PEsu | verbe |
| s'endormir | dormir + ǀa | mawa ǀa | verbe |
| s'éloigner | loin + aller | lime MUni | verbe |
| salir | sale + ǁa | note ǁa | verbe |
| salive | bouche + eau | joki LApu | nom |
| santé | bon + corps | panu PAta | nom |
| science | vrai + savoir | moku KUpa | nom |
| scientifique | savoir + personne | kupa KAtu | nom |
| se reposer | calme + rester | ŋika FUma | verbe |
| se réveiller | dormir + ǀo | mawa ǀo | verbe |
| se taire | parler + ǀo | lini ǀo | verbe |
| secret | cacher + chose | fupo PAli | nom |
| soldat | guerre + personne | woxu KAtu | nom |
| soupe | eau + nourriture | lapu JUfa | nom |
| sourcil | œil + cheveu | lati JUwi | nom |
| sourire | petit + rire | pupi PUme | verbe |
| souris | petit + animal | pupi JImi | nom |
| sueur | peau + eau | pute LApu | nom |
| sécher | sec + ǁa | saja ǁa | verbe |
| tasse | boire + outil | nilu ŊOni | nom |
| technique | faire + manière | papu JEli | nom |
| technologie | outil + savoir | ŋoni KUpa | nom |
| temple | dieu + maison | tewe MAmi | nom |
| température | chaud + nombre | kawi ŊOta | nom |
| tempête | fort + vent | lije NOli | nom |
| théorie | savoir + idée | kupa FIto | nom |
| tonnerre | ciel + bruit | pako FUne | nom |
| tour | haut + maison | jujo MAmi | nom |
| transport | aller + outil | muni ŊOni | nom |
| transporter | porter + aller | fika MUni | verbe |
| tronc | arbre + corps | sana PAta | nom |
| tunnel | dessous + chemin | fopu NAlo | nom |
| tuyau | eau + chemin | lapu NAlo | nom |
| téléphone | loin + voix | lime KIxi | nom |
| télévision | loin + image | lime ŊEmi | nom |
| univers | tout + monde | kena JIle | nom |
| université | grand + école | tupu TIfi | nom |
| usine | fabriquer + maison | kojo MAmi | nom |
| vaccin | contre + malade | nefe SIfo | nom |
| vallée | bas + terre | wene NUka | nom |
| vendeur | vendre + personne | joju KAtu | nom |
| verdir | vert + devenir | topo PEsu | verbe |
| verre | boire + outil | nilu ŊOni | nom |
| vider | vide + ǁa | lofo ǁa | verbe |
| vieillir | vieux + devenir | taku PEsu | verbe |
| virus | petit + malade | pupi SIfo | nom |
| volcan | feu + montagne | nimi KIsu | nom |
| voleur | dérober + personne | noxa KAtu | nom |
| éclair | ciel + feu | pako NImi | nom |
| écran | image + mur | ŋemi JEje | nom |
| écrivain | écrire + personne | suwu KAtu | nom |
| église | dieu + maison | tewe MAmi | nom |
| électricité | métal + feu | miŋe NImi | nom |
| électrique | métal + feu | miŋe NImi | qualité |
| élève | apprendre + enfant | jaji LAka | nom |
| élément | premier + chose | wosa PAli | nom |
| énergie | fort + chose | lije PAli | nom |
| équation | même + signe | nata NIŋo | nom |
| étudiant | apprendre + personne | jaji KAtu | nom |
| évoluer | lent + changer | loja SUsa | verbe |
| évolution | lent + changer | loja SUsa | nom |

## Synonymes

183 mots français rendus par une racine existante.

| Mot | Rendu par | Racine |
| --- | --- | --- |
| achever | finir | meto |
| addition | ajouter | nuxu |
| additionner | ajouter | nuxu |
| adorer | aimer | pipa |
| affirmer | dire | talu |
| aide | aider | lale |
| amener | conduire | fiwu |
| amie | ami | sapa |
| amour | aimer | pipa |
| an | année | wuna |
| ancien | vieux | taku |
| annoncer | dire | talu |
| appeler | nom | lanu |
| apporter | porter | fika |
| arrêter | finir | meto |
| attaquer | combattre | fepa |
| atteindre | arriver | noko |
| attraper | prendre | nani |
| battre | frapper | nuji |
| bavarder | parler | lini |
| beauté | beau | muwe |
| bien | bon | panu |
| bonheur | joie | teŋu |
| brillant | clair | wojo |
| briser | casser | fuwi |
| brûlant | chaud | kawi |
| camarade | ami | sapa |
| chaleur | chaud | kawi |
| chanson | chanter | naju |
| choix | choisir | seju |
| classe | école | tifi |
| conserver | garder | nono |
| considérer | penser | tuni |
| content | heureux | soku |
| copain | ami | sapa |
| courant | couler | tawa |
| croiser | rencontrer | woni |
| créer | faire | papu |
| cueillir | prendre | nani |
| cuisiner | cuire | lufu |
| danse | danser | naŋa |
| deviner | croire | pele |
| différent | autre | puka |
| diriger | conduire | fiwu |
| discuter | parler | lini |
| diviser | partager | toso |
| division | partager | toso |
| douleur | souffrir | wafa |
| début | commencer | kosa |
| débuter | commencer | kosa |
| décision | décider | juxu |
| déclarer | dire | talu |
| découvrir | trouver | pawo |
| défendre | garder | nono |
| démarrer | commencer | kosa |
| dépenser | payer | puxi |
| désirer | vouloir | wisu |
| emporter | prendre | nani |
| environ | presque | ŋali |
| espoir | espérer | moso |
| estimer | penser | tuni |
| estomac | ventre | fuku |
| fatiguer | fatigué | telo |
| fin | finir | meto |
| fixer | voir | maka |
| force | fort | lije |
| frais | froid | pike |
| gamin | enfant | laka |
| gens | personne | katu |
| gentil | bon | panu |
| glacé | froid | pike |
| gorge | cou | mufi |
| gros | grand | tupu |
| habiter | vivre | kumi |
| humide | mouillé | jepi |
| hurler | crier | neje |
| imaginer | penser | tuni |
| immense | grand | tupu |
| instant | temps | nipa |
| jeu | jouer | wapi |
| joli | beau | muwe |
| journée | jour | piti |
| joyeux | heureux | soku |
| laid | mauvais | kuti |
| lancer | jeter | taji |
| liberté | libre | sofu |
| lorsque | quand | pola |
| lutter | combattre | fepa |
| là | ici | numu |
| mal | mauvais | kuti |
| maladie | malade | sifo |
| maman | mère | kipi |
| matinée | matin | june |
| matière | chose | pali |
| mener | conduire | fiwu |
| mensonge | mentir | suxi |
| mignon | beau | muwe |
| minuscule | petit | pupi |
| moment | temps | nipa |
| mort | mourir | mati |
| musique | chanter | naju |
| méchant | mauvais | kuti |
| mélange | mélanger | felu |
| mémoire | se souvenir | lixu |
| naissance | naître | wopo |
| neiger | neige | tipe |
| neuf | nouveau | muta |
| nommer | nom | lanu |
| obscur | sombre | tefo |
| observer | voir | maka |
| obtenir | recevoir | pufo |
| offrir | donner | kiku |
| papa | père | liki |
| pareil | même | nata |
| parent | père | liki |
| parole | mot | tuto |
| pensée | penser | tuni |
| peur | craindre | meli |
| placer | mettre | niku |
| plante | herbe | tuwi |
| pleuvoir | pluie | wuti |
| poids | lourd | pujo |
| pomme | fruit | tiju |
| poser | mettre | niku |
| posséder | garder | nono |
| pression | serrer | sunu |
| principal | important | ŋipu |
| produire | faire | papu |
| promesse | promettre | maxe |
| prononcer | dire | talu |
| protéger | garder | nono |
| prénom | nom | lanu |
| prêter | donner | kiku |
| question | demander | tafu |
| quitter | partir | tiwo |
| recherche | chercher | jipe |
| rechercher | chercher | jipe |
| reconnaître | connaître | tusu |
| regarder | voir | maka |
| rentrer | retourner | suje |
| rouler | tourner | tepa |
| réaction | répondre | jeta |
| réfléchir | penser | tuni |
| réponse | répondre | jeta |
| rêve | rêver | somo |
| s'en aller | partir | tiwo |
| saisir | prendre | nani |
| salé | sel | tene |
| sauver | aider | lale |
| se coucher | être couché | mano |
| se promener | marcher | kopu |
| se rappeler | se souvenir | lixu |
| semblable | même | nata |
| silence | calme | ŋika |
| soigner | guérir | sone |
| soirée | soir | luwa |
| sol | terre | nuka |
| solide | dur | kaxe |
| souhaiter | vouloir | wisu |
| soustraction | enlever | paxu |
| soustraire | enlever | paxu |
| souvenir | se souvenir | lixu |
| sucré | sucre | noŋu |
| supposer | croire | pele |
| surface | dessus | seto |
| taper | frapper | nuji |
| terminer | finir | meto |
| trancher | couper | tota |
| travail | travailler | naki |
| tristesse | triste | faki |
| vaincre | gagner | jewa |
| vie | vivre | kumi |
| visiter | voir | maka |
| vitesse | rapide | losi |
| voyage | voyager | lifa |
| vraiment | vrai | moku |
| vérité | vrai | moku |
| vérité | vrai | moku |
| âgé | vieux | taku |
| écouter | entendre | tili |
| écrit | écrire | suwu |
| égal | même | nata |
| énorme | grand | tupu |
