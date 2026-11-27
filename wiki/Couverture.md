[Accueil](Accueil.md) · [Prononciation](Prononciation.md) · [Phonologie](Phonologie.md) · [Le verbe](Le-verbe.md) · [Le nom](Le-nom.md) · [La phrase](La-phrase.md) · [Nombres](Nombres.md) · [Lexique](Lexique.md) · [Exemples](Exemples.md) · [Avantages](Avantages.md) · [Couverture](Couverture.md) · [Décisions](Decisions.md) · [Outils](Outils.md)

# Couverture du lexique

Page générée par `outils/couverture.py`. Elle mesure, pour les mots français fréquents absents du lexique, si leur sens peut être approché par une racine ou une paire de racines (vecteurs de sens), et propose les racines libres qui combleraient le mieux les trous. C'est une aide à la décision : les vecteurs rapprochent les mots qui apparaissent ensemble, pas toujours ceux qui partagent un sens élémentaire.

## En bref

- **2980 mots fréquents absents** analysés ; **1084** sont mal couverts (aucune racine ni paire au-dessus de 0.6).
- **Couverture pondérée par la fréquence : 63.3 / 100** aujourd'hui, **69.3 / 100** avec les 45 racines proposées.
- **Places libres** pour de nouvelles racines (2 syllabes, distance ≥ 2) : **45**.

## Les zones de sens mal couvertes

Les mots mal couverts, regroupés par sens ; le poids est la part de l'usage qu'ils représentent.

| Poids | Mots | Exemples |
| --- | --- | --- |
| 4.1 % | 107 | projet, société, cadre, public, sécurité, national, étude, emploi |
| 3.4 % | 89 | base, série, version, date, liste, carte, charge, valeur |
| 3.1 % | 80 | groupe, membre, président, rôle, ministre, auprès, direction, conseil |
| 3.0 % | 63 | site, article, gratuit, page, avis, vidéo, lien, adresse |
| 3.0 % | 69 | cas, niveau, produit, type, sujet, terme, mode, double |
| 2.0 % | 75 | bel, marque, style, gamme, salon, bain, design, idéal |
| 1.9 % | 54 | prix, euro, taux, mètre, total, maximum, dollar, minimum |
| 1.8 % | 55 | film, album, scène, cinéma, thème, artiste, acteur, théâtre |
| 1.7 % | 73 | coup, peine, vol, arrêt, chang, erreur, seconde, prison |
| 1.7 % | 59 | origine, art, œuvre, siècle, moderne, musée, maître, saint |
| 1.7 % | 50 | équipe, club, succès, match, joueur, sport, football, stade |
| 1.7 % | 52 | titre, âge, accord, contrat, régime, acte, tiers, retraite |
| 1.6 % | 40 | service, état, ordre, poste, appel, police, domicile, atelier |
| 1.5 % | 33 | vue, photo, but, accès, visite, séjour, contact, accueil |
| 1.4 % | 42 | français, anglais, américain, célèbre, allemand, britannique, russe, italien |
| 1.2 % | 40 | général, sud, tandis, siège, troupe, sommet, canton, comté |
| 1.0 % | 31 | présente, propos, pose, participe, annonce, tenue, issue, reprise |
| 0.9 % | 35 | sexe, party, week, end, porno, top, gay, bar |
| 0.5 % | 17 | honneur, vien, quitte, invite, rare, cesse, invité, fou |
| 0.4 % | 20 | rythme, bref, hasard, magie, bac, pause, humeur, guère |

## Racines proposées pour les places libres

> **À prendre avec prudence.** Les vecteurs spaCy rapprochent les mots par leur forme (tous les mots en *-tion* se ressemblent) et par le corpus web : la liste ci-dessous contient des artefacts (*organisation*, *blog*…). Le diagnostic des zones ci-dessus est fiable ; ce choix-ci est une première piste, à refaire à partir des définitions des mots (voir la feuille de route).

Choisies une à une : à chaque tour, le mot qui, devenu racine, améliore le plus la couverture des AUTRES mots (pas la sienne : une racine doit être une brique), seul ou en paire avec une racine existante. Les mots déjà traduisibles par dérivation, les mots composés en français et les jours de la semaine sont exclus. Liste à relire dans `langue/data/racines_proposees.csv` ; rien n'est ajouté au lexique.

| Ordre | Concept | Classe | Gain | Rend composables |
| --- | --- | --- | --- | --- |
| 1 | **organisation** | nom | 1.41 | politique, société, entreprise, formation, association |
| 2 | **vérification** | nom | 0.39 | mise, commande, contrôle, état, étude |
| 3 | **administrateur** | nom | 0.34 | membre, président, directeur, général, service |
| 4 | **valorisation** | nom | 0.23 | qualité, production, valeur, développement, gestion |
| 5 | **international** | qualité | 0.19 | français, national, européen, mondial, public |
| 6 | **blog** | nom | 0.19 | site, forum, page, avis, post |
| 7 | **duo** | nom | 0.16 | groupe, film, album, trio, scène |
| 8 | **caractéristique** | nom | 0.16 | type, exemple, forme, origine, présente |
| 9 | **championnat** | nom | 0.13 | club, champion, match, football, joueur |
| 10 | **présentation** | nom | 0.12 | présente, rapport, collection, édition, exposition |
| 11 | **montant** | nom | 0.11 | prix, coût, taux, total, budget |
| 12 | **contemporain** | qualité | 0.10 | art, moderne, théâtre, design, artiste |
| 13 | **conséquence** | nom | 0.10 | cas, suite, risque, système, période |
| 14 | **allemand** | nom | 0.09 | français, anglais, russe, italien, polonais |
| 15 | **entreprise** | nom | 0.09 | société, équipe, agence, domaine, client |
| 16 | **ouest** | nom | 0.08 | sud, nord, sud-est, sud-ouest, nord-est |
| 17 | **configuration** | nom | 0.08 | version, installation, option, fonction, taille |
| 18 | **démocratique** | qualité | 0.08 | politique, démocratie, populaire, économique, socialiste |
| 19 | **réalisateur** | nom | 0.07 | film, acteur, cinéma, auteur, producteur |
| 20 | **partenariat** | nom | 0.07 | projet, accord, cadre, lien, partenaire |
| 21 | **secrétaire** | nom | 0.07 | président, ministre, membre, député, directeur |
| 22 | **utilisateur** | nom | 0.07 | client, contenu, produit, cookie, lecteur |
| 23 | **administration** | nom | 0.06 | gouvernement, département, commune, police, direction |
| 24 | **tarif** | nom | 0.06 | prix, devis, forfait, taux, serrurier |
| 25 | **fiabilité** | nom | 0.06 | qualité, sécurité, efficacité, niveau, capacité |
| 26 | **mécanisme** | nom | 0.06 | système, processus, principe, cycle, rôle |
| 27 | **disposition** | nom | 0.06 | place, service, œuvre, oeuvre, réserve |
| 28 | **courriel** | nom | 0.06 | mail, e-mail, message, courrier, adresse |
| 29 | **porno** | nom | 0.05 | sexe, cul, gay, sexy, sexuel |
| 30 | **paragraphe** | nom | 0.05 | article, chapitre, alinéa, acte, annexe |
| 31 | **professionnel** | qualité | 0.05 | domicile, personnel, meilleur, sport, pro |
| 32 | **augmentation** | nom | 0.05 | baisse, hausse, population, réduction, croissance |
| 33 | **magnifique** | qualité | 0.05 | superbe, bel, idéal, incroyable, parfait |
| 34 | **installation** | nom | 0.05 | accès, chauffage, entretien, entrée, extérieur |
| 35 | **intention** | nom | 0.05 | objectif, besoin, demande, intérêt, but |
| 36 | **standard** | nom | 0.04 | type, double, norme, gamme, format |
| 37 | **pourcentage** | nom | 0.04 | niveau, taux, moyen, volume, habitant |
| 38 | **commercialisation** | nom | 0.04 | production, vente, fabrication, distribution, exploitation |
| 39 | **meurtre** | nom | 0.04 | crime, prison, assassinat, victime, suicide |
| 40 | **fiche** | nom | 0.04 | liste, carte, page, photo, note |
| 41 | **chapelle** | nom | 0.04 | saint, cathédrale, salle, paroisse, statue |
| 42 | **lieutenant** | nom | 0.04 | capitaine, colonel, commandant, officier, brigade |
| 43 | **oeuvre** | nom | 0.04 | œuvre, ouvrage, scène, accent, évidence |
| 44 | **présenter** | verbe | 0.04 | proposer, représenter, publier, convier, figurer |
| 45 | **communal** | qualité | 0.04 | commune, municipal, canton, territoire, départemental |

## Adopter une racine

1. Ajouter une ligne à la fin de `langue/data/concepts.csv` (rang, concept, classe, genre).
2. `python -m langue.generer_lexique` (incrémental : les racines existantes ne bougent pas).
3. `python outils/construire.py` puis relancer ce diagnostic.

