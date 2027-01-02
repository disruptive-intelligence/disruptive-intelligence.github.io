---
title: Chapitre 45 — Construire le dispositif de protection
source: Cyber/01 CTI & renseignement/Influence & intelligence économique/Intelligence économique — Tome III, Protéger et conquérir.md
note: Intelligence économique — Tome III, Protéger et conquérir
up:
- - Intelligence économique — Tome III, Protéger et conquérir
  - ../index.md
- - 'Partie VII — Protéger : garder ce qui a de la valeur'
  - index.md
---

La **PPI** (politique de protection du patrimoine informationnel) est le document cadre qui organise la protection. Elle couvre quatre domaines : l'information, les personnes, les déplacements, les partenariats. Elle tient en quelques pages, signées par la direction, et les procédures sont en annexe. Une politique de cent pages rassure celui qui l'écrit, pas celui qui doit l'appliquer.

## 45.1 Protéger l'information

Tout part de la **classification**, sur 3 niveaux : C1 public, C2 interne, C3 confidentiel ou stratégique. Trois suffisent ; à cinq, plus personne ne classe. Le **marquage** rend le niveau visible sur chaque document. Il rappelle la règle à celui qui le manipule, et il servira de preuve de « mesure raisonnable » devant le juge (Ch.46).

Le **contrôle d'accès** applique le besoin d'en connaître : chacun voit ce qui est utile à son travail, et rien de plus. Les droits se revoient deux fois par an, car ils s'accumulent au fil des changements de poste sans que personne ne les retire.

Viennent ensuite les protections techniques. La **prévention des fuites** (DLP, *Data Loss Prevention*) surveille la messagerie, le cloud, les supports amovibles, et désormais les outils d'IA. Le **chiffrement** protège les données C3, y compris sur les postes portables, qui se perdent et se volent. Le papier compte aussi : impression par badge, broyeur, bennes fermées.

Il faut enfin **offrir une solution** à chaque interdiction. Si l'outil de traduction ou d'IA autorisé n'existe pas, les équipes en prendront un autre. Bien des fuites ne viennent pas d'une volonté de nuire, mais d'un travail à finir et d'un outil qui manque.

## 45.2 Protéger les personnes, et par elles

La sécurité des personnes suit le parcours du salarié, de son recrutement à son départ. Elle les protège contre les approches, et elle protège l'entreprise à travers eux.

| Moment | À faire |
|---|---|
| **Recrutement** | Vérifier le parcours, dans le respect du droit du travail ; pas d'enquête sur la vie privée |
| **Arrivée** | Sensibilisation, engagement de confidentialité, droits limités au poste |
| **Vie du contrat** | Formation des profils exposés : R&D, direction, commerciaux, voyageurs |
| **Mobilité interne** | Retirer les anciens droits : c'est l'oubli le plus courant |
| **Départ** | Entretien structuré, rappel écrit des obligations, coupure des accès le jour même, examen des copies récentes |

Les deux extrémités du parcours concentrent le risque. À l'arrivée, la sensibilisation à l'IE doit faire partie de l'intégration, au même titre que la visite des locaux : les habitudes se prennent dans les premières semaines. Au départ, l'entretien structuré rappelle les obligations sans accuser. Un salarié qui emporte des fichiers pense souvent emporter son propre travail.

**Deux clauses** sont souvent confondues. La clause de **confidentialité** peut survivre au contrat, à condition de viser des informations précises. La clause de **non-concurrence** n'est valable que si elle est écrite, limitée dans le temps, l'espace et l'activité, nécessaire à la protection de l'entreprise et **payée**. Une clause trop large est nulle, et l'entreprise le découvre le jour où elle en a besoin.

**Stagiaires, intérimaires et prestataires** suivent les mêmes règles, avec des droits plus étroits. Ils sont les plus oubliés des politiques de protection, alors qu'ils traversent parfois davantage de services qu'un salarié.

## 45.3 Protéger les déplacements

**Avant le départ**, il faut d'abord se demander si le voyage, ou l'ordinateur, est nécessaire. Si oui, on emporte un ordinateur et un téléphone dédiés, vierges de données sensibles. Un court point prépare le voyageur : ce qu'il peut dire, ce qu'il tait, et les risques propres au pays.

**Pendant le voyage**, quelques règles suffisent, à condition de ne pas y faire d'exception :

- Le matériel reste **avec soi**. Le coffre de l'hôtel n'est pas une protection.
- Pas de wifi public pour un accès sensible : partage de connexion et VPN.
- Aucune clé USB offerte, aucun chargeur inconnu. Un bloqueur de données USB coûte quelques euros.
- À la frontière : appareils **éteints**, pas seulement verrouillés. Un appareil emporté hors de vue est considéré comme compromis.

**Au retour**, le compte rendu se fait sous 48 heures : rencontres, approches, incidents. Les appareils sont rendus, contrôlés et réinitialisés, et les mots de passe changés depuis un poste sain. Il faut aussi vérifier les **appareils connectés** à ses comptes de messagerie : c'est la trace relevée par la DGSI après un contrôle douanier (29.3). Un accès ouvert à ce moment-là peut rester actif des mois après le voyage.

## 45.4 Protéger les partenariats

Un partenariat oblige à montrer une partie de ce que l'on protège. Tout l'art est de décider laquelle, et à quel moment.

L'**accord de confidentialité** se signe **avant** toute discussion technique, avec un objet précis et une durée. Signé après, il ne couvre pas ce qui a déjà été dit.

La **salle de données** (*data room*) organise la suite : accès nominatif, filigrane, traçabilité, ouverture par étapes. Le plus sensible n'y entre qu'après une offre ferme, ou jamais. Quand l'acheteur est un concurrent, on passe par une **équipe restreinte** (*clean team*) : des tiers lisent les documents et ne transmettent que des synthèses. La précaution est essentielle, car beaucoup de discussions de rachat n'aboutissent pas, et le concurrent repart avec ce qu'il a lu.

Il faut aussi **compartimenter**, c'est-à-dire livrer la pièce, pas le procédé. Il faut enfin **écrire la propriété des résultats** avant le premier essai commun. Tant qu'il n'y a pas de résultat, la question se règle en une heure. Après, elle se règle au tribunal.

## 45.5 Les protections offertes par l'État

L'entreprise n'est pas seule, et les dispositifs publics sont souvent méconnus.

La **PPST et ses zones à régime restrictif (ZRR)** sont le plus puissant. L'entreprise volontaire délimite une zone sensible : laboratoire, calcul, bureau d'études. L'accès y est soumis à autorisation, et l'intrusion devient un **délit** (article 413-7 du Code pénal). Le dispositif est piloté par le SGDSN et reste facultatif ; un rapport de 2025 propose de l'imposer aux entreprises les plus critiques.[^ie-drsd12]

Des **outils pratiques** existent aussi. Le SISSE publie 29 fiches de sécurité économique et l'outil d'autodiagnostic DIAGSECO. La gendarmerie diffuse un guide des atteintes avec des cas concrets.[^ie-outils] La DGSI et la DRSD viennent faire des **conférences de sensibilisation** dans l'entreprise, gratuitement. Un récit porté par un service d'enquête marque plus les esprits qu'un module en ligne.

> **Mesurer autrement.** Le bon indicateur n'est pas le nombre de personnes formées, mais le **nombre d'approches signalées**. Zéro signalement dans une ETI stratégique ne veut pas dire zéro approche.

## 45.6 Par où commencer : quatre-vingt-dix jours

Une entreprise qui n'a rien ne construit pas tout à la fois. Un trimestre suffit pour passer de rien à l'essentiel.

| Période | Ce que l'on fait | Ce que l'on obtient |
|---|---|---|
| **Jours 1 à 15** | Autodiagnostic DIAGSECO, entretien avec cinq responsables | Une photo honnête, et un appui de la direction |
| **Jours 16 à 30** | Liste des dix informations dont la perte ferait le plus mal (chapitre 43) | Une priorité |
| **Jours 31 à 60** | Droits d'accès revus sur ces dix éléments ; procédure de départ ; matériel de voyage | Les trois portes les plus empruntées sont fermées |
| **Jours 61 à 90** | Sensibilisation avec un cas réel ; adresse unique de signalement ; premier contact avec le délégué régional du SISSE | On saura être prévenu, et qui appeler |

Le contact avec le **délégué à l'information stratégique et à la sécurité économiques (DISSE)**, présent dans chaque région, se prend en temps calme. Le jour d'une offre hostile, il est utile de ne pas avoir à se présenter.

[^ie-drsd12]: Assemblée nationale, [rapport d'information n° 1757](https://questions.assemblee-nationale.fr/dyn/docs/RINFANR5L17B1757.raw), juillet 2025.
[^ie-outils]: Ministère de l'Économie, [Assises de la sécurité économique](https://www.entreprises.gouv.fr/espace-presse/assises-de-la-securite-economique-face-la-montee-des-alertes-bercy-renforce-son), 2026 ; Gendarmerie nationale, [Guide des atteintes à la sécurité économique](https://www.gendarmerie.interieur.gouv.fr/content/download/61216/file/Guide_Atteintes_S%C3%A9curit%C3%A9_Economique_Gendarmerie_nationale.pdf), 2026.
