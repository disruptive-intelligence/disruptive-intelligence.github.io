---
title: Chapitre 26 — Identification de personne physique
source: Cyber/02 OSINT/Méthode & enquête/OSINT — cours complet.md
note: OSINT — cours complet
up:
- - OSINT — cours complet
  - ../index.md
- - PARTIE V — Personnes, identités et SOCMINT
  - index.md
---

## 26.1 Identifier : un acte plus complexe qu'il n'y paraît

**Identifier** une personne en OSINT ne se réduit pas à trouver son nom. C'est confirmer, avec un faisceau d'éléments convergents, que la personne dont on parle est bien **celle qu'on croit** et **personne d'autre**. Les homonymes, les usurpations, les coïncidences sont des pièges récurrents.

Une identification mature s'appuie sur **plusieurs dimensions** (nom + date de naissance + lieu + parcours + photo + sélecteurs uniques) jusqu'à atteindre un niveau de confiance proportionné à l'enjeu.

## 26.2 Désambiguïsation : le premier réflexe

**Avant** toute investigation approfondie sur une personne, vérifier qu'il n'y a pas confusion.

**Cas typique du piège.** Dans une enquête sur « Pierre Martin, DAF de société X », l'analyste trouve sur LinkedIn six profils nommés Pierre Martin. Investiguer le mauvais détruit l'enquête.

**Méthode.**

- Combiner nom + employeur actuel + secteur.
- Cross-vérifier date d'arrivée à l'employeur (presse, communiqué).
- Photo (LinkedIn, presse).
- Parcours antérieur (cohérence).

## 26.3 Sources de désambiguïsation principales

**Presse.** Communiqués de l'employeur, articles avec photo, mentions sectorielles.

**LinkedIn.** Profil professionnel, parcours, connections.

**Pappers / Companies House.** Dirigeants déclarés officiellement.

**Wikipédia / Wikidata.** Pour personnalités publiques. Wikidata fournit identifiants structurés.

**HATVP.** Pour PEP français (déclarations d'intérêt).

## 26.4 Sélecteurs identifiants

Un **sélecteur identifiant** est une information qui distingue **uniquement** une personne.

**Sélecteurs très forts.**

- SIREN des sociétés où la personne exerce un mandat. Un dirigeant n'a pas de SIREN à ce titre ; seul un entrepreneur individuel en a un.
- Email professionnel confirmé.
- Numéro de téléphone.
- Identifiant officiel (CNI, passeport, fiscal) — rarement publics.

**Sélecteurs forts.**

- Username unique cross-plateformes.
- Photo identifiable.
- Date et lieu de naissance précis.
- Adresse résidentielle exclusive.

**Sélecteurs faibles.**

- Nom seul.
- Année de naissance seule.
- Profession générale (« DAF »).
- Ville seule.

## 26.5 Identité civile vs identité publique

**Identité civile.** Nom à l'état civil, adresse, date et lieu de naissance.

**Identité publique.** Ce que la personne expose sur les sources ouvertes.

Les deux ne coïncident pas toujours :

- Pseudonymes professionnels (artistes, journalistes).
- Changement de nom (mariage, naturalisation).
- Identités antérieures (ex-conjoint, naissance dans autre pays).

L'investigation doit parfois remonter à l'identité antérieure.

## 26.6 People search engines américains (limites RGPD)

**TruePeopleSearch, FastPeopleSearch, Whitepages, BeenVerified.** Bases de données américaines de people search.

**Capacités.**

- Adresses passées et actuelles.
- Numéros de téléphone connus.
- Membres de famille.
- Voisins.

**Limites RGPD.** Ces services agrègent des données personnelles sans base claire en droit européen. Pour une cible américaine, leur usage par un analyste européen exige une base légale documentée et le strict nécessaire. Ils mélangent souvent les homonymes : cotez C3 au mieux.

**Pour une cible européenne.** Ils sont peu utiles et difficiles à justifier. Préférez les registres publics.

## 26.7 Outils français de people search

**Pages Jaunes, Annuaire.** Limités mais utiles pour adresses anciennes.

**Verif.com, Societe.com.** Croisement avec sociétés.

**Actes et avis d'état civil.** Avis de naissance, de mariage et de décès dans la presse régionale (archives en partie payantes).

**Fichier des personnes décédées (INSEE).** Publié en accès libre depuis 2019, il couvre les décès depuis 1970 : nom, prénoms, date et lieu de naissance et de décès. Le service public **matchID** permet de l'interroger. Très utile pour écarter un homonyme ou repérer un prête-nom décédé.

**Geneanet, FamilySearch.** Généalogie. Utile pour cartographie familiale et héritages.

## 26.8 Cohérence des éléments

Une identification mature **fait converger** plusieurs dimensions.

**Convergence forte (identification quasi-certaine).**

- Nom + photo + employeur + parcours cohérent + date naissance + adresse.
- Sources multiples indépendantes confirmant.

**Convergence moyenne.**

- Nom + photo + parcours probable.
- Source unique ou faisceau partiel.

**Convergence faible.**

- Nom + ville.
- Suggère une piste, pas une identification.

## 26.9 Pièges classiques d'identification

**Homonymie.** Deux personnes du même nom dans le même secteur. Désambiguïsation par sélecteurs forts.

**Usurpation.** Un faux profil au nom de la cible. Cohérence interne du faux suffit parfois à tromper si on n'est pas vigilant.

**Vieillissement.** Photo récente vs photo d'archives. Détection des évolutions plausibles.

**Erreur d'attribution.** Confondre la personne réelle avec un mystificateur sur réseaux sociaux.

**Faux profils IA.** Photo générée par IA (Ch.30 et Ch.35).

## 26.10 Cotation finale d'identification

Pour chaque identification, donnez une **cotation Admiralty** à **chaque source**, puis une conclusion en probabilité. La lettre note la fiabilité de la source, le chiffre la crédibilité de l'information. Une identification « A1 » n'existe pas : ce sont ses éléments qui sont cotés.

**Identification établie.** Au moins une source officielle (A1 ou A2) et un second élément indépendant concordant sur deux attributs stables (date de naissance, parcours, photo).

**Identification très probable.** Plusieurs éléments B2 convergents, sans contradiction, mais aucune source officielle.

**Identification possible.** Éléments C3, ou un seul sélecteur commun. À présenter comme piste.

**Identification non retenue.** Éléments D4 à F6, ou contradiction non levée. Ne pas conclure, et ne pas nommer la personne dans le rapport.

> **MIRAGE — Épisode 4 : Identification de personne**
>
> L'analyste vérifie l'identification de Marc Delaunay, DAF de TechnoVert SAS, sujet central du mandat.
>
> **Sources convergentes.**
>
> - **Pappers TechnoVert** : la société et ses mandataires sont confirmés (A1). Delaunay n'y figure pas, et c'est normal : un DAF **salarié** n'est pas mandataire social. L'absence n'est pas une contradiction.
> - **Communiqué TechnoVert** du 12 juin 2019 : annonce de nomination, photo officielle (B1).
> - **LinkedIn Marc Delaunay** : profil correspondant, photo identique au communiqué, parcours cohérent (X-Ponts, cabinets d'audit, DAF industrie depuis 2015, DAF TechnoVert depuis juin 2019) (B2 : la page est authentique, mais son contenu est déclaré par l'intéressé).
> - **Interview vidéo professionnelle 2023** (chaîne YouTube secteur) : voix, image, prénom et nom mentionnés (B1).
> - **Mentions presse économique régionale** : 4 articles entre 2020 et 2024 mentionnant « Marc Delaunay, DAF de TechnoVert » (B1).
>
> **Désambiguïsation.** Plusieurs profils LinkedIn portent ce nom. Le profil cible est isolé par : photo correspondant communiqué + parcours déclaré cohérent avec presse + employeur actuel.
>
> **Sélecteurs forts retenus.**
>
> - Email professionnel : m.delaunay@technovert.fr (fourni par le client, format confirmé).
> - Mandats sociaux trouvés à son nom, avec sa date de naissance (mois et année) : c'est l'attribut qui départage les homonymes.
> - Photo : capturée et hashée.
> - Année de naissance : 1976 (mois et année figurent au registre pour ses mandats), cohérente avec un diplôme obtenu en 1999.
>
> **Conclusion.** Identification **établie** : registre officiel (A1), communiqué et presse (B1), profil déclaré (B2), sans contradiction.
>
> **Sélecteurs disponibles pour pivots ultérieurs.**
>
> - Nom complet : Marc Delaunay.
> - Email pro : marc.delaunay@technovert.fr (à valider).
> - Email perso : à rechercher.
> - Téléphone perso : à rechercher.
> - Username cross-plateformes : à investiguer (pseudonymes possibles).
> - Adresse résidentielle : à rechercher.
> - Famille proche : à investiguer avec déontologie.
>
> Ces sélecteurs seront mobilisés au fil des épisodes suivants.

-----
