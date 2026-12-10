[Accueil](Accueil.md) · [Prononciation](Prononciation.md) · [Phonologie](Phonologie.md) · [Le verbe](Le-verbe.md) · [Le nom](Le-nom.md) · [La phrase](La-phrase.md) · [Nombres](Nombres.md) · [Lexique](Lexique.md) · [Exemples](Exemples.md) · [Avantages](Avantages.md) · [Couverture](Couverture.md) · [Décisions](Decisions.md) · [Outils](Outils.md)

# Lexique

## Comment se forment les mots

Les racines de 2 syllabes ne suffisent pas pour tout dire : avec la distance minimale de 2 traits, la grille n'en offre qu'environ 540, et le lexique en utilise 489. Les racines sont donc réservées aux concepts fréquents, et les autres mots se **composent** avec la grammaire déjà en place, sans règle nouvelle.

- **Nom composé** : les premières racines se placent devant la tête comme des épithètes, et la tête porte la trame et l'accent. kosa PIti-ta = à l'aube (commencer + jour) ; tifi LAma-wa = le professeur (école + personne).
- **Verbe composé** : la précision se place devant le verbe comme un adverbe, et le verbe prend l'accent. lepe PEsun = il blanchit (blanc + devenir).
- **Avec une particule** : la valence ou la phase après le verbe. jaji-pa ǁa = j'enseigne (faire apprendre) ; chaud + ǁa = chauffer ; mawa-pa ǀo = je me réveille (arrêter de dormir).
- **Synonyme** : un mot français rendu par une racine existante (regarder = maka, voir).
- **Nom ou verbe** : comme toute racine, un composé peut servir de nom ou de verbe (calcul / calculer = nombre + penser).

La liste vit dans `langue/data/composes.csv`. Une suite de racines peut toujours se lire littéralement : kosa PIti, c'est aussi « le début du jour ». Comme en chinois ou en toki pona, c'est le contexte qui tranche.

## Les racines

489 racines générées par `langue/generer_lexique.py` à partir de `langue/data/concepts.csv`. Racines de 2 syllabes prises dans la grille de base, au moins 2 traits de différence entre deux racines, sons les plus simples pour les concepts les plus fréquents, aucune racine commençant par x. Fichier généré par `outils/construire.py` : ne pas modifier à la main.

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
| 239 | commencer | verbe | kosa |
| 240 | finir | verbe | meto |
| 241 | porter | verbe | fika |
| 242 | laisser | verbe | wate |
| 243 | passer | verbe | loto |
| 244 | suivre | verbe | pase |
| 245 | aider | verbe | lale |
| 246 | perdre | verbe | siji |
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
| 281 | argent | nom | mejo |
| 282 | famille | nom | fame |
| 283 | roi / chef | nom | wuso |
| 284 | peuple | nom | toje |
| 285 | dieu | nom | tewe |
| 286 | esprit / âme | nom | wuwo |
| 287 | idée | nom | fito |
| 288 | bruit / son | nom | fune |
| 289 | voix | nom | kixi |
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
| 433 | ennemi | nom | koŋu |
| 434 | voisin | nom | fefi |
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
| 459 | mesurer | verbe | lajo |
| 460 | dépendre | verbe | sile |
| 461 | causer | verbe | wema |

## Composés

2193 mots formés de plusieurs racines, d'après `langue/data/composes.csv`. Les premières racines sont des épithètes (ou des adverbes devant un verbe), la dernière porte la trame et l'accent ; ǁa (causatif) et ǀ… (phase) se placent après le verbe.

| Mot | Composition | Forme | Classe |
| --- | --- | --- | --- |
| abandon | laisser + partir + fois | wate tiwo LIso | nom |
| abeille | sucre + insecte | noŋu WIxe | nom |
| abonnement | temps + payer + manière | nipa puxi JEli | nom |
| abonné | temps + payer + personne | nipa puxi KAtu | nom |
| abordable | payer + facile | puxi POpe | qualité |
| abriter | dehors + garder | fena NOno | verbe |
| absence | sans + être + endroit | loke niti JOma | nom |
| absolu | sans + bord + plein | loke wowu SIpu | qualité |
| abus | utiliser + trop + manière | mixa saxu JEli | nom |
| accent | voix + fort + signe | kixi lije NIŋo | nom |
| accessible | entrer + facile | kofi POpe | qualité |
| accessoire | ajouter + outil | nuxu ŊOni | nom |
| accident | mauvais + arriver + fois | kuti noko LIso | nom |
| accompagnement | suivre + aider + manière | pase lale JEli | nom |
| accord | accepter + ensemble + idée | taxo jese FIto | nom |
| accroître | grand + ǀa + ǁa | tupu ǀa ǁa | verbe |
| accueil | arriver + recevoir + manière | noko pufo JEli | nom |
| accueillir | arriver + recevoir | noko PUfo | verbe |
| accuser | faire + mauvais + dire | papu kuti TAlu | verbe |
| accès | entrer + chemin | kofi NAlo | nom |
| accélérer | rapide + ǀa + ǁa | losi ǀa ǁa | verbe |
| achat | acheter + fois | fula LIso | nom |
| acide | mordre + eau | menu LApu | nom |
| acte | faire + fois | papu LIso | nom |
| acteur | histoire + jouer + personne | fife wapi KAtu | nom |
| actif | faire + fort | papu LIje | qualité |
| actionnaire | argent + partie + personne | mejo ŋeti KAtu | nom |
| actualité | aujourd'hui + nouveau + histoire | wino muta FIfe | nom |
| actuellement | aujourd'hui + même | wino NAta | qualité |
| adhérent | accepter + ensemble + personne | taxo jese KAtu | nom |
| adhésion | accepter + ensemble + fois | taxo jese LIso | nom |
| adjoint | conduire + aider + personne | fiwu lale KAtu | nom |
| administrateur | ranger + conduire + personne | jato fiwu KAtu | nom |
| administratif | loi + ranger + propre | taŋe jato TIŋi | qualité |
| adolescence | enfant + grand + temps | laka tupu NIpa | nom |
| adolescent | jeune + grand + enfant | leji tupu LAka | nom |
| adresse | maison + écrire + signe | mami suwu NIŋo | nom |
| adulte | grand + être + personne | tupu niti KAtu | nom |
| affaire | faire + idée | papu FIto | nom |
| affecter | toucher + changer | sawe SUsa | verbe |
| affection | aimer + cœur | pipa TImu | nom |
| affichage | voir + papier + fois | maka meŋa LIso | nom |
| affiche | papier + voir + ǁa | meŋa MAka ǁa | verbe |
| agence | aider + travailler + endroit | lale naki JOma | nom |
| agenda | jour + préparer + livre | piti ŋanu TEke | nom |
| agenouiller | genou + mettre | tise NIku | verbe |
| agent | faire + envoyer + personne | papu fonu KAtu | nom |
| agglomération | ville + près + endroit | lomu kiwa JOma | nom |
| agricole | champ + planter + propre | fusi ŋapi TIŋi | qualité |
| agriculteur | champ + planter + personne | fusi ŋapi KAtu | nom |
| agriculture | champ + planter + manière | fusi ŋapi JEli | nom |
| agréable | ressentir + bon | wifi PAnu | qualité |
| aigle | grand + oiseau | tupu TEti | nom |
| aileron | petit + aile | pupi LIpo | nom |
| ailleurs | endroit + autre | joma PUka | qualité |
| aimant | métal + tirer | miŋe JInu | nom |
| aire | bord + large + endroit | wowu suko JOma | nom |
| aise | sans + difficile + calme | loke sola ŊIka | qualité |
| aisément | faire + facile | papu POpe | qualité |
| alarme | craindre + dire + bruit | meli talu FUne | nom |
| album | image + livre | ŋemi TEke | nom |
| alerte | craindre + dire + mot | meli talu TUto | nom |
| alimentaire | nourriture + manger + propre | jufa kaki TIŋi | qualité |
| alinéa | écrire + couper + partie | suwu tota ŊEti | nom |
| allaiter | sein + lait + donner | jula keŋi KIku | verbe |
| alliance | promettre + lier + manière | maxe nupe JEli | nom |
| allié | ensemble + combattre + personne | jese fepa KAtu | nom |
| allumer | brûler + ǁa | muke ǁa | verbe |
| alternance | autre + suivre + fois | puka pase LIso | nom |
| alternatif | autre + choisir + libre | puka seju SOfu | qualité |
| alternative | autre + choisir + chemin | puka seju NAlo | nom |
| altitude | terre + haut + nombre | nuka jujo ŊOta | nom |
| amateur | aimer + personne | pipa KAtu | nom |
| ambassadeur | pays + envoyer + personne | fipi fonu KAtu | nom |
| ambiance | ressentir + ensemble + air | wifi jese MEfa | nom |
| ambitieux | vouloir + haut | wisu JUjo | qualité |
| ambition | haut + vouloir + idée | jujo wisu FIto | nom |
| amende | loi + mauvais + argent | taŋe kuti MEjo | nom |
| amitié | ami + lier + heureux | sapa nupe SOku | nom |
| amont | rivière + haut | kime JUjo | qualité |
| amoureux | aimer + heureux | pipa SOku | qualité |
| ampleur | grand + large + nombre | tupu suko ŊOta | nom |
| amusant | rire + facile | pume POpe | qualité |
| amuser | rire + ǁa | pume ǁa | verbe |
| améliorer | bon + changer | panu SUsa | verbe |
| analyse | partie + voir | ŋeti MAka | nom |
| analyser | partie + voir | ŋeti MAka | verbe |
| ancêtre | famille + avant + personne | fame mewu KAtu | nom |
| ange | dieu + envoyer + personne | tewe fonu KAtu | nom |
| angle | courbe + rencontrer + côté | sojo woni SEka | nom |
| animateur | ensemble + jouer + personne | jese wapi KAtu | nom |
| animation | ensemble + jouer + fois | jese wapi LIso | nom |
| animer | ensemble + jouer | jese WApi | verbe |
| anneau | rond + trou + partie | kuse siŋu ŊEti | nom |
| annexe | ajouter + écrire + partie | nuxu suwu ŊEti | nom |
| anniversaire | année + même + jour | wuna nata PIti | nom |
| annuaire | nom + trouver + livre | lanu pawo TEke | nom |
| annuel | année + même | wuna NAta | qualité |
| annulation | décider + enlever + fois | juxu paxu LIso | nom |
| anonyme | nom + sans + propre | lanu loke TIŋi | qualité |
| antenne | recevoir + bruit + outil | pufo fune ŊOni | nom |
| antique | histoire + très + vieux | fife mole TAku | qualité |
| aperçu | court + voir + image | piji maka ŊEmi | nom |
| apparemment | sembler + clair | niwe WOjo | qualité |
| apparence | sembler + image | niwe ŊEmi | nom |
| apparition | commencer + voir + fois | kosa maka LIso | nom |
| appellation | donner + nom | kiku LAnu | nom |
| applique | dessus + mettre | seto NIku | verbe |
| approcher | près + aller | kiwa MUni | verbe |
| approprié | utiliser + bon | mixa PAnu | qualité |
| appui | tenir + main | wipu KIta | nom |
| après-demain | après + demain | jame NOwa | nom |
| arbitre | jouer + loi + personne | wapi taŋe KAtu | nom |
| arc | courbe + bâton | sojo PEni | nom |
| archipel | beaucoup + île | mupu ŊUsa | nom |
| architecte | maison + penser + personne | mami tuni KAtu | nom |
| archive | vieux + garder + papier | taku nono MEŋa | nom |
| armoire | vêtement + garder + boîte | jofe nono JAxa | nom |
| armé | arme + porter + prêt | fafo fika PUŋu | qualité |
| armée | guerre + ensemble + personne | woxu jese KAtu | nom |
| arrondissement | ville + loi + partie | lomu taŋe ŊEti | nom |
| arroser | eau + verser | lapu LUxa | verbe |
| art | beau + faire + manière | muwe papu JEli | nom |
| article | écrire + partie | suwu ŊEti | nom |
| artificiel | personne + faire + propre | katu papu TIŋi | qualité |
| artillerie | loin + tirer + arme | lime jinu FAfo | nom |
| artisan | main + faire + personne | kita papu KAtu | nom |
| artiste | beau + faire + personne | muwe papu KAtu | nom |
| artistique | faire + beau | papu MUwe | qualité |
| ascenseur | monter + personne + boîte | jote katu JAxa | nom |
| ascension | monter + fois | jote LIso | nom |
| asile | garder + endroit | nono JOma | nom |
| assainissement | sale + enlever + manière | note paxu JEli | nom |
| assassinat | vouloir + tuer + fois | wisu napo LIso | nom |
| assaut | combattre + entrer + fois | fepa kofi LIso | nom |
| assemblage | lier + ensemble + fruit | nupe jese TIju | nom |
| assemblée | parler + ensemble + personne | lini jese KAtu | nom |
| asseoir | s'asseoir + ǁa | suti ǁa | verbe |
| assiette | manger + lisse + outil | kaki powi ŊOni | nom |
| assistant | aider + prêt | lale PUŋu | qualité |
| association | choisir + ensemble + personne | seju jese KAtu | nom |
| assoiffé | soif + plein | ŋuno SIpu | qualité |
| assurance | promettre + garder + raison | maxe nono SUlo | nom |
| astrologique | étoile + croire + propre | sita pele TIŋi | qualité |
| astronomie | étoile + savoir | sita KUpa | nom |
| astéroïde | ciel + tourner + pierre | pako tepa PUwu | nom |
| atelier | main + travailler + endroit | kita naki JOma | nom |
| athlète | corps + jouer + personne | pata wapi KAtu | nom |
| atmosphère | terre + dehors + air | nuka fena MEfa | nom |
| atome | petit + partie | pupi ŊEti | nom |
| atout | gagner + aider + côté | jewa lale SEka | nom |
| attaquant | combattre + prêt | fepa PUŋu | qualité |
| atteinte | toucher + mauvais + fois | sawe kuti LIso | nom |
| attentat | combattre + mauvais + fois | fepa kuti LIso | nom |
| attention | voir + esprit | maka WUwo | nom |
| attirer | près + tirer | kiwa JInu | verbe |
| attitude | corps + tenir + manière | pata wipu JEli | nom |
| attraction | près + tirer + raison | kiwa jinu SUlo | nom |
| attribuer | pour + donner | miki KIku | verbe |
| au-delà | bord + loin | wowu LIme | qualité |
| au-dessus | endroit + haut | joma JUjo | qualité |
| aube | commencer + jour | kosa PIti | nom |
| audience | ensemble + entendre + personne | jese tili KAtu | nom |
| audio | entendre + garder + bruit | tili nono FUne | nom |
| auparavant | temps + avant | nipa MEwu | qualité |
| auprès | personne + près | katu KIwa | qualité |
| aurore | commencer + jour | kosa PIti | nom |
| autel | dieu + donner + table | tewe kiku FEwe | nom |
| auteure | femme + écrire + personne | tina suwu KAtu | nom |
| authentique | naître + vrai | wopo MOku | qualité |
| automatique | seul + faire + prêt | tufa papu PUŋu | qualité |
| automatiquement | seul + travailler + prêt | tufa naki PUŋu | qualité |
| automne | vieux + saison | taku NIxi | nom |
| automobile | roue + conduire + voiture | jixo fiwu WExi | nom |
| autonome | seul + décider + libre | tufa juxu SOfu | qualité |
| autonomie | seul + décider + manière | tufa juxu JEli | nom |
| autorité | décider + permettre + raison | juxu jawo SUlo | nom |
| autour | tourner + bord | tepa WOwu | nom |
| autrefois | vieux + temps | taku NIpa | nom |
| avancé | aller + devant + haut | muni fomi JUjo | qualité |
| avancée | aller + devant + partie | muni fomi ŊEti | nom |
| avant-hier | avant + hier | mewu KUfu | nom |
| avantage | gagner + bon + côté | jewa panu SEka | nom |
| avenir | venir + temps | tika NIpa | nom |
| aventure | nouveau + craindre + histoire | muta meli FIfe | nom |
| aveugle | voir + sans + clair | maka loke WOjo | qualité |
| aviation | air + voler + manière | mefa lila JEli | nom |
| avion | voler + bateau | lila NEŋi | nom |
| avis | penser + idée | tuni FIto | nom |
| avocat | loi + aider + personne | taŋe lale KAtu | nom |
| avérer | vrai + ǀa | moku ǀa | verbe |
| axe | tourner + milieu + bâton | tepa jeno PEni | nom |
| azur | bleu + ciel | maŋu PAko | nom |
| aérien | air + voler + propre | mefa lila TIŋi | qualité |
| aéroport | air + bateau + endroit | mefa neŋi JOma | nom |
| bac | eau + garder + boîte | lapu nono JAxa | nom |
| bactérie | petit + vivre | pupi KUmi | nom |
| baie | mer + entrer + bord | tuja kofi WOwu | nom |
| baignoire | laver + eau + boîte | juka lapu JAxa | nom |
| bail | maison + payer + papier | mami puxi MEŋa | nom |
| bain | laver + corps + eau | juka pata LApu | nom |
| baise | aimer + corps + fois | pipa pata LIso | nom |
| baisse | descendre + nombre | welo ŊOta | nom |
| balade | marcher + heureux + chemin | kopu soku NAlo | nom |
| balance | lourd + compter + outil | pujo kuji ŊOni | nom |
| balcon | fenêtre + dehors + partie | fose fena ŊEti | nom |
| balle | petit + rond + partie | pupi kuse ŊEti | nom |
| ballon | air + rond + partie | mefa kuse ŊEti | nom |
| banc | s'asseoir + long + bois | suti jumu ŊUte | nom |
| bancaire | argent + garder + propre | mejo nono TIŋi | qualité |
| bande | mince + long + partie | jeku jumu ŊEti | nom |
| bandoulière | bras + porter + corde | sali fika KApe | nom |
| banque | garder + argent + maison | nono mejo MAmi | nom |
| baptiser | dieu + eau + recevoir | tewe lapu PUfo | verbe |
| baptême | dieu + eau + fête | tewe lapu ŊUme | nom |
| bar | boire + marché + maison | nilu ŋomu MAmi | nom |
| barbe | visage + cheveu | saso JUwi | nom |
| barrage | eau + mur | lapu JEje | nom |
| barre | mince + long + bâton | jeku jumu PEni | nom |
| barrière | passer + fermer + mur | loto kifo JEje | nom |
| base | tenir + dessous | wipu FOpu | nom |
| baser | dessous + mettre | fopu NIku | verbe |
| bassin | eau + garder + trou | lapu nono SIŋu | nom |
| bataille | guerre + combattre + fois | woxu fepa LIso | nom |
| batterie | métal + feu + boîte | miŋe nimi JAxa | nom |
| besoin | manquer + raison | foji SUlo | nom |
| best | premier + personne | wosa KAtu | nom |
| beurre | lait + dur + graisse | keŋi kaxe KUwo | nom |
| biais | côté + courbe + manière | seka sojo JEli | nom |
| bibliothèque | livre + maison | teke MAmi | nom |
| bien-être | être + bon + heureux | niti panu SOku | nom |
| bienfait | bon + aider + fruit | panu lale TIju | nom |
| bientôt | près + temps | kiwa NIpa | nom |
| bijou | métal + beau + vêtement | miŋe muwe JOfe | nom |
| bilan | finir + compter + papier | meto kuji MEŋa | nom |
| billet | payer + entrer + papier | puxi kofi MEŋa | nom |
| bio | terre + planter + propre | nuka ŋapi TIŋi | qualité |
| biodiversité | autre + vivre + famille | puka kumi FAme | nom |
| biologie | vivre + savoir | kumi KUpa | nom |
| biologique | vivre + corps + propre | kumi pata TIŋi | qualité |
| bisou | aimer + embrasser + fois | pipa toxu LIso | nom |
| bite | homme + dessous + partie | luta fopu ŊEti | nom |
| black | noir + personne | liwi KAtu | nom |
| blanchir | blanc + ǀa | lepe ǀa | verbe |
| blesser | souffrir + faire | wafa PApu | verbe |
| blessure | souffrir + faire | wafa PApu | nom |
| blessé | corps + casser + malade | pata fuwi SIfo | qualité |
| bloc | dur + serrer + partie | kaxe sunu ŊEti | nom |
| blog | nouveau + écrire + livre | muta suwu TEke | nom |
| blonde | jaune + cheveu + femme | jisa juwi TIna | nom |
| blé | pain + graine | mese MOpa | nom |
| boisson | boire + eau | nilu LApu | nom |
| bol | rond + manger + boîte | kuse kaki JAxa | nom |
| bombe | casser + arme | fuwi FAfo | nom |
| bonus | ajouter + bon + partie | nuxu panu ŊEti | nom |
| bordure | long + bord | jumu WOwu | nom |
| boucle | tourner + retourner + corde | tepa suje KApe | nom |
| boucle d'oreille | oreille + image | sopi ŊEmi | nom |
| boue | mouillé + terre | jepi NUka | nom |
| boule | rond + plein + partie | kuse sipu ŊEti | nom |
| boulot | travailler + manière | naki JEli | nom |
| bourse | argent + garder + sac | mejo nono SEse | nom |
| bout | dernier + partie | nofi ŊEti | nom |
| boutique | vendre + maison | joju MAmi | nom |
| bouton | pousser + petit + outil | tasa pupi ŊOni | nom |
| bouée | flotter + outil | paja ŊOni | nom |
| box | petit + fermer + endroit | pupi kifo JOma | nom |
| braise | feu + cendre | nimi NIne | nom |
| branche | arbre + bras | sana SAli | nom |
| bref | dire + court | talu PIji | qualité |
| brevet | nouveau + loi + papier | muta taŋe MEŋa | nom |
| brigade | loi + ranger + personne | taŋe jato KAtu | nom |
| briller | clair + donner | wojo KIku | verbe |
| brise | petit + vent | pupi NOli | nom |
| broyeur | petit + casser + outil | pupi fuwi ŊOni | nom |
| brume | petit + brouillard | pupi MUlo | nom |
| brun | bois + sombre | ŋute TEfo | qualité |
| brune | bois + cheveu + femme | ŋute juwi TIna | nom |
| brut | sans + changer + propre | loke susa TIŋi | qualité |
| budget | payer + préparer + argent | puxi ŋanu MEjo | nom |
| buisson | petit + arbre | pupi SAna | nom |
| bulle | rond + air + partie | kuse mefa ŊEti | nom |
| bulletin | dire + court + papier | talu piji MEŋa | nom |
| bureau | travailler + chambre | naki PIso | nom |
| bus | peuple + porter + voiture | toje fika WExi | nom |
| but | vouloir + arriver + endroit | wisu noko JOma | nom |
| bâtiment | grand + maison | tupu MAmi | nom |
| bébé | petit + enfant | pupi LAka | nom |
| bénéfice | gagner + garder + argent | jewa nono MEjo | nom |
| bénévole | libre + aider + personne | sofu lale KAtu | nom |
| béton | pierre + mélanger + partie | puwu felu ŊEti | nom |
| cabine | petit + fermer + chambre | pupi kifo PIso | nom |
| cabinet | travailler + petit + chambre | naki pupi PIso | nom |
| cadeau | aimer + donner + fruit | pipa kiku TIju | nom |
| cadre | tenir + bord | wipu WOwu | nom |
| café | graine + chaud + eau | mopa kawi LApu | nom |
| cage | animal + fermer + boîte | jimi kifo JAxa | nom |
| cahier | écrire + feuille + livre | suwu maji TEke | nom |
| caillou | petit + pierre | pupi PUwu | nom |
| caisse | garder + boîte | nono JAxa | nom |
| calcul | nombre + penser | ŋota TUni | nom |
| calculatrice | compter + outil | kuji ŊOni | nom |
| calculer | nombre + penser | ŋota TUni | verbe |
| calendrier | jour + ranger + papier | piti jato MEŋa | nom |
| camion | porter + grand + voiture | fika tupu WExi | nom |
| camp | rester + dehors + endroit | fuma fena JOma | nom |
| camping | dehors + dormir + endroit | fena mawa JOma | nom |
| campus | école + ensemble + endroit | tifi jese JOma | nom |
| caméra | garder + image + outil | nono ŋemi ŊOni | nom |
| canal | couler + eau + chemin | tawa lapu NAlo | nom |
| canapé | s'asseoir + ensemble + lit | suti jese FEso | nom |
| canard | eau + oiseau | lapu TEti | nom |
| candidat | choisir + vouloir + personne | seju wisu KAtu | nom |
| candidature | choisir + vouloir + mot | seju wisu TUto | nom |
| canon | métal + tirer + arme | miŋe jinu FAfo | nom |
| canton | loi + terre + partie | taŋe nuka ŊEti | nom |
| cap | mer + devant + côté | tuja fomi SEka | nom |
| capable | faire + prêt | papu PUŋu | qualité |
| capacité | faire + fort + côté | papu lije SEka | nom |
| capitaine | bateau + conduire + personne | neŋi fiwu KAtu | nom |
| capital | travailler + garder + argent | naki nono MEjo | nom |
| capitale | chef + ville | wuso LOmu | nom |
| capteur | ressentir + outil | wifi ŊOni | nom |
| capture | prendre + garder + fois | nani nono LIso | nom |
| caractère | personne + être + manière | katu niti JEli | nom |
| carafe | verser + boîte | luxa JAxa | nom |
| cardiaque | cœur + propre | timu TIŋi | qualité |
| carnet | écrire + petit + livre | suwu pupi TEke | nom |
| carrelage | pierre + dessous + partie | puwu fopu ŊEti | nom |
| carrière | travailler + chemin | naki NAlo | nom |
| carte | pays + image | fipi ŊEmi | nom |
| carton | épais + dur + papier | peju kaxe MEŋa | nom |
| cas | arriver + fois | noko LIso | nom |
| case | bord + petit + endroit | wowu pupi JOma | nom |
| casino | jouer + argent + maison | wapi mejo MAmi | nom |
| casque | tête + couvrir + vêtement | luku wewi JOfe | nom |
| catalogue | choisir + ranger + livre | seju jato TEke | nom |
| catastrophe | mauvais + grand + fois | kuti tupu LIso | nom |
| catégorie | même + ressembler + famille | nata mexu FAme | nom |
| cave | maison + dessous + chambre | mami fopu PIso | nom |
| ceinture | ventre + serrer + corde | fuku sunu KApe | nom |
| cellule | petit + boîte | pupi JAxa | nom |
| central | milieu + près | jeno KIwa | qualité |
| cercle | rond + chemin | kuse NAlo | nom |
| certificat | vrai + écrire + papier | moku suwu MEŋa | nom |
| cerveau | penser + tête | tuni LUku | nom |
| chair | corps + mou + partie | pata muxo ŊEti | nom |
| chaise | s'asseoir + outil | suti ŊOni | nom |
| chalet | montagne + bois + maison | kisu ŋute MAmi | nom |
| chaleureux | aimer + chaud | pipa KAwi | qualité |
| challenge | difficile + essayer + fois | sola lafi LIso | nom |
| champion | premier + gagner + personne | wosa jewa KAtu | nom |
| championnat | jouer + gagner + saison | wapi jewa NIxi | nom |
| chance | bon + arriver + fois | panu noko LIso | nom |
| chanteur | chanter + personne | naju KAtu | nom |
| chantier | construire + travailler + endroit | kojo naki JOma | nom |
| chapeau | tête + vêtement | luku JOfe | nom |
| chapitre | livre + partie | teke ŊEti | nom |
| charbon | feu + pierre | nimi PUwu | nom |
| charge | lourd + porter + partie | pujo fika ŊEti | nom |
| chargé | garder + faire + personne | nono papu KAtu | nom |
| charmant | voir + aimer + facile | maka pipa POpe | qualité |
| charme | aimer + tirer + raison | pipa jinu SUlo | nom |
| charte | ensemble + écrire + loi | jese suwu TAŋe | nom |
| chasseur | chasser + personne | koka KAtu | nom |
| chatte | femme + chat | tina TOwu | nom |
| chaudière | eau + chaud + outil | lapu kawi ŊOni | nom |
| chauffer | chaud + ǁa | kawi ǁa | verbe |
| chauffeur | voiture + conduire + personne | wexi fiwu KAtu | nom |
| chaîne | lier + suivre + corde | nupe pase KApe | nom |
| cheminée | fumée + sortir + trou | peki fisa SIŋu | nom |
| chenille | feuille + ver | maji LOna | nom |
| cher | argent + haut | mejo JUjo | qualité |
| chercheur | chercher + personne | jipe KAtu | nom |
| chevalier | cheval + combattre + personne | laxe fepa KAtu | nom |
| chiffre | nombre + signe | ŋota NIŋo | nom |
| chimie | mélanger + savoir | felu KUpa | nom |
| chirurgie | corps + couper + manière | pata tota JEli | nom |
| choc | frapper + fort + fois | nuji lije LIso | nom |
| chocolat | graine + sucre + nourriture | mopa noŋu JUfa | nom |
| chronique | temps + suivre + histoire | nipa pase FIfe | nom |
| chute | tomber + fois | tonu LIso | nom |
| châssis | partie + tenir + bois | ŋeti wipu ŊUte | nom |
| château | roi + maison | wuso MAmi | nom |
| chèque | payer + écrire + papier | puxi suwu MEŋa | nom |
| chômage | sans + travailler + temps | loke naki NIpa | nom |
| chœur | chanter + ensemble + personne | naju jese KAtu | nom |
| ci-dessous | lire + bas | sewi WEne | qualité |
| cible | tirer + signe | jinu NIŋo | nom |
| cimetière | mourir + terre + endroit | mati nuka JOma | nom |
| cinéma | changer + image + endroit | susa ŋemi JOma | nom |
| circonscription | choisir + loi + partie | seju taŋe ŊEti | nom |
| circonstance | arriver + près + temps | noko kiwa NIpa | nom |
| circuit | tourner + retourner + chemin | tepa suje NAlo | nom |
| circulaire | tourner + rond | tepa KUse | qualité |
| cirque | rond + jouer + endroit | kuse wapi JOma | nom |
| citation | même + dire + mot | nata talu TUto | nom |
| citer | mot + même + dire | tuto nata TAlu | verbe |
| citoyen | loi + peuple + personne | taŋe toje KAtu | nom |
| civil | guerre + sans + libre | woxu loke SOfu | qualité |
| clair de lune | lune + clair | tate WOjo | nom |
| clan | famille + ensemble + personne | fame jese KAtu | nom |
| classement | ranger + suivre + nombre | jato pase ŊOta | nom |
| classer | famille + ranger | fame JAto | verbe |
| classique | vieux + sûr | taku FIje | qualité |
| clic | pousser + court + bruit | tasa piji FUne | nom |
| client | acheter + personne | fula KAtu | nom |
| clientèle | acheter + ensemble + personne | fula jese KAtu | nom |
| climat | air + saison | mefa NIxi | nom |
| climatique | air + saison + propre | mefa nixi TIŋi | qualité |
| clinique | malade + guérir + propre | sifo sone TIŋi | qualité |
| clip | court + changer + image | piji susa ŊEmi | nom |
| cliquer | signe + pousser | niŋo TAsa | verbe |
| cloche | métal + chanter | miŋe NAju | nom |
| clocher | dieu + bruit + maison | tewe fune MAmi | nom |
| clore | finir + fermer | meto KIfo | verbe |
| club | aimer + ensemble + personne | pipa jese KAtu | nom |
| clé | porte + outil | luse ŊOni | nom |
| clôture | fermer + bord + mur | kifo wowu JEje | nom |
| coach | apprendre + aider + personne | jaji lale KAtu | nom |
| coalition | lier + combattre + personne | nupe fepa KAtu | nom |
| code | signe + langage | niŋo ŊEpa | nom |
| coffre | dur + fermer + boîte | kaxe kifo JAxa | nom |
| coffret | petit + fermer + boîte | pupi kifo JAxa | nom |
| cohérence | lier + même + manière | nupe nata JEli | nom |
| coiffure | cheveu + ranger + manière | juwi jato JEli | nom |
| coin | bord + rencontrer + endroit | wowu woni JOma | nom |
| col | cou + vêtement + partie | mufi jofe ŊEti | nom |
| colis | envoyer + garder + boîte | fonu nono JAxa | nom |
| collaboration | ensemble + travailler + manière | jese naki JEli | nom |
| collecte | prendre + ensemble + fois | nani jese LIso | nom |
| collection | choisir + ranger + famille | seju jato FAme | nom |
| collier | cou + beau + corde | mufi muwe KApe | nom |
| colline | petit + montagne | pupi KIsu | nom |
| collège | enfant + grand + école | laka tupu TIfi | nom |
| colonie | pays + garder + terre | fipi nono NUka | nom |
| colonne | haut + droit + bâton | jujo kuko PEni | nom |
| coloris | choisir + couleur | seju WAla | nom |
| combat | combattre + fois | fepa LIso | nom |
| combattant | combattre + personne | fepa KAtu | nom |
| combinaison | partie + mélanger + fruit | ŋeti felu TIju | nom |
| commandant | guerre + conduire + personne | woxu fiwu KAtu | nom |
| commande | acheter + demander + mot | fula tafu TUto | nom |
| commandement | conduire + dire + mot | fiwu talu TUto | nom |
| commentaire | penser + dire + mot | tuni talu TUto | nom |
| commerce | vendre + acheter + manière | joju fula JEli | nom |
| commercial | acheter + vendre + prêt | fula joju PUŋu | qualité |
| commission | décider + ensemble + personne | juxu jese KAtu | nom |
| commun | partager + même | toso NAta | qualité |
| communal | village + loi + propre | kowe taŋe TIŋi | qualité |
| communautaire | peuple + ensemble + propre | toje jese TIŋi | qualité |
| communauté | vivre + ensemble + personne | kumi jese KAtu | nom |
| commune | loi + village | taŋe KOwe | nom |
| communiqué | peuple + envoyer + papier | toje fonu MEŋa | nom |
| compagnie | vendre + ensemble + personne | joju jese KAtu | nom |
| compagnon | ensemble + aller + personne | jese muni KAtu | nom |
| compatible | ensemble + utiliser + prêt | jese mixa PUŋu | qualité |
| compilation | ensemble + ranger + livre | jese jato TEke | nom |
| complet | partie + plein | ŋeti SIpu | qualité |
| complexe | partie + lier + difficile | ŋeti nupe SOla | qualité |
| complicité | cacher + ensemble + manière | fupo jese JEli | nom |
| complémentaire | ajouter + partie + plein | nuxu ŋeti SIpu | qualité |
| comporte | partie + tenir | ŋeti WIpu | verbe |
| comportement | personne + faire + manière | katu papu JEli | nom |
| compromis | partager + accepter + idée | toso taxo FIto | nom |
| comptable | argent + compter + propre | mejo kuji TIŋi | qualité |
| compteur | suivre + compter + outil | pase kuji ŊOni | nom |
| compétition | gagner + combattre + fois | jewa fepa LIso | nom |
| comté | loi + pays + partie | taŋe fipi ŊEti | nom |
| comète | queue + étoile | nasu SIta | nom |
| comédie | rire + jouer + histoire | pume wapi FIfe | nom |
| concasseur | pierre + casser + outil | puwu fuwi ŊOni | nom |
| conception | penser + construire | tuni KOjo | nom |
| concert | chanter + entendre + fois | naju tili LIso | nom |
| concession | accepter + donner + partie | taxo kiku ŊEti | nom |
| concevoir | penser + construire | tuni KOjo | verbe |
| conclusion | finir + dire + partie | meto talu ŊEti | nom |
| concours | choisir + gagner + fois | seju jewa LIso | nom |
| concret | toucher + partie | sawe ŊEti | nom |
| concurrence | vendre + gagner + manière | joju jewa JEli | nom |
| concurrent | gagner + combattre + personne | jewa fepa KAtu | nom |
| condamner | loi + décider | taŋe JUxu | verbe |
| condition | dépendre + chose | sile PAli | nom |
| conduite | conduire + manière | fiwu JEli | nom |
| confiance | croire + sûr + idée | pele fije FIto | nom |
| confier | garder + donner | nono KIku | verbe |
| conflit | contre + vouloir + guerre | nefe wisu WOxu | nom |
| conformité | suivre + même + manière | pase nata JEli | nom |
| conformément | loi + suivre + même | taŋe pase NAta | qualité |
| confort | corps + doux + manière | pata fete JEli | nom |
| confortable | corps + doux | pata FEte | qualité |
| conférence | savoir + parler + fois | kupa lini LIso | nom |
| congrès | grand + parler + fois | tupu lini LIso | nom |
| congé | travailler + sans + temps | naki loke NIpa | nom |
| congélateur | geler + boîte | jani JAxa | nom |
| connexion | lier + chemin | nupe NAlo | nom |
| conquête | combattre + prendre + fois | fepa nani LIso | nom |
| consacrer | seulement + donner | mafu KIku | verbe |
| conseil | aider + dire + idée | lale talu FIto | nom |
| conseiller | aider + dire + personne | lale talu KAtu | nom |
| consentement | vouloir + accepter + mot | wisu taxo TUto | nom |
| conservateur | garder + vieux + personne | nono taku KAtu | nom |
| considérablement | très + grand | mole TUpu | qualité |
| console | jouer + outil | wapi ŊOni | nom |
| consommateur | acheter + utiliser + personne | fula mixa KAtu | nom |
| constamment | rester + temps + même | fuma nipa NAta | qualité |
| constant | temps + rester + même | nipa fuma NAta | qualité |
| constitutionnel | pays + loi + propre | fipi taŋe TIŋi | qualité |
| constructeur | main + construire + personne | kita kojo KAtu | nom |
| construction | construire + faire | kojo PApu | nom |
| consulter | savoir + demander | kupa TAfu | verbe |
| conséquence | après + causer + finir + chose | jame wema meto PAli | nom |
| contact | toucher + fois | sawe LIso | nom |
| contacter | chercher + parler | jipe LIni | verbe |
| contemporain | temps + vivre + même | nipa kumi NAta | qualité |
| contemporaine | temps + même + personne | nipa nata KAtu | nom |
| contenu | plein + partie | sipu ŊEti | nom |
| contexte | près + temps + endroit | kiwa nipa JOma | nom |
| continuer | faire + ǀe | papu ǀe | verbe |
| continuité | temps + rester + manière | nipa fuma JEli | nom |
| contraire | contre + autre | nefe PUka | qualité |
| contraste | autre + fort + côté | puka lije SEka | nom |
| contrat | promettre + écrire + papier | maxe suwu MEŋa | nom |
| contrôle | voir + vrai + manière | maka moku JEli | nom |
| convention | accepter + ensemble + loi | taxo jese TAŋe | nom |
| convier | venir + demander | tika TAfu | verbe |
| cookie | sucre + cuire + pain | noŋu lufu MEse | nom |
| cool | calme + bon | ŋika PAnu | qualité |
| coopération | ensemble + aider + manière | jese lale JEli | nom |
| coordonnée | endroit + voir + nombre | joma maka ŊOta | nom |
| copie | même + faire + image | nata papu ŊEmi | nom |
| coque | couvrir + dur + peau | wewi kaxe PUte | nom |
| coquille | œuf + peau | nija PUte | nom |
| cordonnier | chaussure + réparer + personne | nexo lowe KAtu | nom |
| correct | bon + droit | panu KUko | qualité |
| correctement | faire + bon + droit | papu panu KUko | qualité |
| corriger | bon + réparer | panu LOwe | verbe |
| corruption | argent + loi + fruit | mejo taŋe TIju | nom |
| costume | ensemble + porter + vêtement | jese fika JOfe | nom |
| couche | couvrir + dessus + partie | wewi seto ŊEti | nom |
| coucher | lit + mettre | feso NIku | verbe |
| coupable | faire + mauvais + vrai | papu kuti MOku | qualité |
| couple | aimer + lier + personne | pipa nupe KAtu | nom |
| courage | craindre + combattre + cœur | meli fepa TImu | nom |
| coureur | courir + personne | wupa KAtu | nom |
| couronne | roi + tête + vêtement | wuso luku JOfe | nom |
| courrier | envoyer + écrire + papier | fonu suwu MEŋa | nom |
| course | courir + fois | wupa LIso | nom |
| couture | coudre + manière | temi JEli | nom |
| couvert | table + manger + outil | fewe kaki ŊOni | nom |
| couverture | couvrir + lit + vêtement | wewi feso JOfe | nom |
| coût | utiliser + argent | mixa MEjo | nom |
| coûter | argent + demander | mejo TAfu | verbe |
| crachat | cracher + eau | nawi LApu | nom |
| creux | trou + vide | siŋu LOfo | qualité |
| crime | loi + casser + fois | taŋe fuwi LIso | nom |
| crise | mauvais + changer + temps | kuti susa NIpa | nom |
| critique | penser + vrai | tuni MOku | qualité |
| critère | choisir + raison | seju SUlo | nom |
| croisière | voyager + heureux + bateau | lifa soku NEŋi | nom |
| croix | entre + bâton + signe | sixa peni NIŋo | nom |
| crème | lait + graisse | keŋi KUwo | nom |
| créateur | nouveau + faire + personne | muta papu KAtu | nom |
| créativité | nouveau + penser + manière | muta tuni JEli | nom |
| créature | naître + vivre + animal | wopo kumi JImi | nom |
| crédit | donner + retourner + argent | kiku suje MEjo | nom |
| crépuscule | finir + jour | meto PIti | nom |
| cuillère | manger + outil | kaki ŊOni | nom |
| cuir | animal + préparer + peau | jimi ŋanu PUte | nom |
| cuisine | cuire + chambre | lufu PIso | nom |
| cuisson | chaud + cuire + temps | kawi lufu NIpa | nom |
| cul | corps + derrière | pata JOlo | nom |
| culte | dieu + saluer + manière | tewe pefe JEli | nom |
| culture | peuple + vivre + manière | toje kumi JEli | nom |
| culturel | peuple + vivre + propre | toje kumi TIŋi | qualité |
| curieux | savoir + vouloir + prêt | kupa wisu PUŋu | qualité |
| curiosité | savoir + vouloir + esprit | kupa wisu WUwo | nom |
| cycle | retourner + tourner + fois | suje tepa LIso | nom |
| cycliste | pied + roue + personne | leko jixo KAtu | nom |
| câble | métal + long + corde | miŋe jumu KApe | nom |
| céder | autre + laisser | puka WAte | verbe |
| célibataire | mari + sans + seul | pafi loke TUfa | qualité |
| célèbre | beaucoup + connaître + important | mupu tusu ŊIpu | qualité |
| célébrer | fête + voir + ǁa | ŋume MAka ǁa | verbe |
| céramique | terre + cuire + dur | nuka lufu KAxe | qualité |
| céréale | champ + manger + graine | fusi kaki MOpa | nom |
| cérémonie | important + ensemble + fête | ŋipu jese ŊUme | nom |
| côte | mer + bord | tuja WOwu | nom |
| danger | craindre + mauvais + raison | meli kuti SUlo | nom |
| dangereux | craindre + arriver + mauvais | meli noko KUti | qualité |
| data | compter + écrire + nombre | kuji suwu ŊOta | nom |
| date | jour + nombre | piti ŊOta | nom |
| dater | jour + écrire | piti SUwu | verbe |
| davantage | ajouter + beaucoup | nuxu MUpu | qualité |
| degré | haut + partie + nombre | jujo ŋeti ŊOta | nom |
| demi | même + milieu + partie | nata jeno ŊEti | nom |
| dense | partie + serrer + plein | ŋeti sunu SIpu | qualité |
| densité | plein + endroit + nombre | sipu joma ŊOta | nom |
| dentelle | corde + trou + vêtement | kape siŋu JOfe | nom |
| dentiste | dent + guérir + personne | jiwu sone KAtu | nom |
| descendant | famille + après + personne | fame jame KAtu | nom |
| descente | descendre + chemin | welo NAlo | nom |
| description | voir + dire + mot | maka talu TUto | nom |
| design | beau + utiliser + manière | muwe mixa JEli | nom |
| desservir | endroit + aller | joma MUni | verbe |
| dessin | image + faire | ŋemi PApu | nom |
| dessiner | image + faire | ŋemi PApu | verbe |
| destin | venir + vivre + histoire | tika kumi FIfe | nom |
| destiner | pour + choisir | miki SEju | verbe |
| dette | recevoir + retourner + argent | pufo suje MEjo | nom |
| devenir | être + ǀa | niti ǀa | verbe |
| devis | préparer + payer + papier | ŋanu puxi MEŋa | nom |
| diable | dieu + mauvais + personne | tewe kuti KAtu | nom |
| diagnostic | malade + chercher + nom | sifo jipe LAnu | nom |
| dialogue | parler + répondre + fois | lini jeta LIso | nom |
| diamètre | rond + milieu + nombre | kuse jeno ŊOta | nom |
| diarrhée | intestins + eau | piwe LApu | nom |
| difficulté | réussir + dur + côté | falo kaxe SEka | nom |
| différence | ressembler + non + côté | mexu kije SEka | nom |
| digne | bon + recevoir + sûr | panu pufo FIje | qualité |
| dimanche | calme + jour | ŋika PIti | nom |
| diminuer | bas + descendre | wene WElo | verbe |
| diplôme | apprendre + réussir + papier | jaji falo MEŋa | nom |
| diplômer | réussir + papier + donner | falo meŋa KIku | verbe |
| direct | passer + droit | loto KUko | qualité |
| directeur | conduire + personne | fiwu KAtu | nom |
| direction | aller + côté | muni SEka | nom |
| directive | faire + dire + loi | papu talu TAŋe | nom |
| directrice | femme + conduire + personne | tina fiwu KAtu | nom |
| dirigeant | choisir + conduire + personne | seju fiwu KAtu | nom |
| discipline | apprendre + suivre + loi | jaji pase TAŋe | nom |
| discours | peuple + parler + mot | toje lini TUto | nom |
| discret | voir + difficile | maka SOla | qualité |
| discussion | penser + parler + fois | tuni lini LIso | nom |
| disparition | voir + perdre + fois | maka siji LIso | nom |
| disponibilité | utiliser + prêt + temps | mixa puŋu NIpa | nom |
| disponible | utiliser + prêt | mixa PUŋu | qualité |
| dispositif | lier + partie + outil | nupe ŋeti ŊOni | nom |
| disposition | mettre + partie + manière | niku ŋeti JEli | nom |
| dispute | contre + parler | nefe LIni | verbe |
| disque | rond + mince + partie | kuse jeku ŊEti | nom |
| distance | entre + endroit + nombre | sixa joma ŊOta | nom |
| district | loi + endroit + partie | taŋe joma ŊEti | nom |
| diversité | autre + beaucoup + famille | puka mupu FAme | nom |
| divin | dieu + propre | tewe TIŋi | qualité |
| divorce | mari + enlever + fois | pafi paxu LIso | nom |
| document | savoir + écrire + papier | kupa suwu MEŋa | nom |
| documentaire | vrai + image + propre | moku ŋemi TIŋi | qualité |
| domaine | travailler + côté | naki SEka | nom |
| domestique | maison + propre | mami TIŋi | qualité |
| domicile | vivre + maison | kumi MAmi | nom |
| dominant | haut + conduire + fort | jujo fiwu LIje | qualité |
| dominer | haut + conduire | jujo FIwu | verbe |
| dommage | casser + mauvais + fruit | fuwi kuti TIju | nom |
| don | donner + partie | kiku ŊEti | nom |
| donnée | nombre + chose | ŋota PAli | nom |
| doré | jaune + clair + beau | jisa wojo MUwe | qualité |
| dose | nombre + prendre + partie | ŋota nani ŊEti | nom |
| dossier | lier + papier | nupe MEŋa | nom |
| doucement | doux + lent | fete LOja | qualité |
| douceur | doux + ressentir + côté | fete wifi SEka | nom |
| douche | eau + laver + fois | lapu juka LIso | nom |
| doute | croire + faible + idée | pele wetu FIto | nom |
| dragon | feu + serpent | nimi MUsu | nom |
| dramatique | souffrir + important | wafa ŊIpu | qualité |
| drame | souffrir + grand + histoire | wafa tupu FIfe | nom |
| drapeau | pays + vêtement + signe | fipi jofe NIŋo | nom |
| drogue | corps + changer + nourriture | pata susa JUfa | nom |
| droite | droit + côté | kuko SEka | nom |
| drôle | rire + personne | pume KAtu | nom |
| dune | sable + montagne | masa KIsu | nom |
| durable | temps + rester + fort | nipa fuma LIje | qualité |
| durer | temps + rester | nipa FUma | verbe |
| durée | passer + temps | loto NIpa | nom |
| dynastie | roi + suivre + famille | wuso pase FAme | nom |
| débat | contre + parler + fois | nefe lini LIso | nom |
| débit | couler + temps + nombre | tawa nipa ŊOta | nom |
| déchet | jeter + partie | taji ŊEti | nom |
| déco | beau + maison + manière | muwe mami JEli | nom |
| décor | jouer + endroit + image | wapi joma ŊEmi | nom |
| découverte | trouver + nouveau + idée | pawo muta FIto | nom |
| décret | décider + écrire + loi | juxu suwu TAŋe | nom |
| décès | mourir + fois | mati LIso | nom |
| défaite | combattre + perdre + fois | fepa siji LIso | nom |
| défaut | mauvais + côté | kuti SEka | nom |
| défense | combattre + garder + manière | fepa nono JEli | nom |
| défenseur | garder + combattre + personne | nono fepa KAtu | nom |
| défi | essayer + difficile + raison | lafi sola SUlo | nom |
| déficit | manquer + compter + nombre | foji kuji ŊOta | nom |
| définitivement | retourner + sans + dernier | suje loke NOfi | qualité |
| dégustation | goûter + fois | fowa LIso | nom |
| dégât | casser + perdre + fruit | fuwi siji TIju | nom |
| déjeuner | milieu + manger + fois | jeno kaki LIso | nom |
| délai | attendre + temps | sisu NIpa | nom |
| délicieux | goûter + très + bon | fowa mole PAnu | qualité |
| délégation | envoyer + parler + personne | fonu lini KAtu | nom |
| délégué | ensemble + envoyer + personne | jese fonu KAtu | nom |
| démarche | commencer + faire + chemin | kosa papu NAlo | nom |
| démission | partir + travailler + fois | tiwo naki LIso | nom |
| démocratie | peuple + choisir + loi | toje seju TAŋe | nom |
| démocratique | peuple + choisir + libre | toje seju SOfu | qualité |
| déménagement | maison + changer + fois | mami susa LIso | nom |
| dépannage | réparer + aider + fois | lowe lale LIso | nom |
| départ | partir + fois | tiwo LIso | nom |
| dépendance | sans + libre + manière | loke sofu JEli | nom |
| dépit | vouloir + perdre + esprit | wisu siji WUwo | nom |
| déplacement | aller + changer + endroit | muni susa JOma | nom |
| dépression | triste + long + esprit | faki jumu WUwo | nom |
| député | peuple + loi + personne | toje taŋe KAtu | nom |
| dépôt | garder + mettre + endroit | nono niku JOma | nom |
| déroulement | commencer + suivre + manière | kosa pase JEli | nom |
| désert | sec + terre | saja NUka | nom |
| détail | voir + petit + partie | maka pupi ŊEti | nom |
| détention | personne + fermer + temps | katu kifo NIpa | nom |
| détour | côté + tourner + chemin | seka tepa NAlo | nom |
| détroit | étroit + mer | pewa TUja | nom |
| développeur | outil + écrire + personne | ŋoni suwu KAtu | nom |
| dévoiler | cacher + enlever + voir + ǁa | fupo paxu MAka ǁa | verbe |
| dîner | soir + manger + fois | luwa kaki LIso | nom |
| effectivement | arriver + vrai | noko MOku | qualité |
| effet | causer + finir + chose | wema meto PAli | nom |
| efficacement | faire + réussir + bon | papu falo PAnu | qualité |
| efficacité | réussir + bon + manière | falo panu JEli | nom |
| effort | dur + essayer + fois | kaxe lafi LIso | nom |
| emballage | couvrir + garder + sac | wewi nono SEse | nom |
| empire | roi + grand + pays | wuso tupu FIpi | nom |
| emploi | payer + travailler + manière | puxi naki JEli | nom |
| employé | travailler + payer + personne | naki puxi KAtu | nom |
| empreinte | toucher + laisser + signe | sawe wate NIŋo | nom |
| encadrement | garder + conduire + manière | nono fiwu JEli | nom |
| enceint | petit + enfant + ventre + plein | pupi laka fuku SIpu | qualité |
| encontre | contre + côté | nefe SEka | nom |
| encre | écrire + noir + eau | suwu liwi LApu | nom |
| endémique | endroit + vivre + propre | joma kumi TIŋi | qualité |
| enfance | enfant + temps | laka NIpa | nom |
| enfer | dieu + souffrir + endroit | tewe wafa JOma | nom |
| engagement | promettre + mot | maxe TUto | nom |
| enjeu | gagner + perdre + partie | jewa siji ŊEti | nom |
| enquête | demander + chercher + manière | tafu jipe JEli | nom |
| enraciner | racine + mettre | satu NIku | verbe |
| enregistrement | entendre + garder + voix | tili nono KIxi | nom |
| enregistrer | écrire + garder | suwu NOno | verbe |
| enrichir | riche + ǀa + ǁa | paŋi ǀa ǁa | verbe |
| enseigne | école + apprendre + ǁa | tifi JAji ǁa | verbe |
| enseigner | apprendre + ǁa | jaji ǁa | verbe |
| entame | premier + commencer | wosa KOsa | verbe |
| entente | ensemble + accepter + idée | jese taxo FIto | nom |
| enthousiasme | fort + ressentir + heureux | lije wifi SOku | nom |
| entier | sans + couper + plein | loke tota SIpu | qualité |
| entité | exister + seul + partie | tuki tufa ŊEti | nom |
| entièrement | sans + manquer + plein | loke foji SIpu | qualité |
| entourage | près + vivre + personne | kiwa kumi KAtu | nom |
| entraînement | même + essayer + manière | nata lafi JEli | nom |
| entraîneur | jouer + apprendre + personne | wapi jaji KAtu | nom |
| entrepreneur | travailler + commencer + personne | naki kosa KAtu | nom |
| entreprise | vendre + travailler + endroit | joju naki JOma | nom |
| entretien | rencontrer + parler + fois | woni lini LIso | nom |
| enveloppe | papier + couvrir + sac | meŋa wewi SEse | nom |
| envergure | bras + large + nombre | sali suko ŊOta | nom |
| envie | vouloir + faim | wisu WAxo | nom |
| envoi | envoyer + fois | fonu LIso | nom |
| ermite | seul + personne | tufa KAtu | nom |
| erreur | penser + mauvais + fruit | tuni kuti TIju | nom |
| escalier | monter + chemin | jote NAlo | nom |
| esclave | travailler + contre + personne | naki nefe KAtu | nom |
| escorte | garder + suivre + personne | nono pase KAtu | nom |
| espace | vide + endroit | lofo JOma | nom |
| espèce | vivre + famille | kumi FAme | nom |
| espérance | espérer + esprit | moso WUwo | nom |
| essai | essayer + fois | lafi LIso | nom |
| essence | brûler + voiture + huile | muke wexi ŊAko | nom |
| essentiellement | important + premier | ŋipu WOsa | qualité |
| essor | haut + changer + fois | jujo susa LIso | nom |
| esthétique | image + beau | ŋemi MUwe | qualité |
| estime | penser + croire | tuni PEle | verbe |
| estival | été + même | wiŋi NAta | qualité |
| examen | savoir + essayer + fois | kupa lafi LIso | nom |
| excellence | premier + bon + côté | wosa panu SEka | nom |
| exceptionnel | trouver + difficile + bon | pawo sola PAnu | qualité |
| exclusif | seulement + seul | mafu TUfa | qualité |
| excès | trop + grand + nombre | saxu tupu ŊOta | nom |
| exemplaire | suivre + beau | pase MUwe | qualité |
| exemple | comprendre + idée | weka FIto | nom |
| exercer | travailler + utiliser | naki MIxa | verbe |
| exercice | apprendre + essayer + fois | jaji lafi LIso | nom |
| exigence | demander + fort + raison | tafu lije SUlo | nom |
| exil | pays + partir + temps | fipi tiwo NIpa | nom |
| expert | savoir + fort + personne | kupa lije KAtu | nom |
| expliquer | comprendre + ǁa | weka ǁa | verbe |
| explosion | casser + fort + fois | fuwi lije LIso | nom |
| exposition | voir + image + endroit | maka ŋemi JOma | nom |
| exposé | savoir + dire + mot | kupa talu TUto | nom |
| expédition | loin + voyager + fois | lime lifa LIso | nom |
| expérience | essayer + chose | lafi PAli | nom |
| expérimenter | essayer + chose | lafi PAli | verbe |
| extension | ajouter + large + partie | nuxu suko ŊEti | nom |
| externe | dehors + propre | fena TIŋi | qualité |
| extraire | dehors + tirer | fena JInu | verbe |
| extrait | enlever + choisir + partie | paxu seju ŊEti | nom |
| extraordinaire | autre + très + important | puka mole ŊIpu | qualité |
| extrémité | dernier + bord | nofi WOwu | nom |
| extrême | bord + dernier | wowu NOfi | qualité |
| extrêmement | très + fort | mole LIje | qualité |
| extérieur | dehors + libre | fena SOfu | qualité |
| exécuter | loi + suivre | taŋe PAse | verbe |
| exécutif | loi + faire + prêt | taŋe papu PUŋu | qualité |
| fabricant | faire + outil + personne | papu ŋoni KAtu | nom |
| face | devant + côté | fomi SEka | nom |
| facture | payer + nombre + papier | puxi ŋota MEŋa | nom |
| faiblesse | faible + côté | wetu SEka | nom |
| faille | casser + mince + trou | fuwi jeku SIŋu | nom |
| familial | famille + propre | fame TIŋi | qualité |
| fan | aimer + fort + personne | pipa lije KAtu | nom |
| fantastique | rêver + sembler + vrai | somo niwe MOku | qualité |
| farine | graine + casser + poussière | mopa fuwi WUmi | nom |
| faune | endroit + vivre + animal | joma kumi JImi | nom |
| faute | faire + mauvais + fois | papu kuti LIso | nom |
| faux | sans + vrai | loke MOku | qualité |
| faveur | aider + donner + fois | lale kiku LIso | nom |
| favori | aimer + premier + personne | pipa wosa KAtu | nom |
| façade | maison + devant + mur | mami fomi JEje | nom |
| femelle | femme + animal | tina JImi | nom |
| ferme | sans + plier + dur | loke wufe KAxe | qualité |
| fermeture | fermer + fois | kifo LIso | nom |
| fermier | champ + travailler + personne | fusi naki KAtu | nom |
| fermé | fermer + dur | kifo KAxe | qualité |
| ferroviaire | métal + chemin + propre | miŋe nalo TIŋi | qualité |
| fesse | corps + derrière + partie | pata jolo ŊEti | nom |
| festival | jouer + suivre + fête | wapi pase ŊUme | nom |
| fiabilité | croire + sûr + raison | pele fije SUlo | nom |
| fiable | croire + sûr | pele FIje | qualité |
| fibre | mince + long + corde | jeku jumu KApe | nom |
| fiche | court + écrire + papier | piji suwu MEŋa | nom |
| fichier | garder + écrire + partie | nono suwu ŊEti | nom |
| fidèle | suivre + même | pase NAta | qualité |
| fidélité | promettre + garder + manière | maxe nono JEli | nom |
| fier | réussir + heureux | falo SOku | qualité |
| figurer | image + voir + ǁa | ŋemi MAka ǁa | verbe |
| fil | métal + corde | miŋe KApe | nom |
| file | suivre + droit + personne | pase kuko KAtu | nom |
| filet | lier + trou + corde | nupe siŋu KApe | nom |
| filiale | marché + enfant + maison | ŋomu laka MAmi | nom |
| filière | suivre + travailler + chemin | pase naki NAlo | nom |
| fille | femme + enfant | tina LAka | nom |
| film | changer + image | susa ŊEmi | nom |
| fils | homme + enfant | luta LAka | nom |
| filtre | passer + choisir + outil | loto seju ŊOni | nom |
| finalement | temps + dernier | nipa NOfi | qualité |
| finance | argent + garder + manière | mejo nono JEli | nom |
| financer | argent + donner | mejo KIku | verbe |
| financier | argent + garder + sûr | mejo nono FIje | qualité |
| fiscal | loi + payer + propre | taŋe puxi TIŋi | qualité |
| fixe | lier + tenir | nupe WIpu | verbe |
| fièvre | chaud + malade | kawi SIfo | nom |
| flash | clair + court | wojo PIji | qualité |
| fleurir | fleur + ǀa | miju ǀa | verbe |
| fleuriste | fleur + vendre + personne | miju joju KAtu | nom |
| fleuve | grand + rivière | tupu KIme | nom |
| flore | endroit + vivre + herbe | joma kumi TUwi | nom |
| fluide | couler + facile | tawa POpe | qualité |
| flux | couler + fois | tawa LIso | nom |
| foi | croire + fort + esprit | pele lije WUwo | nom |
| folie | esprit + malade + manière | wuwo sifo JEli | nom |
| fonctionnaire | loi + travailler + personne | taŋe naki KAtu | nom |
| fond | profond + dessous | moxi FOpu | nom |
| fondamental | commencer + dessous + important | kosa fopu ŊIpu | qualité |
| fondateur | premier + construire + personne | wosa kojo KAtu | nom |
| fondation | construire + dessous + partie | kojo fopu ŊEti | nom |
| fonder | premier + construire | wosa KOjo | verbe |
| fonds | garder + argent | nono MEjo | nom |
| fontaine | sortir + eau + endroit | fisa lapu JOma | nom |
| football | pied + jouer + fois | leko wapi LIso | nom |
| footballeur | pied + jouer + personne | leko wapi KAtu | nom |
| forfait | ensemble + payer + argent | jese puxi MEjo | nom |
| format | haut + large + nombre | jujo suko ŊOta | nom |
| forme | bord + image | wowu ŊEmi | nom |
| formulaire | plein + écrire + papier | sipu suwu MEŋa | nom |
| forteresse | garder + fort + maison | nono lije MAmi | nom |
| forum | parler + ensemble + endroit | lini jese JOma | nom |
| fou | esprit + malade | wuwo SIfo | qualité |
| fouille | chercher + creuser + fois | jipe wamu LIso | nom |
| foule | beaucoup + personne | mupu KAtu | nom |
| four | cuire + boîte | lufu JAxa | nom |
| fournisseur | vendre + donner + personne | joju kiku KAtu | nom |
| foyer | famille + vivre + maison | fame kumi MAmi | nom |
| fraction | partie + nombre | ŋeti ŊOta | nom |
| fragile | casser + facile | fuwi POpe | qualité |
| franchise | vrai + dire + manière | moku talu JEli | nom |
| fraternité | frère + aimer | wili PIpa | nom |
| fraîcheur | froid + doux + côté | pike fete SEka | nom |
| frein | roue + lent + outil | jixo loja ŊOni | nom |
| fromage | lait + dur + nourriture | keŋi kaxe JUfa | nom |
| front | visage + haut + partie | saso jujo ŊEti | nom |
| frontière | pays + bord | fipi WOwu | nom |
| fréquence | fois + compter + nombre | liso kuji ŊOta | nom |
| fuite | partir + rapide + fois | tiwo losi LIso | nom |
| fusion | mélanger + ensemble + fruit | felu jese TIju | nom |
| futur | temps + venir + nouveau | nipa tika MUta | qualité |
| fédéral | pays + lier + ensemble | fipi nupe JEse | qualité |
| fédération | pays + lier + peuple | fipi nupe TOje | nom |
| féminin | femme + propre | tina TIŋi | qualité |
| fêter | ensemble + chanter | jese NAju | verbe |
| gain | gagner + prendre + fruit | jewa nani TIju | nom |
| galaxie | étoile + famille | sita FAme | nom |
| galerie | marcher + long + chambre | kopu jumu PIso | nom |
| gamme | ressembler + suivre + famille | mexu pase FAme | nom |
| gant | main + vêtement | kita JOfe | nom |
| garage | voiture + garder + maison | wexi nono MAmi | nom |
| garantie | réparer + promettre + mot | lowe maxe TUto | nom |
| gare | arriver + voiture + endroit | noko wexi JOma | nom |
| garçon | homme + enfant | luta LAka | nom |
| gaucher | gauche + main | puno KIta | qualité |
| gaz | air + chose | mefa PAli | nom |
| genre | même + famille | nata FAme | nom |
| geste | main + voir + fois | kita maka LIso | nom |
| gestionnaire | ranger + travailler + prêt | jato naki PUŋu | qualité |
| glacier | glace + montagne | name KIsu | nom |
| global | partie + ensemble | ŋeti JEse | qualité |
| gloire | peuple + bon + nom | toje panu LAnu | nom |
| gouvernance | loi + conduire + manière | taŋe fiwu JEli | nom |
| gouvernement | pays + loi + personne | fipi taŋe KAtu | nom |
| gouverneur | loi + conduire + personne | taŋe fiwu KAtu | nom |
| grade | haut + ranger + nom | jujo jato LAnu | nom |
| grain | petit + graine | pupi MOpa | nom |
| grand-mère | vieux + mère | taku KIpi | nom |
| grand-père | vieux + père | taku LIki | nom |
| grandeur | grand + nombre | tupu ŊOta | nom |
| grandir | grand + ǀa | tupu ǀa | verbe |
| grands-parents | vieux + père + mère | taku liki KIpi | nom |
| graphique | image + voir + clair | ŋemi maka WOjo | qualité |
| gras | graisse + plein | kuwo SIpu | qualité |
| gratuit | sans + payer + fruit | loke puxi TIju | nom |
| grave | mauvais + important | kuti ŊIpu | qualité |
| gravité | terre + tirer | nuka JInu | nom |
| griffer | ongle + gratter | wasi MIwi | verbe |
| grille | métal + trou + mur | miŋe siŋu JEje | nom |
| gris | blanc + noir | lepe LIwi | qualité |
| grossesse | petit + enfant + ventre + temps | pupi laka fuku NIpa | nom |
| grotte | montagne + grand + trou | kisu tupu SIŋu | nom |
| groupe | ensemble + personne | jese KAtu | nom |
| grâce | donner + bon + côté | kiku panu SEka | nom |
| grève | ensemble + refuser + fois | jese ŋuku LIso | nom |
| gré | vouloir + accepter + raison | wisu taxo SUlo | nom |
| gueule | animal + bouche | jimi JOki | nom |
| guilde | travailler + lier + personne | naki nupe KAtu | nom |
| guitare | corde + chanter + outil | kape naju ŊOni | nom |
| gène | graine + signe | mopa NIŋo | nom |
| géant | grand + haut + personne | tupu jujo KAtu | nom |
| génial | penser + très + bon | tuni mole PAnu | qualité |
| génie | penser + fort + personne | tuni lije KAtu | nom |
| général | beaucoup + même | mupu NAta | qualité |
| généralement | fois + beaucoup | liso MUpu | qualité |
| généreux | donner + beaucoup | kiku MUpu | qualité |
| générique | famille + ensemble | fame JEse | qualité |
| géographie | terre + endroit + idée | nuka joma FIto | nom |
| géographique | terre + endroit + propre | nuka joma TIŋi | qualité |
| gérer | ranger + conduire | jato FIwu | verbe |
| gîte | voyager + dormir + maison | lifa mawa MAmi | nom |
| habitant | vivre + endroit + personne | kumi joma KAtu | nom |
| habitat | vivre + endroit | kumi JOma | nom |
| habitude | même + faire + manière | nata papu JEli | nom |
| hache | fendre + outil | pusa ŊOni | nom |
| hall | entrer + grand + chambre | kofi tupu PIso | nom |
| handicap | corps + difficile + côté | pata sola SEka | nom |
| harmonie | lier + bon + manière | nupe panu JEli | nom |
| hasard | sans + choisir + fois | loke seju LIso | nom |
| hausse | monter + nombre | jote ŊOta | nom |
| hauteur | bas + haut + nombre | wene jujo ŊOta | nom |
| hebdomadaire | semaine + nouveau + papier | femu muta MEŋa | nom |
| historique | histoire + important | fife ŊIpu | qualité |
| hivernal | hiver + même | fuxa NAta | qualité |
| hiérarchie | haut + ranger + manière | jujo jato JEli | nom |
| hommage | bon + nom + mot | panu lanu TUto | nom |
| honneur | bon + nom | panu LAnu | nom |
| honnête | dire + vrai | talu MOku | qualité |
| horaire | heure + ranger + papier | tome jato MEŋa | nom |
| horizon | ciel + terre + bord | pako nuka WOwu | nom |
| horreur | craindre + mauvais + esprit | meli kuti WUwo | nom |
| hostile | ennemi + même | koŋu NAta | qualité |
| humain | personne + propre | katu TIŋi | qualité |
| humanitaire | aider + personne + propre | lale katu TIŋi | qualité |
| humeur | temps + ressentir + esprit | nipa wifi WUwo | nom |
| humour | rire + dire + manière | pume talu JEli | nom |
| hygiène | corps + laver + manière | pata juka JEli | nom |
| hypothèse | essayer + idée | lafi FIto | nom |
| hâte | vouloir + tôt + esprit | wisu faju WUwo | nom |
| hébergement | dormir + recevoir + maison | mawa pufo MAmi | nom |
| hépatite | foie + souffrir | sike WAfa | nom |
| héritage | mourir + recevoir + partie | mati pufo ŊEti | nom |
| héritier | mourir + recevoir + personne | mati pufo KAtu | nom |
| héros | aider + fort + personne | lale lije KAtu | nom |
| hésiter | choisir + craindre + attendre | seju meli SIsu | verbe |
| hôpital | guérir + maison | sone MAmi | nom |
| hôte | maison + recevoir + personne | mami pufo KAtu | nom |
| hôtel | dormir + maison | mawa MAmi | nom |
| icône | image + signe | ŋemi NIŋo | nom |
| identité | même + personne + nom | nata katu LAnu | nom |
| idéal | vouloir + premier + bon | wisu wosa PAnu | qualité |
| illusion | sembler + vrai + image | niwe moku ŊEmi | nom |
| imaginaire | rêver + autre | somo PUka | qualité |
| immobilier | maison + terre + marché | mami nuka ŊOmu | nom |
| immédiatement | sans + attendre + tôt | loke sisu FAju | qualité |
| impact | frapper + changer + fruit | nuji susa TIju | nom |
| importance | compter + grand + côté | kuji tupu SEka | nom |
| impression | sembler + idée | niwe FIto | nom |
| impressionnant | voir + très + fort | maka mole LIje | qualité |
| imprimer | papier + écrire | meŋa SUwu | verbe |
| impulsion | pousser + fort + fois | tasa lije LIso | nom |
| impérial | roi + grand + propre | wuso tupu TIŋi | qualité |
| impôt | loi + payer + argent | taŋe puxi MEjo | nom |
| inaugurer | ouvrir + commencer | sumi KOsa | verbe |
| incarner | idée + corps + voir + ǁa | fito pata MAka ǁa | verbe |
| incendie | brûler + grand + feu | muke tupu NImi | nom |
| incident | mauvais + petit + fois | kuti pupi LIso | nom |
| inclinaison | bas + côté + nombre | wene seka ŊOta | nom |
| incontournable | sans + passer + important | loke loto ŊIpu | qualité |
| incroyable | croire + difficile | pele SOla | qualité |
| indemnité | perdre + retourner + argent | siji suje MEjo | nom |
| indicatif | signe + voir + clair | niŋo maka WOjo | qualité |
| indice | chercher + voir + signe | jipe maka NIŋo | nom |
| indique | signe + voir + ǁa | niŋo MAka ǁa | verbe |
| industrie | beaucoup + construire + manière | mupu kojo JEli | nom |
| industriel | beaucoup + construire + propre | mupu kojo TIŋi | qualité |
| indépendance | libre + vivre + manière | sofu kumi JEli | nom |
| indépendant | décider + seul + libre | juxu tufa SOfu | qualité |
| infanterie | pied + guerre + personne | leko woxu KAtu | nom |
| infini | sans + finir | loke MEto | qualité |
| infirmier | guérir + aider + personne | sone lale KAtu | nom |
| influence | penser + changer + manière | tuni susa JEli | nom |
| info | savoir + envoyer + mot | kupa fonu TUto | nom |
| information | savoir + chose | kupa PAli | nom |
| informer | savoir + dire | kupa TAlu | verbe |
| inférieur | nombre + bas | ŋota WEne | qualité |
| ingrédient | mélanger + nourriture + partie | felu jufa ŊEti | nom |
| ingénierie | construire + savoir | kojo KUpa | nom |
| ingénieur | construire + personne | kojo KAtu | nom |
| initialement | commencer + premier | kosa WOsa | qualité |
| initiative | premier + commencer + manière | wosa kosa JEli | nom |
| injection | eau + entrer + fois | lapu kofi LIso | nom |
| inoubliable | oublier + difficile | jasu SOla | qualité |
| inquiet | craindre + triste | meli FAki | qualité |
| inscription | entrer + écrire + nom | kofi suwu LAnu | nom |
| inscrire | ranger + nom + écrire | jato lanu SUwu | verbe |
| insertion | entre + mettre + fois | sixa niku LIso | nom |
| instar | même + manière | nata JEli | nom |
| institution | loi + ensemble + personne | taŋe jese KAtu | nom |
| intellectuel | penser + savoir + propre | tuni kupa TIŋi | qualité |
| intelligent | comprendre + facile | weka POpe | qualité |
| intensité | fort + nombre | lije ŊOta | nom |
| interdiction | loi + refuser + mot | taŋe ŋuku TUto | nom |
| interface | entre + utiliser + outil | sixa mixa ŊOni | nom |
| intermédiaire | entre + aider + personne | sixa lale KAtu | nom |
| international | pays + entre + ensemble | fipi sixa JEse | qualité |
| interne | milieu + propre | jeno TIŋi | qualité |
| internet | monde + lier + corde | jile nupe KApe | nom |
| interview | demander + répondre + fois | tafu jeta LIso | nom |
| intime | personne + près + propre | katu kiwa TIŋi | qualité |
| intimité | seul + garder + partie | tufa nono ŊEti | nom |
| intituler | nom + donner | lanu KIku | verbe |
| intégralité | sans + manquer + partie | loke foji ŊEti | nom |
| intégré | lier + ensemble + propre | nupe jese TIŋi | qualité |
| intérieur | milieu + endroit | jeno JOma | nom |
| intérêt | vouloir + savoir + idée | wisu kupa FIto | nom |
| inutile | aider + sans + bon | lale loke PAnu | qualité |
| invasion | guerre + entrer + fois | woxu kofi LIso | nom |
| inventaire | compter + ranger + livre | kuji jato TEke | nom |
| inventer | nouveau + faire | muta PApu | verbe |
| investissement | mettre + gagner + argent | niku jewa MEjo | nom |
| investisseur | mettre + argent + personne | niku mejo KAtu | nom |
| invitation | venir + demander + mot | tika tafu TUto | nom |
| invité | venir + demander + personne | tika tafu KAtu | nom |
| issu | naître + nouveau | wopo MUta | qualité |
| issue | sortir + chemin | fisa NAlo | nom |
| itinéraire | choisir + aller + chemin | seju muni NAlo | nom |
| jaunir | jaune + ǀa | jisa ǀa | verbe |
| jeudi | fête + jour | ŋume PIti | nom |
| jeunesse | jeune + temps | leji NIpa | nom |
| jouet | enfant + jouer + outil | laka wapi ŊOni | nom |
| joueur | jouer + personne | wapi KAtu | nom |
| journal | jour + nouveau + papier | piti muta MEŋa | nom |
| journaliste | nouveau + écrire + personne | muta suwu KAtu | nom |
| judiciaire | loi + décider + propre | taŋe juxu TIŋi | qualité |
| juge | loi + décider + personne | taŋe juxu KAtu | nom |
| jugement | loi + décider + mot | taŋe juxu TUto | nom |
| juridiction | loi + décider + endroit | taŋe juxu JOma | nom |
| juridique | loi + suivre + sûr | taŋe pase FIje | qualité |
| jus | fruit + serrer + eau | tiju sunu LApu | nom |
| justice | loi + bon + manière | taŋe panu JEli | nom |
| kit | partie + ensemble + outil | ŋeti jese ŊOni | nom |
| label | choisir + bon + signe | seju panu NIŋo | nom |
| laboratoire | essayer + maison | lafi MAmi | nom |
| laine | mouton + cheveu | jaŋu JUwi | nom |
| lame | mince + tranchant + métal | jeku fini MIŋe | nom |
| lampe | clair + outil | wojo ŊOni | nom |
| largeur | large + nombre | suko ŊOta | nom |
| larme | œil + eau | lati LApu | nom |
| leader | conduire + premier | fiwu WOsa | qualité |
| lecteur | lire + personne | sewi KAtu | nom |
| lecture | lire + fois | sewi LIso | nom |
| lendemain | après + jour | jame PIti | nom |
| lettre | écrire + papier | suwu MEŋa | nom |
| lever | monter + ǁa | jote ǁa | verbe |
| levier | monter + bâton | jote PEni | nom |
| leçon | apprendre + savoir + partie | jaji kupa ŊEti | nom |
| liaison | lier + entre + chemin | nupe sixa NAlo | nom |
| libéral | choisir + libre | seju SOfu | qualité |
| licence | permettre + écrire + papier | jawo suwu MEŋa | nom |
| licorne | corne + cheval | sima LAxe | nom |
| lien | tenir + corde | wipu KApe | nom |
| ligne | mince + chemin | jeku NAlo | nom |
| lignée | naître + suivre + famille | wopo pase FAme | nom |
| ligue | jouer + lier + personne | wapi nupe KAtu | nom |
| limite | finir + bord | meto WOwu | nom |
| limité | bord + tenir + petit | wowu wipu PUpi | qualité |
| linge | laver + maison + vêtement | juka mami JOfe | nom |
| linguistique | langage + penser + propre | ŋepa tuni TIŋi | qualité |
| liquide | couler + chose | tawa PAli | nom |
| liste | ranger + mot | jato TUto | nom |
| littoral | mer + terre + bord | tuja nuka WOwu | nom |
| littéraire | livre + écrire + propre | teke suwu TIŋi | qualité |
| littéralement | mot + même | tuto NAta | qualité |
| live | temps + même + voix | nipa nata KIxi | nom |
| livraison | porter + donner + fois | fika kiku LIso | nom |
| livrer | porter + donner | fika KIku | verbe |
| livret | petit + livre | pupi TEke | nom |
| liège | écorce + bois | tano ŊUte | nom |
| local | endroit + près | joma KIwa | qualité |
| localité | vivre + petit + endroit | kumi pupi JOma | nom |
| locataire | maison + payer + personne | mami puxi KAtu | nom |
| location | payer + utiliser + temps | puxi mixa NIpa | nom |
| logique | penser + droit | tuni KUko | qualité |
| logo | nom + image + signe | lanu ŋemi NIŋo | nom |
| loisir | libre + jouer + temps | sofu wapi NIpa | nom |
| longtemps | long + temps | jumu NIpa | nom |
| longueur | long + nombre | jumu ŊOta | nom |
| look | voir + vêtement + image | maka jofe ŊEmi | nom |
| lot | ranger + ensemble + partie | jato jese ŊEti | nom |
| loup | forêt + chien | muja NOpu | nom |
| ludique | jouer + beau | wapi MUwe | qualité |
| lumineux | clair + plein | wojo SIpu | qualité |
| lundi | travailler + jour | naki PIti | nom |
| lunette | œil + voir + outil | lati maka ŊOni | nom |
| lycée | jeune + grand + école | leji tupu TIfi | nom |
| lâcher | tenir + laisser | wipu WAte | verbe |
| lèvre | bouche + bord | joki WOwu | nom |
| légende | vieux + dire + histoire | taku talu FIfe | nom |
| léger | sans + lourd | loke PUjo | qualité |
| législatif | loi + faire + propre | taŋe papu TIŋi | qualité |
| législation | loi + ensemble + livre | taŋe jese TEke | nom |
| légitime | loi + accepter + bon | taŋe taxo PAnu | qualité |
| légèrement | peu + faible | lupi WEtu | qualité |
| légèreté | peu + lourd + côté | lupi pujo SEka | nom |
| machine | travailler + outil | naki ŊOni | nom |
| magasin | vendre + maison | joju MAmi | nom |
| magazine | image + nouveau + livre | ŋemi muta TEke | nom |
| magie | mot + changer + manière | tuto susa JEli | nom |
| magique | mot + changer + autre | tuto susa PUka | qualité |
| magnifique | très + beau | mole MUwe | qualité |
| mail | envoyer + écrire + mot | fonu suwu TUto | nom |
| maillot | corps + jouer + vêtement | pata wapi JOfe | nom |
| maintenance | réparer + garder + manière | lowe nono JEli | nom |
| maire | ville + choisir + personne | lomu seju KAtu | nom |
| mairie | ville + loi + maison | lomu taŋe MAmi | nom |
| majeur | grand + important | tupu ŊIpu | qualité |
| majoritairement | grand + partie + ensemble | tupu ŋeti JEse | qualité |
| majorité | nombre + grand + partie | ŋota tupu ŊEti | nom |
| malheureusement | arriver + mauvais | noko KUti | qualité |
| management | conduire + travailler + manière | fiwu naki JEli | nom |
| manche | bras + vêtement + partie | sali jofe ŊEti | nom |
| mandat | permettre + faire + temps | jawo papu NIpa | nom |
| manifestation | peuple + voir + fois | toje maka LIso | nom |
| manteau | froid + vêtement | pike JOfe | nom |
| manuel | savoir + apprendre + livre | kupa jaji TEke | nom |
| maquillage | visage + couleur + manière | saso wala JEli | nom |
| marchand | vendre + personne | joju KAtu | nom |
| marchandise | vendre + prendre + partie | joju nani ŊEti | nom |
| mardi | courir + jour | wupa PIti | nom |
| marge | papier + vide + bord | meŋa lofo WOwu | nom |
| mariage | mari + épouse + fête | pafi seni ŊUme | nom |
| marier | mari + lier | pafi NUpe | verbe |
| marin | mer + travailler + personne | tuja naki KAtu | nom |
| marine | mer + combattre + peuple | tuja fepa TOje | nom |
| maritime | mer + propre | tuja TIŋi | qualité |
| mariée | se marier + femme | kexu TIna | nom |
| marque | mettre + signe + voir + ǁa | niku niŋo MAka ǁa | verbe |
| masculin | homme + propre | luta TIŋi | qualité |
| masque | visage + couvrir + vêtement | saso wewi JOfe | nom |
| massage | main + serrer + manière | kita sunu JEli | nom |
| masse | lourd + chose | pujo PAli | nom |
| massif | grand + lourd | tupu PUjo | qualité |
| match | combattre + jouer + fois | fepa wapi LIso | nom |
| matelas | dormir + mou + lit | mawa muxo FEso | nom |
| maternelle | petit + enfant + école | pupi laka TIfi | nom |
| mathématiques | nombre + savoir | ŋota KUpa | nom |
| mature | grand + finir + prêt | tupu meto PUŋu | qualité |
| maturité | grand + finir + temps | tupu meto NIpa | nom |
| matériau | construire + chose | kojo PAli | nom |
| matériel | préparer + travailler + outil | ŋanu naki ŊOni | nom |
| maximum | nombre + dernier + haut | ŋota nofi JUjo | qualité |
| maître | apprendre + donner + personne | jaji kiku KAtu | nom |
| maîtresse | école + femme + personne | tifi tina KAtu | nom |
| meilleur | premier + bon | wosa PAnu | qualité |
| membre | ensemble + partie | jese ŊEti | nom |
| menace | mauvais + promettre + mot | kuti maxe TUto | nom |
| mensuel | mois + nouveau + papier | wuji muta MEŋa | nom |
| mental | esprit + propre | wuwo TIŋi | qualité |
| mention | nom + dire + mot | lanu talu TUto | nom |
| menu | manger + choisir + papier | kaki seju MEŋa | nom |
| mercredi | enfant + jour | laka PIti | nom |
| message | envoyer + mot | fonu TUto | nom |
| messagerie | envoyer + recevoir + manière | fonu pufo JEli | nom |
| meuble | maison + utiliser + bois | mami mixa ŊUte | nom |
| meurtre | personne + tuer + fois | katu napo LIso | nom |
| micro | voix + prendre + outil | kixi nani ŊOni | nom |
| midi | milieu + jour | jeno PIti | nom |
| mieux | bon + haut | panu JUjo | qualité |
| migrant | vivre + partir + personne | kumi tiwo KAtu | nom |
| militaire | guerre + prêt | woxu PUŋu | qualité |
| militant | croire + combattre + personne | pele fepa KAtu | nom |
| millier | beaucoup + nombre | mupu ŊOta | nom |
| mine | terre + creuser + endroit | nuka wamu JOma | nom |
| mineur | jeune + loi + personne | leji taŋe KAtu | nom |
| minimum | premier + bas + nombre | wosa wene ŊOta | nom |
| ministre | pays + travailler + personne | fipi naki KAtu | nom |
| ministère | loi + travailler + maison | taŋe naki MAmi | nom |
| minuit | milieu + nuit | jeno WAku | nom |
| minute | petit + heure | pupi TOme | nom |
| minéral | terre + dur + pierre | nuka kaxe PUwu | nom |
| miracle | dieu + arriver + fois | tewe noko LIso | nom |
| miroir | même + image + outil | nata ŋemi ŊOni | nom |
| mise | mettre + manière | niku JEli | nom |
| mission | envoyer + faire + partie | fonu papu ŊEti | nom |
| misère | pauvre + souffrir + temps | sefa wafa NIpa | nom |
| mixte | autre + mélanger + ensemble | puka felu JEse | qualité |
| mobile | changer + endroit + libre | susa joma SOfu | qualité |
| mobilité | endroit + changer + manière | joma susa JEli | nom |
| modalité | choisir + faire + manière | seju papu JEli | nom |
| mode | nouveau + vêtement + manière | muta jofe JEli | nom |
| moderne | temps + nouveau | nipa MUta | qualité |
| modeste | sans + voir + important | loke maka ŊIpu | qualité |
| module | ajouter + utiliser + partie | nuxu mixa ŊEti | nom |
| modèle | petit + image | pupi ŊEmi | nom |
| moindre | peu + bas | lupi WEne | qualité |
| moitié | milieu + partie | jeno ŊEti | nom |
| molécule | lier + partie | nupe ŊEti | nom |
| monastère | dieu + ensemble + maison | tewe jese MAmi | nom |
| mondial | monde + ensemble | jile JEse | qualité |
| monnaie | acheter + payer + argent | fula puxi MEjo | nom |
| monstre | craindre + grand + animal | meli tupu JImi | nom |
| montant | argent + nombre | mejo ŊOta | nom |
| montre | voir + ǁa | maka ǁa | verbe |
| montrer | voir + ǁa | maka ǁa | verbe |
| monument | oublier + sans + maison | jasu loke MAmi | nom |
| monétaire | argent + payer + propre | mejo puxi TIŋi | qualité |
| moral | faire + bon | papu PAnu | qualité |
| moteur | tourner + outil | tepa ŊOni | nom |
| motif | faire + raison | papu SUlo | nom |
| moto | monter + roue + voiture | jote jixo WExi | nom |
| mouiller | mouillé + ǁa | jepi ǁa | verbe |
| moule | plein + tenir + boîte | sipu wipu JAxa | nom |
| moulin | vent + maison | noli MAmi | nom |
| mousse | air + mou + partie | mefa muxo ŊEti | nom |
| moustique | sang + insecte | jusi WIxe | nom |
| mouvement | changer + endroit | susa JOma | nom |
| moyen | réussir + manière | falo JEli | nom |
| multiple | partie + beaucoup | ŋeti MUpu | qualité |
| multiplication | beaucoup + ajouter | mupu NUxu | nom |
| multiplier | beaucoup + ajouter | mupu NUxu | verbe |
| municipal | ville + loi + propre | lomu taŋe TIŋi | qualité |
| municipalité | ville + loi + personne | lomu taŋe KAtu | nom |
| murmurer | doux + parler | fete LIni | verbe |
| muscle | fort + viande | lije WUlu | nom |
| musculaire | corps + fort + propre | pata lije TIŋi | qualité |
| musical | chanter + bruit + beau | naju fune MUwe | qualité |
| musée | garder + voir + maison | nono maka MAmi | nom |
| mutuel | ensemble + même | jese NAta | qualité |
| mystère | cacher + comprendre + idée | fupo weka FIto | nom |
| mythe | dieu + vieux + histoire | tewe taku FIfe | nom |
| mythique | dieu + histoire + propre | tewe fife TIŋi | qualité |
| mâle | homme + animal | luta JImi | nom |
| mécanique | roue + faire + prêt | jixo papu PUŋu | qualité |
| mécanisme | partie + tourner + outil | ŋeti tepa ŊOni | nom |
| médaille | gagner + signe + métal | jewa niŋo MIŋe | nom |
| médecin | guérir + personne | sone KAtu | nom |
| médecine | guérir + savoir | sone KUpa | nom |
| média | peuple + dire + manière | toje talu JEli | nom |
| médiatique | peuple + dire + propre | toje talu TIŋi | qualité |
| médical | guérir + manière | sone JEli | nom |
| médicament | guérir + chose | sone PAli | nom |
| médiéval | histoire + milieu + vieux | fife jeno TAku | qualité |
| ménage | vivre + maison + personne | kumi mami KAtu | nom |
| mérite | bon + faire + raison | panu papu SUlo | nom |
| métallique | métal + propre | miŋe TIŋi | qualité |
| méthode | savoir + chemin | kupa NAlo | nom |
| métier | apprendre + travailler + manière | jaji naki JEli | nom |
| métro | ville + dessous + voiture | lomu fopu WExi | nom |
| métropole | grand + ville | tupu LOmu | nom |
| météo | air + jour + temps | mefa piti NIpa | nom |
| national | pays + ensemble | fipi JEse | qualité |
| nationalité | pays + loi + nom | fipi taŋe LAnu | nom |
| nature | terre + vivre + monde | nuka kumi JIle | nom |
| naturel | terre + vivre + vrai | nuka kumi MOku | qualité |
| nausée | vomir + vouloir | wita WIsu | nom |
| navigation | bateau + conduire + manière | neŋi fiwu JEli | nom |
| naviguer | bateau + conduire | neŋi FIwu | verbe |
| nef | dieu + maison + partie | tewe mami ŊEti | nom |
| nerf | ressentir + corde | wifi KApe | nom |
| nettoyer | propre + ǁa | tiŋi ǁa | verbe |
| neutre | sans + choisir + calme | loke seju ŊIka | qualité |
| news | nouveau + dire + mot | muta talu TUto | nom |
| niveau | haut + nombre | jujo ŊOta | nom |
| noblesse | roi + famille + peuple | wuso fame TOje | nom |
| noircir | noir + ǀa | liwi ǀa | verbe |
| noix | dur + peau + fruit | kaxe pute TIju | nom |
| nord | soleil + sombre + côté | kaju tefo SEka | nom |
| normalement | faire + même | papu NAta | qualité |
| norme | même + loi | nata TAŋe | nom |
| notaire | loi + écrire + personne | taŋe suwu KAtu | nom |
| note | court + écrire + mot | piji suwu TUto | nom |
| noter | garder + écrire | nono SUwu | verbe |
| notice | utiliser + court + papier | mixa piji MEŋa | nom |
| notoriété | beaucoup + connaître + nom | mupu tusu LAnu | nom |
| nourrir | manger + ǁa | kaki ǁa | verbe |
| nouveauté | nouveau + fruit | muta TIju | nom |
| nouvelle | nouveau + mot | muta TUto | nom |
| noyau | dur + milieu + partie | kaxe jeno ŊEti | nom |
| nuance | couleur + petit + côté | wala pupi SEka | nom |
| numéro | nom + nombre | lanu ŊOta | nom |
| nébuleux | nuage + même | tule NAta | qualité |
| nécessairement | sans + autre + sûr | loke puka FIje | qualité |
| nécessité | manquer + faire + raison | foji papu SUlo | nom |
| négociation | parler + accepter + fois | lini taxo LIso | nom |
| objectif | vouloir + réussir + fruit | wisu falo TIju | nom |
| obligatoire | loi + faire + sûr | taŋe papu FIje | qualité |
| observatoire | ciel + voir + endroit | pako maka JOma | nom |
| obstacle | aller + contre + mur | muni nefe JEje | nom |
| obtention | chercher + recevoir + fois | jipe pufo LIso | nom |
| occasion | bon + fois | panu LIso | nom |
| occidental | soleil + descendre + propre | kaju welo TIŋi | qualité |
| occuper | prendre + tenir | nani WIpu | verbe |
| océan | grand + mer | tupu TUja | nom |
| odeur | nez + sentir + air | nafa mipe MEfa | nom |
| offensive | premier + combattre + fois | wosa fepa LIso | nom |
| office | travailler + loi + endroit | naki taŋe JOma | nom |
| officiel | loi + accepter + sûr | taŋe taxo FIje | qualité |
| officiellement | loi + dire + sûr | taŋe talu FIje | qualité |
| officier | guerre + haut + personne | woxu jujo KAtu | nom |
| offre | donner + choisir + partie | kiku seju ŊEti | nom |
| omelette | œuf + nourriture | nija JUfa | nom |
| onde | tourner + chemin | tepa NAlo | nom |
| onglet | ouvrir + signe | sumi NIŋo | nom |
| opinion | croire + idée | pele FIto | nom |
| opportunité | bon + essayer + fois | panu lafi LIso | nom |
| option | choisir + chemin | seju NAlo | nom |
| optique | œil + voir + propre | lati maka TIŋi | qualité |
| opéra | chanter + jouer + histoire | naju wapi FIfe | nom |
| opérateur | outil + utiliser + personne | ŋoni mixa KAtu | nom |
| orage | fort + pluie | lije WUti | nom |
| oral | bouche + dire + propre | joki talu TIŋi | qualité |
| orbite | milieu + tourner + chemin | jeno tepa NAlo | nom |
| orchestre | ensemble + chanter + personne | jese naju KAtu | nom |
| ordinateur | penser + boîte | tuni JAxa | nom |
| ordonnance | guérir + écrire + papier | sone suwu MEŋa | nom |
| ordre | ranger + manière | jato JEli | nom |
| oreiller | plume + sac | luli SEse | nom |
| organe | corps + partie | pata ŊEti | nom |
| organique | corps + vivre + propre | pata kumi TIŋi | qualité |
| organisateur | préparer + ranger + personne | ŋanu jato KAtu | nom |
| organisation | lier + ranger | nupe JAto | nom |
| organiser | lier + ranger | nupe JAto | verbe |
| oriental | soleil + monter + propre | kaju jote TIŋi | qualité |
| originaire | naître + endroit + propre | wopo joma TIŋi | qualité |
| original | autre + nouveau | puka MUta | qualité |
| originalité | autre + nouveau + côté | puka muta SEka | nom |
| origine | commencer + endroit | kosa JOma | nom |
| orteil | pied + doigt | leko WAje | nom |
| ose | craindre + sans + essayer | meli loke LAfi | verbe |
| ouest | soleil + descendre + côté | kaju welo SEka | nom |
| ouverture | ouvrir + trou | sumi SIŋu | nom |
| ouvrier | travailler + personne | naki KAtu | nom |
| oxygène | vivre + air | kumi MEfa | nom |
| pack | ensemble + utiliser + partie | jese mixa ŊEti | nom |
| page | livre + feuille | teke MAji | nom |
| paiement | payer + fois | puxi LIso | nom |
| paille | sec + herbe | saja TUwi | nom |
| palais | roi + grand + maison | wuso tupu MAmi | nom |
| palette | couleur + ranger + outil | wala jato ŊOni | nom |
| panier | porter + garder + sac | fika nono SEse | nom |
| panique | craindre + très + fort | meli mole LIje | qualité |
| panneau | voir + bois | maka ŊUte | nom |
| pansement | couvrir + coudre | wewi TEmi | nom |
| pantalon | jambe + vêtement | wiko JOfe | nom |
| paragraphe | écrire + idée + partie | suwu fito ŊEti | nom |
| parallèle | suivre + côté + chemin | pase seka NAlo | nom |
| paramètre | changer + choisir + nombre | susa seju ŊOta | nom |
| parc | ensemble + jardin | jese SEme | nom |
| parcours | passer + chemin | loto NAlo | nom |
| parfait | sans + mauvais + bon | loke kuti PAnu | qualité |
| parfaitement | sans + manquer + bon | loke foji PAnu | qualité |
| parfois | peu + fois | lupi LIso | qualité |
| parfum | bon + sentir + air | panu mipe MEfa | nom |
| pari | gagner + croire + argent | jewa pele MEjo | nom |
| parking | voiture + rester + endroit | wexi fuma JOma | nom |
| parquet | bois + dessous + partie | ŋute fopu ŊEti | nom |
| partenaire | faire + ensemble + personne | papu jese KAtu | nom |
| partenariat | promettre + ensemble + manière | maxe jese JEli | nom |
| participant | partie + prendre + personne | ŋeti nani KAtu | nom |
| participer | partie + prendre | ŋeti NAni | verbe |
| particularité | autre + important + côté | puka ŋipu SEka | nom |
| particulièrement | autre + important | puka ŊIpu | qualité |
| partiel | partie + seul | ŋeti TUfa | qualité |
| partiellement | partie + seulement | ŋeti MAfu | qualité |
| partisan | croire + aider + personne | pele lale KAtu | nom |
| passager | voyager + porter + personne | lifa fika KAtu | nom |
| passion | aimer + fort + heureux | pipa lije SOku | nom |
| patience | calme + attendre + manière | ŋika sisu JEli | nom |
| patient | malade + recevoir + personne | sifo pufo KAtu | nom |
| patrimoine | vieux + garder + partie | taku nono ŊEti | nom |
| patron | travailler + conduire + personne | naki fiwu KAtu | nom |
| pause | attendre + court + temps | sisu piji NIpa | nom |
| pauvreté | argent + peu + côté | mejo lupi SEka | nom |
| pavillon | petit + dehors + maison | pupi fena MAmi | nom |
| payant | payer + sûr | puxi FIje | qualité |
| paysage | terre + voir + image | nuka maka ŊEmi | nom |
| paysan | champ + personne | fusi KAtu | nom |
| peindre | couleur + mettre | wala NIku | verbe |
| peine | souffrir + esprit | wafa WUwo | nom |
| peintre | couleur + image + personne | wala ŋemi KAtu | nom |
| peinture | couleur + image | wala ŊEmi | nom |
| pension | temps + recevoir + argent | nipa pufo MEjo | nom |
| pente | descendre + côté + terre | welo seka NUka | nom |
| perceuse | percer + outil | mepi ŊOni | nom |
| performance | faire + réussir + fruit | papu falo TIju | nom |
| perle | rond + petit + pierre | kuse pupi PUwu | nom |
| permanence | rester + long + temps | fuma jumu NIpa | nom |
| permanent | rester + même | fuma NAta | qualité |
| perso | personne + partie | katu ŊEti | nom |
| personnage | histoire + personne | fife KAtu | nom |
| personnel | personne + seul | katu TUfa | qualité |
| perte | perdre + fois | siji LIso | nom |
| pharmacie | guérir + vendre + maison | sone joju MAmi | nom |
| phase | changer + temps + partie | susa nipa ŊEti | nom |
| photo | clair + image | wojo ŊEmi | nom |
| photographe | clair + image + personne | wojo ŋemi KAtu | nom |
| phrase | lier + mot | nupe TUto | nom |
| physique | chose + savoir | pali KUpa | nom |
| physiquement | corps + faire + propre | pata papu TIŋi | qualité |
| phénomène | arriver + voir + fois | noko maka LIso | nom |
| pic | montagne + haut + partie | kisu jujo ŊEti | nom |
| pile | dessus + ranger + partie | seto jato ŊEti | nom |
| pilotage | voiture + conduire + manière | wexi fiwu JEli | nom |
| pilote | conduire + voiture + personne | fiwu wexi KAtu | nom |
| pire | mauvais + haut | kuti JUjo | qualité |
| piscine | nager + eau + trou | pine lapu SIŋu | nom |
| piste | suivre + chemin | pase NAlo | nom |
| piège | cacher + prendre + outil | fupo nani ŊOni | nom |
| piédestal | se tenir debout + endroit | jutu JOma | nom |
| place | milieu + village | jeno KOwe | nom |
| plafond | chambre + dessus + mur | piso seto JEje | nom |
| plage | mer + bord | tuja WOwu | nom |
| plainte | souffrir + dire + mot | wafa talu TUto | nom |
| plan | construire + image | kojo ŊEmi | nom |
| planète | ciel + terre | pako NUka | nom |
| plaque | mince + lisse + partie | jeku powi ŊEti | nom |
| plat | sans + courbe + lisse | loke sojo POwi | qualité |
| plateau | lisse + porter + outil | powi fika ŊOni | nom |
| plateforme | tenir + dessus + partie | wipu seto ŊEti | nom |
| plomberie | eau + couler + manière | lapu tawa JEli | nom |
| plombier | eau + réparer + personne | lapu lowe KAtu | nom |
| plonger | eau + descendre | lapu WElo | verbe |
| plongée | eau + descendre + fois | lapu welo LIso | nom |
| plumer | plume + enlever | luli PAxu | verbe |
| plupart | grand + partie | tupu ŊEti | nom |
| pneu | air + couvrir + roue | mefa wewi JIxo | nom |
| poche | vêtement + garder + sac | jofe nono SEse | nom |
| pochette | petit + garder + sac | pupi nono SEse | nom |
| podium | gagner + haut + endroit | jewa jujo JOma | nom |
| poignard | tuer + couteau | napo ŊIto | nom |
| poignée | main + tenir + partie | kita wipu ŊEti | nom |
| point | petit + signe | pupi NIŋo | nom |
| pointe | mince + dernier + partie | jeku nofi ŊEti | nom |
| poitrine | corps + devant + partie | pata fomi ŊEti | nom |
| police | loi + garder + personne | taŋe nono KAtu | nom |
| politique | pays + loi + important | fipi taŋe ŊIpu | qualité |
| pollution | sale + être + manière | note niti JEli | nom |
| pompe | eau + pousser + outil | lapu tasa ŊOni | nom |
| pompier | feu + enlever + personne | nimi paxu KAtu | nom |
| pont | rivière + chemin | kime NAlo | nom |
| populaire | peuple + aimer + beau | toje pipa MUwe | qualité |
| popularité | peuple + aimer + heureux | toje pipa SOku | nom |
| porcherie | cochon + maison | ŋuwa MAmi | nom |
| porno | corps + vouloir + image | pata wisu ŊEmi | nom |
| port | bateau + endroit | neŋi JOma | nom |
| portable | porter + facile | fika POpe | qualité |
| portail | grand + entrer + porte | tupu kofi LUse | nom |
| porte-parole | peuple + dire + personne | toje talu KAtu | nom |
| portefeuille | argent + porter + sac | mejo fika SEse | nom |
| porteur | porter + personne | fika KAtu | nom |
| portrait | visage + image | saso ŊEmi | nom |
| position | rester + côté | fuma SEka | nom |
| possession | prendre + garder + partie | nani nono ŊEti | nom |
| possibilité | permettre + manière | jawo JEli | nom |
| post | envoyer + nouveau + mot | fonu muta TUto | nom |
| poste | travailler + endroit | naki JOma | nom |
| poster | papier + envoyer | meŋa FOnu | verbe |
| pot | garder + petit + boîte | nono pupi JAxa | nom |
| potager | légume + jardin | nuŋe SEme | nom |
| potentiel | être + fort + côté | niti lije SEka | nom |
| potentiellement | être + presque + sûr | niti ŋali FIje | qualité |
| pouce | grand + doigt | tupu WAje | nom |
| poudre | mince + poussière | jeku WUmi | nom |
| poulet | jeune + poule | leji ŊIji | nom |
| poumon | respirer + sac | japa SEse | nom |
| pourrir | pourri + ǀa | kone ǀa | verbe |
| poursuite | chercher + suivre + fois | jipe pase LIso | nom |
| pourtant | contre + même | nefe NAta | qualité |
| poésie | beau + chanter + mot | muwe naju TUto | nom |
| poétique | mot + chanter + beau | tuto naju MUwe | qualité |
| poêle | cuire + lisse + outil | lufu powi ŊOni | nom |
| presse | nouveau + écrire + papier | muta suwu MEŋa | nom |
| prestation | faire + aider + fois | papu lale LIso | nom |
| prestigieux | peuple + bon + important | toje panu ŊIpu | qualité |
| preuve | vrai + signe | moku NIŋo | nom |
| primaire | apprendre + premier | jaji WOsa | qualité |
| prime | gagner + ajouter + argent | jewa nuxu MEjo | nom |
| principe | faire + premier + idée | papu wosa FIto | nom |
| printemps | nouveau + saison | muta NIxi | nom |
| priori | avant + penser + premier | mewu tuni WOsa | qualité |
| priorité | faire + premier + partie | papu wosa ŊEti | nom |
| prise | prendre + main | nani KIta | nom |
| prison | fermer + personne + maison | kifo katu MAmi | nom |
| prisonnier | fermer + garder + personne | kifo nono KAtu | nom |
| prix | payer + argent | puxi MEjo | nom |
| prière | dieu + demander + mot | tewe tafu TUto | nom |
| pro | travailler + savoir + prêt | naki kupa PUŋu | qualité |
| probablement | croire + presque + sûr | pele ŋali FIje | qualité |
| problème | difficile + chose | sola PAli | nom |
| problématique | difficile + important | sola ŊIpu | qualité |
| processus | suivre + partie + manière | pase ŋeti JEli | nom |
| prochain | suivre + premier | pase WOsa | qualité |
| prochainement | venir + temps + près | tika nipa KIwa | qualité |
| procureur | loi + mauvais + personne | taŋe kuti KAtu | nom |
| procès | loi + décider + fois | taŋe juxu LIso | nom |
| procédure | suivre + loi + manière | pase taŋe JEli | nom |
| procédé | faire + suivre + manière | papu pase JEli | nom |
| producteur | construire + vendre + personne | kojo joju KAtu | nom |
| productivité | travailler + fruit + nombre | naki tiju ŊOta | nom |
| produit | fabriquer + finir + chose | kojo meto PAli | nom |
| professeur | école + personne | tifi KAtu | nom |
| professionnel | payer + travailler + sûr | puxi naki FIje | qualité |
| profil | visage + côté | saso SEka | nom |
| profit | vendre + gagner + argent | joju jewa MEjo | nom |
| profondeur | profond + nombre | moxi ŊOta | nom |
| programme | écrire + chemin | suwu NAlo | nom |
| programmer | écrire + chemin | suwu NAlo | verbe |
| progressivement | partie + suivre + lent | ŋeti pase LOja | qualité |
| progrès | être + bon + fruit | niti panu TIju | nom |
| promenade | marcher + calme + chemin | kopu ŋika NAlo | nom |
| promotion | vendre + bas + argent | joju wene MEjo | nom |
| promouvoir | haut + monter + ǁa | jujo JOte ǁa | verbe |
| propagande | croire + peuple + mot | pele toje TUto | nom |
| propos | dire + mot | talu TUto | nom |
| propriétaire | garder + maison + personne | nono mami KAtu | nom |
| propriété | garder + personne + partie | nono katu ŊEti | nom |
| protection | garder + manière | nono JEli | nom |
| protocole | suivre + écrire + loi | pase suwu TAŋe | nom |
| prouver | vrai + voir + ǁa | moku MAka ǁa | verbe |
| provenance | venir + commencer + endroit | tika kosa JOma | nom |
| provenir | commencer + venir | kosa TIka | verbe |
| province | pays + terre + partie | fipi nuka ŊEti | nom |
| provisoire | temps + court | nipa PIji | qualité |
| proximité | près + endroit | kiwa JOma | nom |
| précieux | argent + haut + important | mejo jujo ŊIpu | qualité |
| précis | signe + vrai + clair | niŋo moku WOjo | qualité |
| précédent | avant + premier | mewu WOsa | qualité |
| préfecture | loi + ville + maison | taŋe lomu MAmi | nom |
| préférence | aimer + premier + idée | pipa wosa FIto | nom |
| préjudice | perdre + mauvais + fruit | siji kuti TIju | nom |
| prérequis | avant + dépendre + chose | mewu sile PAli | nom |
| présence | rester + endroit | fuma JOma | nom |
| présent | temps + même | nipa NAta | qualité |
| présente | voir + ǁa | maka ǁa | verbe |
| présidence | pays + conduire + temps | fipi fiwu NIpa | nom |
| président | pays + choisir + personne | fipi seju KAtu | nom |
| présidentielle | pays + choisir + fois | fipi seju LIso | nom |
| prétexte | cacher + dire + raison | fupo talu SUlo | nom |
| prévision | avant + voir + idée | mewu maka FIto | nom |
| prévoir | avant + voir | mewu MAka | verbe |
| prêtre | dieu + parler + personne | tewe lini KAtu | nom |
| pseudo | cacher + autre + nom | fupo puka LAnu | nom |
| psychologique | esprit + ressentir + propre | wuwo wifi TIŋi | qualité |
| public | peuple + libre | toje SOfu | qualité |
| publicitaire | vendre + voir + propre | joju maka TIŋi | qualité |
| publicité | vendre + voir + image | joju maka ŊEmi | nom |
| publier | peuple + voir + ǁa | toje MAka ǁa | verbe |
| puits | creuser + eau + trou | wamu lapu SIŋu | nom |
| pur | sans + mélanger + propre | loke felu TIŋi | qualité |
| pâlir | blanc + ǀa | lepe ǀa | verbe |
| pâte | mélanger + mou + nourriture | felu muxo JUfa | nom |
| péché | dieu + mauvais + fois | tewe kuti LIso | nom |
| pédagogie | apprendre + aider + manière | jaji lale JEli | nom |
| pédagogique | apprendre + aider + propre | jaji lale TIŋi | qualité |
| péninsule | mer + bord + terre | tuja wowu NUka | nom |
| périhélie | soleil + près + endroit | kaju kiwa JOma | nom |
| périmètre | bord + long + nombre | wowu jumu ŊOta | nom |
| période | temps + partie | nipa ŊEti | nom |
| pétrole | terre + brûler + huile | nuka muke ŊAko | nom |
| pêche | poisson + prendre + manière | jiti nani JEli | nom |
| pêcheur | poisson + personne | jiti KAtu | nom |
| pôle | terre + dernier + endroit | nuka nofi JOma | nom |
| quai | bateau + arriver + bord | neŋi noko WOwu | nom |
| qualifié | apprendre + savoir + prêt | jaji kupa PUŋu | qualité |
| qualité | bon + côté | panu SEka | nom |
| quantité | compter + nombre | kuji ŊOta | nom |
| quartier | ville + partie | lomu ŊEti | nom |
| quotidien | jour + même | piti NAta | qualité |
| quête | chercher + long + chemin | jipe jumu NAlo | nom |
| race | animal + ressembler + famille | jimi mexu FAme | nom |
| rachat | retourner + acheter + fois | suje fula LIso | nom |
| racisme | peuple + détester + manière | toje texa JEli | nom |
| raconter | histoire + dire | fife TAlu | verbe |
| radio | loin + son | lime FUne | nom |
| raisonnable | penser + bon | tuni PAnu | qualité |
| ramasser | terre + prendre | nuka NAni | verbe |
| randonnée | marcher + long + chemin | kopu jumu NAlo | nom |
| rappel | sans + oublier + mot | loke jasu TUto | nom |
| rapport | voir + écrire + papier | maka suwu MEŋa | nom |
| rare | trouver + difficile | pawo SOla | qualité |
| rarement | fois + peu | liso LUpi | qualité |
| rayon | clair + droit + chemin | wojo kuko NAlo | nom |
| rebelle | loi + contre + libre | taŋe nefe SOfu | qualité |
| recensement | personne + compter + nombre | katu kuji ŊOta | nom |
| recette | cuire + écrire + manière | lufu suwu JEli | nom |
| reconnaissance | remercier + heureux | foko SOku | nom |
| record | premier + gagner + nombre | wosa jewa ŊOta | nom |
| recours | aider + chercher + manière | lale jipe JEli | nom |
| recrutement | travailler + choisir + fois | naki seju LIso | nom |
| recueil | écrire + ensemble + livre | suwu jese TEke | nom |
| recul | derrière + aller + fois | jolo muni LIso | nom |
| refroidir | froid + ǁa | pike ǁa | verbe |
| registre | nom + garder + livre | lanu nono TEke | nom |
| regretter | passer + triste + penser | loto faki TUni | verbe |
| regrouper | ensemble + lier | jese NUpe | verbe |
| reine | femme + roi | tina WUso | nom |
| rejet | refuser + fois | ŋuku LIso | nom |
| relais | suivre + changer + personne | pase susa KAtu | nom |
| relatif | changer + autre | susa PUka | qualité |
| relief | dessus + haut | seto JUjo | qualité |
| relier | entre + lier | sixa NUpe | verbe |
| religieux | dieu + croire + sûr | tewe pele FIje | qualité |
| religion | dieu + croire + manière | tewe pele JEli | nom |
| remarquable | voir + important | maka ŊIpu | qualité |
| remarque | voir + dire | maka TAlu | verbe |
| remboursement | retourner + payer + argent | suje puxi MEjo | nom |
| remplacement | enlever + autre + fois | paxu puka LIso | nom |
| remplir | plein + ǁa | sipu ǁa | verbe |
| rendement | travailler + gagner + nombre | naki jewa ŊOta | nom |
| rendez | rencontrer + fois | woni LIso | nom |
| rendez-vous | décider + rencontrer + heure | juxu woni TOme | nom |
| renforcer | fort + ǀa + ǁa | lije ǀa ǁa | verbe |
| renouvelable | nouveau + être + facile | muta niti POpe | qualité |
| renouvellement | nouveau + mettre + fois | muta niku LIso | nom |
| renovation | vieux + réparer + manière | taku lowe JEli | nom |
| repas | manger + fois | kaki LIso | nom |
| reportage | voir + dire + histoire | maka talu FIfe | nom |
| repos | calme + rester + temps | ŋika fuma NIpa | nom |
| repose | fatigué + calme + rester | telo ŋika FUma | verbe |
| reprise | finir + commencer + fois | meto kosa LIso | nom |
| représentant | peuple + parler + personne | toje lini KAtu | nom |
| requête | demander + écrire + mot | tafu suwu TUto | nom |
| respect | personne + bon + manière | katu panu JEli | nom |
| respectivement | suivre + même + ensemble | pase nata JEse | qualité |
| responsabilité | garder + faire + partie | nono papu ŊEti | nom |
| responsable | garder + personne | nono KAtu | nom |
| ressource | utiliser + garder + partie | mixa nono ŊEti | nom |
| restaurant | manger + maison | kaki MAmi | nom |
| retard | tard + arriver + temps | lewo noko NIpa | nom |
| retenue | tenir + refuser + manière | wipu ŋuku JEli | nom |
| retrait | enlever + fois | paxu LIso | nom |
| retraite | travailler + finir + temps | naki meto NIpa | nom |
| revanche | perdre + gagner + fois | siji jewa LIso | nom |
| revenu | travailler + gagner + argent | naki jewa MEjo | nom |
| revue | nouveau + suivre + livre | muta pase TEke | nom |
| rez-de-chaussée | maison + terre + partie | mami nuka ŊEti | nom |
| richesse | beaucoup + garder + argent | mupu nono MEjo | nom |
| rideau | fenêtre + couvrir + vêtement | fose wewi JOfe | nom |
| rigueur | loi + suivre + manière | taŋe pase JEli | nom |
| risque | craindre + raison | meli SUlo | nom |
| rive | rivière + bord | kime WOwu | nom |
| rizière | riz + champ | tuŋo FUsi | nom |
| robe | corps + long + vêtement | pata jumu JOfe | nom |
| robot | métal + personne | miŋe KAtu | nom |
| rocher | grand + pierre | tupu PUwu | nom |
| romantique | aimer + doux | pipa FEte | qualité |
| rougir | rouge + ǀa | wiwa ǀa | verbe |
| routier | chemin + conduire + personne | nalo fiwu KAtu | nom |
| royal | roi + propre | wuso TIŋi | qualité |
| rubrique | nom + écrire + partie | lanu suwu ŊEti | nom |
| ruine | vieux + casser + maison | taku fuwi MAmi | nom |
| ruisseau | petit + rivière | pupi KIme | nom |
| rupture | casser + lier + fois | fuwi nupe LIso | nom |
| rural | campagne + propre | mowo TIŋi | qualité |
| rythme | suivre + même + fois | pase nata LIso | nom |
| râteau | gratter + outil | miwi ŊOni | nom |
| règle | faire + loi | papu TAŋe | nom |
| règlement | ranger + écrire + loi | jato suwu TAŋe | nom |
| réagir | après + répondre | jame JEta | verbe |
| réalisateur | image + conduire + personne | ŋemi fiwu KAtu | nom |
| réaliste | voir + vrai | maka MOku | qualité |
| récemment | passer + temps + près | loto nipa KIwa | qualité |
| réception | recevoir + fois | pufo LIso | nom |
| réchauffer | chaud + ǁa | kawi ǁa | verbe |
| récolte | champ + prendre + fruit | fusi nani TIju | nom |
| récompense | réussir + donner + fruit | falo kiku TIju | nom |
| récréation | jouer + temps | wapi NIpa | nom |
| rédacteur | mot + écrire + personne | tuto suwu KAtu | nom |
| rédaction | écrire + manière | suwu JEli | nom |
| réduit | changer + petit | susa PUpi | qualité |
| réellement | être + vrai | niti MOku | qualité |
| réflexion | penser + temps + idée | tuni nipa FIto | nom |
| réforme | loi + changer + manière | taŋe susa JEli | nom |
| réfrigérateur | nourriture + froid + boîte | jufa pike JAxa | nom |
| réfugié | craindre + partir + personne | meli tiwo KAtu | nom |
| référence | trouver + signe | pawo NIŋo | nom |
| référendum | peuple + demander + fois | toje tafu LIso | nom |
| régime | manger + manière | kaki JEli | nom |
| régiment | guerre + ranger + personne | woxu jato KAtu | nom |
| régional | pays + partie + propre | fipi ŋeti TIŋi | qualité |
| réglage | changer + bon + manière | susa panu JEli | nom |
| régler | bon + ranger | panu JAto | verbe |
| régner | roi + conduire | wuso FIwu | verbe |
| régulièrement | temps + suivre + même | nipa pase NAta | qualité |
| répartir | partie + partager | ŋeti TOso | verbe |
| répertoire | nom + ranger + livre | lanu jato TEke | nom |
| républicain | peuple + loi + propre | toje taŋe TIŋi | qualité |
| république | peuple + loi + pays | toje taŋe FIpi | nom |
| réputation | peuple + dire + nom | toje talu LAnu | nom |
| réputé | connaître + peuple + important | tusu toje ŊIpu | qualité |
| réseau | lier + corde | nupe KApe | nom |
| réserve | garder + partie | nono ŊEti | nom |
| réserver | avant + garder | mewu NOno | verbe |
| résidence | rester + maison | fuma MAmi | nom |
| résider | maison + vivre | mami KUmi | verbe |
| résistant | casser + difficile | fuwi SOla | qualité |
| résolution | décider + fort + idée | juxu lije FIto | nom |
| résultat | finir + chose | meto PAli | nom |
| résulter | après + naître | jame WOpo | verbe |
| résumé | court + dire + mot | piji talu TUto | nom |
| rétablir | bon + retourner | panu SUje | verbe |
| réunion | rencontrer + ensemble + fois | woni jese LIso | nom |
| réunir | ensemble + mettre | jese NIku | verbe |
| réussite | réussir + fois | falo LIso | nom |
| réveil | dormir + finir + fois | mawa meto LIso | nom |
| réveiller | dormir + ǀo + ǁa | mawa ǀo ǁa | verbe |
| révision | retourner + apprendre + fois | suje jaji LIso | nom |
| révolte | loi + refuser | taŋe ŊUku | verbe |
| révolutionnaire | loi + changer + fort | taŋe susa LIje | qualité |
| rôle | personne + faire + partie | katu papu ŊEti | nom |
| s'approcher | près + aller | kiwa MUni | verbe |
| s'assombrir | sombre + ǀa | tefo ǀa | verbe |
| s'endormir | dormir + ǀa | mawa ǀa | verbe |
| s'éloigner | loin + aller | lime MUni | verbe |
| sac à dos | dos + sac | pepo SEse | nom |
| saga | suivre + long + histoire | pase jumu FIfe | nom |
| sage | penser + calme | tuni ŊIka | qualité |
| saigner | sang + couler | jusi TAwa | verbe |
| sain | corps + bon | pata PAnu | qualité |
| saint | dieu + bon | tewe PAnu | qualité |
| saisie | main + prendre + fois | kita nani LIso | nom |
| salaire | travailler + recevoir + argent | naki pufo MEjo | nom |
| salarié | travailler + recevoir + personne | naki pufo KAtu | nom |
| salir | sale + ǁa | note ǁa | verbe |
| salive | bouche + eau | joki LApu | nom |
| salle | ensemble + chambre | jese PIso | nom |
| salon | recevoir + chambre | pufo PIso | nom |
| samedi | marché + jour | ŋomu PIti | nom |
| sanglot | pleurer + bruit | jake FUne | nom |
| sanguin | sang + même | jusi NAta | qualité |
| sanitaire | corps + garder + propre | pata nono TIŋi | qualité |
| santé | bon + corps | panu PAta | nom |
| satellite | ciel + tourner + partie | pako tepa ŊEti | nom |
| satisfaction | réussir + heureux | falo SOku | nom |
| satisfait | vouloir + recevoir + heureux | wisu pufo SOku | qualité |
| sauce | manger + goûter + eau | kaki fowa LApu | nom |
| sauterelle | sauter + insecte | jefu WIxe | nom |
| sauvage | animal + libre | jimi SOfu | qualité |
| sauvegarde | même + garder + partie | nata nono ŊEti | nom |
| saveur | goûter + bouche + côté | fowa joki SEka | nom |
| scandale | mauvais + dire + fois | kuti talu LIso | nom |
| schéma | peu + voir + image | lupi maka ŊEmi | nom |
| science | vrai + savoir | moku KUpa | nom |
| scientifique | savoir + personne | kupa KAtu | nom |
| scolaire | école + apprendre + prêt | tifi jaji PUŋu | qualité |
| score | jouer + gagner + nombre | wapi jewa ŊOta | nom |
| scrutin | choisir + compter + fois | seju kuji LIso | nom |
| sculpture | pierre + couper + image | puwu tota ŊEmi | nom |
| scène | jouer + endroit | wapi JOma | nom |
| scénario | écrire + jouer + histoire | suwu wapi FIfe | nom |
| se reposer | calme + rester | ŋika FUma | verbe |
| se réveiller | dormir + ǀo | mawa ǀo | verbe |
| se taire | parler + ǀo | lini ǀo | verbe |
| secondaire | important + bas | ŋipu WEne | qualité |
| secours | craindre + aider + fois | meli lale LIso | nom |
| secret | cacher + chose | fupo PAli | nom |
| secrétaire | aider + écrire + personne | lale suwu KAtu | nom |
| secteur | couper + partie | tota ŊEti | nom |
| seigneur | terre + roi + personne | nuka wuso KAtu | nom |
| senior | vieux + personne | taku KAtu | nom |
| sens | mot + idée | tuto FIto | nom |
| sensation | corps + ressentir + côté | pata wifi SEka | nom |
| sensibilité | facile + ressentir + côté | pope wifi SEka | nom |
| sensible | ressentir + facile | wifi POpe | qualité |
| sentier | petit + chemin | pupi NAlo | nom |
| sentiment | ressentir + cœur | wifi TImu | nom |
| serrurier | porte + fermer + personne | luse kifo KAtu | nom |
| serveur | boire + donner + personne | nilu kiku KAtu | nom |
| service | aider + manière | lale JEli | nom |
| serviette | essuyer + outil | lopa ŊOni | nom |
| session | ensemble + faire + temps | jese papu NIpa | nom |
| set | utiliser + ensemble + partie | mixa jese ŊEti | nom |
| seuil | entrer + bord | kofi WOwu | nom |
| sexe | homme + femme + famille | luta tina FAme | nom |
| sexy | corps + vouloir + beau | pata wisu MUwe | qualité |
| shirt | bras + court + vêtement | sali piji JOfe | nom |
| show | peuple + jouer + fois | toje wapi LIso | nom |
| signature | écrire + nom | suwu LAnu | nom |
| signer | nom + écrire | lanu SUwu | verbe |
| silhouette | corps + sombre + image | pata tefo ŊEmi | nom |
| simplicité | facile + comprendre + manière | pope weka JEli | nom |
| single | chanter + seul + mot | naju tufa TUto | nom |
| siège | s'asseoir + endroit | suti JOma | nom |
| ski | neige + passer + outil | tipe loto ŊOni | nom |
| social | personne + ensemble | katu JEse | qualité |
| société | vivre + ensemble + peuple | kumi jese TOje | nom |
| soigneusement | faire + penser + sûr | papu tuni FIje | qualité |
| soin | guérir + aider + manière | sone lale JEli | nom |
| solaire | soleil + propre | kaju TIŋi | qualité |
| soldat | guerre + personne | woxu KAtu | nom |
| solde | compter + garder + argent | kuji nono MEjo | nom |
| solidaire | ensemble + aider + prêt | jese lale PUŋu | qualité |
| solidarité | ensemble + aider + cœur | jese lale TImu | nom |
| solitaire | vivre + seul | kumi TUfa | qualité |
| solo | jouer + seul | wapi TUfa | qualité |
| solution | réussir + idée | falo FIto | nom |
| somme | ensemble + ajouter + nombre | jese nuxu ŊOta | nom |
| sommeil | dormir + temps | mawa NIpa | nom |
| sommet | haut + dernier + partie | jujo nofi ŊEti | nom |
| sondage | demander + peuple + nombre | tafu toje ŊOta | nom |
| sonner | bruit + donner | fune KIku | verbe |
| sonore | bruit + entendre + clair | fune tili WOjo | qualité |
| sorte | ressembler + partie | mexu ŊEti | nom |
| sortie | sortir + porte | fisa LUse | nom |
| souci | penser + craindre + raison | tuni meli SUlo | nom |
| soudain | sans + attendre + rapide | loke sisu LOsi | qualité |
| soufflet | souffler + outil | kilo ŊOni | nom |
| soupe | eau + nourriture | lapu JUfa | nom |
| souplesse | plier + facile + côté | wufe pope SEka | nom |
| source | eau + commencer + endroit | lapu kosa JOma | nom |
| sourcil | œil + cheveu | lati JUwi | nom |
| sourire | petit + rire | pupi PUme | verbe |
| souris | petit + animal | pupi JImi | nom |
| soutien | aider + main | lale KIta | nom |
| souverain | pays + seul + libre | fipi tufa SOfu | qualité |
| souveraineté | pays + décider + manière | fipi juxu JEli | nom |
| spa | eau + laver + endroit | lapu juka JOma | nom |
| spatial | ciel + endroit + propre | pako joma TIŋi | qualité |
| spectacle | voir + jouer + fois | maka wapi LIso | nom |
| spectaculaire | voir + très + important | maka mole ŊIpu | qualité |
| spectateur | jouer + voir + personne | wapi maka KAtu | nom |
| sport | corps + jouer + manière | pata wapi JEli | nom |
| sportif | corps + jouer + fort | pata wapi LIje | qualité |
| spécialement | seulement + autre | mafu PUka | qualité |
| spécialisé | savoir + seul + prêt | kupa tufa PUŋu | qualité |
| spécialité | savoir + faire + côté | kupa papu SEka | nom |
| spécifiquement | seulement + propre | mafu TIŋi | qualité |
| squelette | os + corps | jija PAta | nom |
| stabilité | rester + tenir + manière | fuma wipu JEli | nom |
| stade | corps + jouer + endroit | pata wapi JOma | nom |
| stage | apprendre + travailler + temps | jaji naki NIpa | nom |
| stand | vendre + petit + endroit | joju pupi JOma | nom |
| standard | suivre + même + loi | pase nata TAŋe | nom |
| star | beaucoup + connaître + personne | mupu tusu KAtu | nom |
| station | arriver + attendre + endroit | noko sisu JOma | nom |
| statistique | compter + nombre + clair | kuji ŋota WOjo | qualité |
| statue | personne + pierre + image | katu puwu ŊEmi | nom |
| statut | loi + personne + côté | taŋe katu SEka | nom |
| stock | garder + utiliser + partie | nono mixa ŊEti | nom |
| stockage | garder + ranger + manière | nono jato JEli | nom |
| stratégie | penser + gagner + chemin | tuni jewa NAlo | nom |
| stratégique | gagner + penser + important | jewa tuni ŊIpu | qualité |
| stress | craindre + serrer + esprit | meli sunu WUwo | nom |
| studio | petit + vivre + chambre | pupi kumi PIso | nom |
| style | ressembler + manière | mexu JEli | nom |
| successeur | travailler + suivre + personne | naki pase KAtu | nom |
| successivement | fois + suivre + ensemble | liso pase JEse | qualité |
| succès | réussir + fruit | falo TIju | nom |
| succéder | après + suivre | jame PAse | verbe |
| sud | soleil + haut + côté | kaju jujo SEka | nom |
| sueur | peau + eau | pute LApu | nom |
| suffire | assez + être | feja NIti | verbe |
| suite | suivre + partie | pase ŊEti | nom |
| sujet | parler + idée | lini FIto | nom |
| super | très + bon | mole PAnu | qualité |
| superficie | terre + large + nombre | nuka suko ŊOta | nom |
| supplément | ajouter + partie | nuxu ŊEti | nom |
| supplémentaire | ajouter + autre | nuxu PUka | qualité |
| support | tenir + dessous + partie | wipu fopu ŊEti | nom |
| suprême | haut + dernier | jujo NOfi | qualité |
| supérieur | travailler + haut + personne | naki jujo KAtu | nom |
| surprenant | penser + autre | tuni PUka | qualité |
| surpris | arriver + penser + autre | noko tuni PUka | qualité |
| surprise | sans + attendre + fois | loke sisu LIso | nom |
| surveillance | garder + voir + manière | nono maka JEli | nom |
| surveiller | garder + voir | nono MAka | verbe |
| survie | vivre + rester + temps | kumi fuma NIpa | nom |
| susceptible | colère + facile | ŋulu POpe | qualité |
| suspension | haut + tenir + manière | jujo wipu JEli | nom |
| symbole | idée + voir + signe | fito maka NIŋo | nom |
| symbolique | signe + idée + propre | niŋo fito TIŋi | qualité |
| sympa | aimer + facile | pipa POpe | qualité |
| symptôme | malade + voir + signe | sifo maka NIŋo | nom |
| syndrome | malade + ensemble + signe | sifo jese NIŋo | nom |
| système | lier + partie + manière | nupe ŋeti JEli | nom |
| systématiquement | fois + suivre + même | liso pase NAta | qualité |
| séance | faire + heure | papu TOme | nom |
| sécher | sec + ǁa | saja ǁa | verbe |
| sécurité | craindre + sans + paix | meli loke KUŋe | nom |
| séduire | aimer + ǁa | pipa ǁa | verbe |
| sélection | choisir + partie | seju ŊEti | nom |
| séminaire | apprendre + parler + fois | jaji lini LIso | nom |
| séquence | suivre + partie + fois | pase ŋeti LIso | nom |
| série | suivre + fois | pase LIso | nom |
| sérieusement | faire + important + sûr | papu ŋipu FIje | qualité |
| sérieux | faire + sûr | papu FIje | qualité |
| sévère | loi + tenir + dur | taŋe wipu KAxe | qualité |
| tableau | voir + image + bois | maka ŋemi ŊUte | nom |
| tablette | mince + lisse + bois | jeku powi ŊUte | nom |
| tache | sale + couleur + signe | note wala NIŋo | nom |
| taille | corps + haut + nombre | pata jujo ŊOta | nom |
| taire | sans + parler + garder | loke lini NOno | verbe |
| talent | faire + facile + côté | papu pope SEka | nom |
| tandis | temps + pendant | nipa PIfu | qualité |
| tapis | pied + lisse + vêtement | leko powi JOfe | nom |
| tarif | payer + décider + nombre | puxi juxu ŊOta | nom |
| tarte | fruit + pain | tiju MEse | nom |
| tartine | couvrir + pain | wewi MEse | nom |
| tasse | boire + outil | nilu ŊOni | nom |
| taux | partager + nombre | toso ŊOta | nom |
| taxe | loi + prendre + argent | taŋe nani MEjo | nom |
| taxi | payer + porter + voiture | puxi fika WExi | nom |
| tchat | envoyer + répondre + mot | fonu jeta TUto | nom |
| technicien | outil + savoir + personne | ŋoni kupa KAtu | nom |
| technique | faire + manière | papu JEli | nom |
| technologie | outil + savoir | ŋoni KUpa | nom |
| technologique | outil + nouveau + propre | ŋoni muta TIŋi | qualité |
| teint | visage + peau + couleur | saso pute WAla | nom |
| temple | dieu + maison | tewe MAmi | nom |
| temporaire | temps + rester + court | nipa fuma PIji | qualité |
| température | chaud + nombre | kawi ŊOta | nom |
| tempête | fort + vent | lije NOli | nom |
| tendance | changer + côté | susa SEka | nom |
| teneur | mélanger + partie + nombre | felu ŋeti ŊOta | nom |
| tentative | vouloir + essayer + fois | wisu lafi LIso | nom |
| tenue | porter + ensemble + vêtement | fika jese JOfe | nom |
| terrain | bord + terre | wowu NUka | nom |
| terrasse | dehors + lisse + endroit | fena powi JOma | nom |
| terrible | craindre + très + mauvais | meli mole KUti | qualité |
| territoire | peuple + terre | toje NUka | nom |
| territorial | terre + bord + propre | nuka wowu TIŋi | qualité |
| terroir | terre + champ + endroit | nuka fusi JOma | nom |
| test | essayer + voir + fois | lafi maka LIso | nom |
| texte | écrire + mot | suwu TUto | nom |
| thème | parler + milieu + idée | lini jeno FIto | nom |
| thé | feuille + chaud + eau | maji kawi LApu | nom |
| thématique | parler + idée + propre | lini fito TIŋi | qualité |
| théorie | savoir + idée | kupa FIto | nom |
| théorique | penser + idée + propre | tuni fito TIŋi | qualité |
| thérapeutique | guérir + propre | sone TIŋi | qualité |
| thérapie | guérir + préparer + manière | sone ŋanu JEli | nom |
| théâtre | histoire + jouer + maison | fife wapi MAmi | nom |
| tissu | corde + coudre + partie | kape temi ŊEti | nom |
| titre | livre + nom | teke LAnu | nom |
| titulaire | nom + garder + personne | lanu nono KAtu | nom |
| toile | corde + lier + partie | kape nupe ŊEti | nom |
| toilette | corps + laver + fois | pata juka LIso | nom |
| toiture | couvrir + toit | wewi LAŋi | nom |
| tolérance | autre + accepter + manière | puka taxo JEli | nom |
| tonnerre | ciel + bruit | pako FUne | nom |
| torchon | essuyer + vêtement | lopa JOfe | nom |
| tort | faire + mauvais + fruit | papu kuti TIju | nom |
| total | ajouter + nombre | nuxu ŊOta | nom |
| totalement | ensemble + plein | jese SIpu | qualité |
| tour | haut + maison | jujo MAmi | nom |
| tourisme | voyager + voir + manière | lifa maka JEli | nom |
| touriste | voyager + voir + personne | lifa maka KAtu | nom |
| touristique | voyager + voir + propre | lifa maka TIŋi | qualité |
| tournant | tourner + côté + chemin | tepa seka NAlo | nom |
| tournoi | jouer + gagner + fois | wapi jewa LIso | nom |
| tousser | malade + souffler | sifo KIlo | verbe |
| trace | passer + signe | loto NIŋo | nom |
| tracé | chemin + voir + signe | nalo maka NIŋo | nom |
| tradition | vieux + suivre + manière | taku pase JEli | nom |
| traditionnel | vieux + suivre + même | taku pase NAta | qualité |
| traduction | langue + changer + mot | mome susa TUto | nom |
| trafic | chemin + passer + manière | nalo loto JEli | nom |
| train | lier + roue + voiture | nupe jixo WExi | nom |
| trait | droit + écrire + signe | kuko suwu NIŋo | nom |
| traite | lait + prendre + fois | keŋi nani LIso | nom |
| trajet | aller + chemin | muni NAlo | nom |
| tranquillement | faire + calme | papu ŊIka | qualité |
| transfert | porter + changer + endroit | fika susa JOma | nom |
| transport | aller + outil | muni ŊOni | nom |
| transporter | porter + aller | fika MUni | verbe |
| travers | courbe + côté | sojo SEka | nom |
| traverser | côté + aller | seka MUni | verbe |
| tribu | famille + lier + peuple | fame nupe TOje | nom |
| tribunal | loi + décider + maison | taŋe juxu MAmi | nom |
| tronc | arbre + corps | sana PAta | nom |
| trouble | calme + perdre + raison | ŋika siji SUlo | nom |
| troupe | marcher + ensemble + personne | kopu jese KAtu | nom |
| trésor | garder + riche + partie | nono paŋi ŊEti | nom |
| tube | long + trou + partie | jumu siŋu ŊEti | nom |
| tunnel | dessous + chemin | fopu NAlo | nom |
| tutelle | garder + loi + manière | nono taŋe JEli | nom |
| tuyau | eau + chemin | lapu NAlo | nom |
| type | ressembler + famille | mexu FAme | nom |
| typique | famille + même | fame NAta | qualité |
| tâche | faire + donner + partie | papu kiku ŊEti | nom |
| téléchargement | recevoir + garder + fois | pufo nono LIso | nom |
| télécharger | outil + recevoir | ŋoni PUfo | verbe |
| téléphone | loin + voix | lime KIxi | nom |
| téléphonique | loin + parler + propre | lime lini TIŋi | qualité |
| téléviser | loin + image + envoyer | lime ŋemi FOnu | verbe |
| télévision | loin + image | lime ŊEmi | nom |
| témoignage | voir + vrai + mot | maka moku TUto | nom |
| témoin | voir + dire + personne | maka talu KAtu | nom |
| tétine | sucer + outil | luno ŊOni | nom |
| uni | lier + ensemble | nupe JEse | qualité |
| uniforme | vêtement + même | jofe NAta | qualité |
| union | lier + ensemble + partie | nupe jese ŊEti | nom |
| unité | compter + partie | kuji ŊEti | nom |
| univers | tout + monde | kena JIle | nom |
| universel | monde + plein + même | jile sipu NAta | qualité |
| universitaire | école + savoir + haut | tifi kupa JUjo | qualité |
| université | grand + école | tupu TIfi | nom |
| urbain | ville + propre | lomu TIŋi | qualité |
| urbanisme | ville + construire + manière | lomu kojo JEli | nom |
| urgence | attendre + sans + temps | sisu loke NIpa | nom |
| usage | utiliser + manière | mixa JEli | nom |
| usager | utiliser + personne | mixa KAtu | nom |
| user | émoussé + ǀa | lelu ǀa | verbe |
| usine | fabriquer + maison | kojo MAmi | nom |
| utile | aider + bon | lale PAnu | qualité |
| utilisation | utiliser + faire | mixa PApu | nom |
| utilité | utiliser + aider + côté | mixa lale SEka | nom |
| vacance | sans + tenir + endroit | loke wipu JOma | nom |
| vaccin | contre + malade | nefe SIfo | nom |
| vague | eau + monter + partie | lapu jote ŊEti | nom |
| vainqueur | gagner + personne | jewa KAtu | nom |
| vaisseau | grand + mer + bateau | tupu tuja NEŋi | nom |
| vaisselle | manger + boire + outil | kaki nilu ŊOni | nom |
| valable | accepter + bon | taxo PAnu | qualité |
| valeur | payer + nombre | puxi ŊOta | nom |
| valider | vrai + accepter | moku TAxo | verbe |
| vallée | bas + terre | wene NUka | nom |
| valoir | argent + être | mejo NIti | verbe |
| vapeur | eau + chaud + air | lapu kawi MEfa | nom |
| variable | changer + facile | susa POpe | qualité |
| varier | autre + changer | puka SUsa | verbe |
| variété | ressembler + autre + famille | mexu puka FAme | nom |
| vaste | très + large | mole SUko | qualité |
| vedette | voir + premier + personne | maka wosa KAtu | nom |
| veille | avant + jour | mewu PIti | nom |
| veiller | nuit + garder | waku NOno | verbe |
| vendeur | vendre + personne | joju KAtu | nom |
| vendredi | fatigué + jour | telo PIti | nom |
| vente | vendre + fois | joju LIso | nom |
| verbe | faire + dire + mot | papu talu TUto | nom |
| verdir | vert + ǀa | topo ǀa | verbe |
| vernis | bois + couvrir + huile | ŋute wewi ŊAko | nom |
| verre | boire + outil | nilu ŊOni | nom |
| version | changer + manière | susa JEli | nom |
| vertu | bon + faire + côté | panu papu SEka | nom |
| vestige | vieux + rester + partie | taku fuma ŊEti | nom |
| victime | mauvais + recevoir + personne | kuti pufo KAtu | nom |
| victoire | combattre + gagner + fois | fepa jewa LIso | nom |
| vider | vide + ǁa | lofo ǁa | verbe |
| vidéo | suivre + image | pase ŊEmi | nom |
| vieillir | vieux + ǀa | taku ǀa | verbe |
| vif | vivre + rapide | kumi LOsi | qualité |
| vigne | monter + fruit + arbre | jote tiju SAna | nom |
| vigueur | fort + corps | lije PAta | nom |
| villa | dehors + grand + maison | fena tupu MAmi | nom |
| vin | fruit + boire + eau | tiju nilu LApu | nom |
| violence | frapper + fort + manière | nuji lije JEli | nom |
| violent | frapper + fort | nuji LIje | qualité |
| virtuel | sembler + être + vrai | niwe niti MOku | qualité |
| virus | petit + malade | pupi SIfo | nom |
| vis | tourner + lier + métal | tepa nupe MIŋe | nom |
| vis-à-vis | côté + contre | seka NEfe | qualité |
| viser | côté + tirer | seka JInu | verbe |
| visibilité | voir + clair + côté | maka wojo SEka | nom |
| visiteur | venir + voir + personne | tika maka KAtu | nom |
| visuel | œil + voir + image | lati maka ŊEmi | nom |
| vitre | fenêtre + clair + partie | fose wojo ŊEti | nom |
| vivant | vivre + fort | kumi LIje | qualité |
| vivement | très + rapide | mole LOsi | qualité |
| voile | vent + bateau + vêtement | noli neŋi JOfe | nom |
| voisinage | voisin + endroit | fefi JOma | nom |
| volant | air + voler + libre | mefa lila SOfu | qualité |
| volcan | feu + montagne | nimi KIsu | nom |
| volet | fenêtre + couvrir + bois | fose wewi ŊUte | nom |
| voleur | dérober + personne | noxa KAtu | nom |
| volontaire | vouloir + libre | wisu SOfu | qualité |
| volonté | vouloir + fort + esprit | wisu lije WUwo | nom |
| volume | plein + endroit + nombre | sipu joma ŊOta | nom |
| vote | choisir + signe | seju NIŋo | nom |
| voter | signe + choisir | niŋo SEju | verbe |
| voyageur | voyager + personne | lifa KAtu | nom |
| vue | voir + image | maka ŊEmi | nom |
| végétal | terre + vivre + herbe | nuka kumi TUwi | nom |
| vélo | pied + roue + voiture | leko jixo WExi | nom |
| zone | bord + endroit | wowu JOma | nom |
| âge | vivre + année + nombre | kumi wuna ŊOta | nom |
| ère | histoire + long + temps | fife jumu NIpa | nom |
| écart | entre + autre + nombre | sixa puka ŊOta | nom |
| échange | donner + recevoir + fois | kiku pufo LIso | nom |
| échec | essayer + perdre + fois | lafi siji LIso | nom |
| échelle | monter + bois | jote ŊUte | nom |
| écho | retourner + bruit | suje FUne | nom |
| échoir | partie + recevoir | ŋeti PUfo | verbe |
| éclair | ciel + feu | pako NImi | nom |
| éclairage | voir + clair | maka WOjo | nom |
| éclat | fort + clair | lije WOjo | nom |
| écologique | terre + garder + propre | nuka nono TIŋi | qualité |
| économie | argent + marché + manière | mejo ŋomu JEli | nom |
| économique | argent + marché + important | mejo ŋomu ŊIpu | qualité |
| écran | image + mur | ŋemi JEje | nom |
| écriture | écrire + signe | suwu NIŋo | nom |
| écrivain | écrire + personne | suwu KAtu | nom |
| éditeur | livre + préparer + personne | teke ŋanu KAtu | nom |
| édition | écrire + sortir + livre | suwu fisa TEke | nom |
| égalité | même + nombre | nata ŊOta | nom |
| égard | penser + personne + côté | tuni katu SEka | nom |
| église | dieu + maison | tewe MAmi | nom |
| électeur | choisir + signe + personne | seju niŋo KAtu | nom |
| élection | choisir + peuple + fois | seju toje LIso | nom |
| électoral | peuple + choisir + propre | toje seju TIŋi | qualité |
| électricité | métal + feu | miŋe NImi | nom |
| électrique | métal + feu | miŋe NImi | qualité |
| élire | peuple + choisir | toje SEju | verbe |
| élite | premier + choisir + personne | wosa seju KAtu | nom |
| élu | peuple + choisir + personne | toje seju KAtu | nom |
| élève | apprendre + enfant | jaji LAka | nom |
| élégance | vêtement + beau + manière | jofe muwe JEli | nom |
| élégant | vêtement + beau | jofe MUwe | qualité |
| élément | premier + chose | wosa PAli | nom |
| émission | envoyer + voix + fois | fonu kixi LIso | nom |
| énergie | fort + chose | lije PAli | nom |
| épaisseur | mince + large + nombre | jeku suko ŊOta | nom |
| épice | goûter + fort + graine | fowa lije MOpa | nom |
| épisode | histoire + partie | fife ŊEti | nom |
| époque | histoire + temps | fife NIpa | nom |
| épouiller | pou + enlever | kolu PAxu | verbe |
| épreuve | essayer + dur + fois | lafi kaxe LIso | nom |
| épée | métal + tranchant + arme | miŋe fini FAfo | nom |
| équation | même + signe | nata NIŋo | nom |
| équerre | droit + outil | kuko ŊOni | nom |
| équilibre | tenir + même + côté | wipu nata SEka | nom |
| équipage | bateau + travailler + personne | neŋi naki KAtu | nom |
| équipe | travailler + ensemble + personne | naki jese KAtu | nom |
| équiper | outil + donner | ŋoni KIku | verbe |
| équivalent | même + payer + nombre | nata puxi ŊOta | nom |
| étable | vache + maison | fixu MAmi | nom |
| étage | maison + haut + partie | mami jujo ŊEti | nom |
| étang | petit + lac | pupi NIsa | nom |
| étape | passer + partie | loto ŊEti | nom |
| état | loi + pays | taŋe FIpi | nom |
| étendue | large + terre + partie | suko nuka ŊEti | nom |
| éthique | faire + bon + propre | papu panu TIŋi | qualité |
| étiquette | nom + lier + papier | lanu nupe MEŋa | nom |
| étrange | sembler + autre | niwe PUka | qualité |
| étudiant | apprendre + personne | jaji KAtu | nom |
| évacuation | craindre + sortir + fois | meli fisa LIso | nom |
| éventuellement | arriver + presque + sûr | noko ŋali FIje | qualité |
| évidemment | voir + clair | maka WOjo | qualité |
| évidence | voir + clair + raison | maka wojo SUlo | nom |
| éviter | sans + rencontrer + passer | loke woni LOto | verbe |
| évoluer | lent + changer | loja SUsa | verbe |
| évolution | lent + changer | loja SUsa | nom |
| événement | important + arriver + fois | ŋipu noko LIso | nom |
| évêque | dieu + conduire + personne | tewe fiwu KAtu | nom |
| œuvre | faire + fruit | papu TIju | nom |

## Synonymes

247 mots français rendus par une racine existante.

| Mot | Rendu par | Racine |
| --- | --- | --- |
| accéder | entrer | kofi |
| achever | finir | meto |
| addition | ajouter | nuxu |
| additionner | ajouter | nuxu |
| adorer | aimer | pipa |
| affirmer | dire | talu |
| agir | faire | papu |
| aide | aider | lale |
| amener | conduire | fiwu |
| amie | ami | sapa |
| amour | aimer | pipa |
| an | année | wuna |
| ancien | vieux | taku |
| annoncer | dire | talu |
| anti | contre | nefe |
| appeler | nom | lanu |
| apporter | porter | fika |
| appuyer | pousser | tasa |
| arrière | derrière | jolo |
| arrêter | finir | meto |
| assister | aider | lale |
| attache | lier | nupe |
| attaquer | combattre | fepa |
| atteindre | arriver | noko |
| attraper | prendre | nani |
| auto | voiture | wexi |
| battre | frapper | nuji |
| bavarder | parler | lini |
| beauté | beau | muwe |
| bel | beau | muwe |
| bien | bon | panu |
| bonheur | heureux | soku |
| brillant | clair | wojo |
| briser | casser | fuwi |
| brûlant | chaud | kawi |
| bête | animal | jimi |
| cache | cacher | fupo |
| camarade | ami | sapa |
| cause | causer | wema |
| centre | milieu | jeno |
| chaleur | chaud | kawi |
| chanson | chanter | naju |
| cherche | chercher | jipe |
| choix | choisir | seju |
| classe | école | tifi |
| conserver | garder | nono |
| considérer | penser | tuni |
| content | heureux | soku |
| copain | ami | sapa |
| coule | couler | tawa |
| courant | couler | tawa |
| croiser | rencontrer | woni |
| créer | faire | papu |
| cueillir | prendre | nani |
| cuisiner | cuire | lufu |
| dame | femme | tina |
| danse | danser | naŋa |
| demeure | rester | fuma |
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
| décéder | mourir | mati |
| défendre | garder | nono |
| démarrer | commencer | kosa |
| dépenser | payer | puxi |
| désirer | vouloir | wisu |
| emporter | prendre | nani |
| environ | presque | ŋali |
| espoir | espérer | moso |
| estimer | penser | tuni |
| estomac | ventre | fuku |
| exclusivement | seulement | mafu |
| fabrique | construire | kojo |
| fatiguer | fatigué | telo |
| figure | visage | saso |
| fin | finir | meto |
| final | dernier | nofi |
| fixer | voir | maka |
| force | fort | lije |
| frais | froid | pike |
| gamin | enfant | laka |
| gars | homme | luta |
| gens | personne | katu |
| gentil | bon | panu |
| glacé | froid | pike |
| gorge | cou | mufi |
| gros | grand | tupu |
| guère | peu | lupi |
| habiter | vivre | kumi |
| humide | mouillé | jepi |
| hurler | crier | neje |
| hyper | très | mole |
| imaginer | penser | tuni |
| immense | grand | tupu |
| individu | personne | katu |
| instant | temps | nipa |
| jeu | jouer | wapi |
| joie | heureux | soku |
| joli | beau | muwe |
| joue | jouer | wapi |
| journée | jour | piti |
| joyeux | heureux | soku |
| laid | mauvais | kuti |
| lancer | jeter | taji |
| lave | laver | juka |
| liberté | libre | sofu |
| lorsque | quand | pola |
| lumière | clair | wojo |
| lutter | combattre | fepa |
| là | ici | numu |
| mal | mauvais | kuti |
| maladie | malade | sifo |
| maman | mère | kipi |
| manque | manquer | foji |
| matinée | matin | june |
| matière | chose | pali |
| mec | homme | luta |
| mener | conduire | fiwu |
| mensonge | mentir | suxi |
| mesure | mesurer | lajo |
| mignon | beau | muwe |
| minuscule | petit | pupi |
| moment | temps | nipa |
| monsieur | homme | luta |
| monte | monter | jote |
| mort | mourir | mati |
| musique | chanter | naju |
| méchant | mauvais | kuti |
| mélange | mélanger | felu |
| mémoire | se souvenir | lixu |
| naissance | naître | wopo |
| neiger | neige | tipe |
| neuf | nouveau | muta |
| new | nouveau | muta |
| nommer | nom | lanu |
| négatif | mauvais | kuti |
| objet | chose | pali |
| obscur | sombre | tefo |
| observer | voir | maka |
| obtenir | recevoir | pufo |
| offrir | donner | kiku |
| ombre | sombre | tefo |
| papa | père | liki |
| pareil | même | nata |
| parent | père | liki |
| parole | mot | tuto |
| party | fête | ŋume |
| pensée | penser | tuni |
| peur | craindre | meli |
| placer | mettre | niku |
| plante | herbe | tuwi |
| pleuvoir | pluie | wuti |
| poids | lourd | pujo |
| pomme | fruit | tiju |
| pose | mettre | niku |
| poser | mettre | niku |
| positif | bon | panu |
| posséder | garder | nono |
| pousse | pousser | tasa |
| pratiquement | presque | ŋali |
| pression | serrer | sunu |
| principal | important | ŋipu |
| produire | faire | papu |
| promesse | promettre | maxe |
| prononcer | dire | talu |
| protéger | garder | nono |
| prénom | nom | lanu |
| prêter | donner | kiku |
| quasiment | presque | ŋali |
| question | demander | tafu |
| quitte | partir | tiwo |
| quitter | partir | tiwo |
| recherche | chercher | jipe |
| rechercher | chercher | jipe |
| reconnaître | connaître | tusu |
| regarder | voir | maka |
| rentrer | retourner | suje |
| rouler | tourner | tepa |
| route | chemin | nalo |
| rue | chemin | nalo |
| réaction | répondre | jeta |
| réel | vrai | moku |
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
| simplement | seulement | mafu |
| site | endroit | joma |
| soigner | guérir | sone |
| soirée | soir | luwa |
| sol | terre | nuka |
| solide | dur | kaxe |
| souhaiter | vouloir | wisu |
| soustraction | enlever | paxu |
| soustraire | enlever | paxu |
| souvenir | se souvenir | lixu |
| sucré | sucre | noŋu |
| suffisamment | assez | feja |
| supposer | croire | pele |
| surface | dessus | seto |
| taper | frapper | nuji |
| tendre | doux | fete |
| terme | mot | tuto |
| terminer | finir | meto |
| tete | tête | luku |
| tire | tirer | jinu |
| tombe | tomber | tonu |
| trancher | couper | tota |
| travail | travailler | naki |
| tristesse | triste | faki |
| trompe | mentir | suxi |
| truc | chose | pali |
| ultime | dernier | nofi |
| unique | seul | tufa |
| uniquement | seulement | mafu |
| vaincre | gagner | jewa |
| vie | vivre | kumi |
| visiter | voir | maka |
| vitesse | rapide | losi |
| voie | chemin | nalo |
| voyage | voyager | lifa |
| vraiment | vrai | moku |
| véritable | vrai | moku |
| vérité | vrai | moku |
| vérité | vrai | moku |
| âgé | vieux | taku |
| écouter | entendre | tili |
| écrit | écrire | suwu |
| égal | même | nata |
| énorme | grand | tupu |
