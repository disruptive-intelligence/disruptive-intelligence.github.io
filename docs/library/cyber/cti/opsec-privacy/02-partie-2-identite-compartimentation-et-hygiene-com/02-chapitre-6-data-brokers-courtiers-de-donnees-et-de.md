---
title: Chapitre 6 — Data brokers, courtiers de données et désinscription effective
source: Cyber/01 CTI & renseignement/OPSEC/OPSEC & privacy.md
note: OPSEC & privacy
up:
- - OPSEC & privacy
  - ../index.md
- - Partie 2 — Identité, compartimentation et hygiène comportementale
  - index.md
---

## 6.1 Anatomie du marché

Les data brokers compilent, à partir de sources légales (registres publics, programmes de fidélité, applications mobiles vendant leurs données, fuites achetées, données dérivées des plateformes), des profils détaillés revendus à des annonceurs, des assureurs, des banques, et — point critique — à des forces de l’ordre via achat plutôt que mandat judiciaire (cas documenté aux États-Unis : ICE achète à des courtiers ce qu’ils ne pourraient obtenir sans mandat).

Aux États-Unis, l’industrie est florissante (Acxiom, LexisNexis, Spokeo, BeenVerified, Whitepages, Intelius, ID Analytics, etc.). En Europe, le RGPD limite — sans empêcher — la pratique. En France, des courtiers existent (Société.com, Pages Jaunes Pro, Easyfichiers, etc.) sur des bases plus limitées.

## 6.2 Cas français et européens

En France et en Europe, les sources principales de profilage sont :

- Le registre du commerce et des sociétés, le registre national des entreprises (INPI) et le BODACC : dirigeants, adresses, dates, actes déposés. **Depuis le décret n° 2025-840 du 22 août 2025**, un dirigeant ou un associé en fonction peut faire masquer son adresse personnelle[^rcs]. C’est **sur demande**, par le guichet unique, et il faut aussi fournir une version masquée des anciens actes.
- Les sites qui recopient ces registres (Pappers, Societe.com…) : ils gardent l’ancienne version, à faire corriger séparément.
- L’annuaire des entreprises et la base SIRENE : un entrepreneur individuel peut s’opposer à la diffusion de ses données auprès de l’INSEE.
- Les annuaires (Pages Jaunes, Pages Blanches ; désinscription possible, à demander aussi à l’opérateur).
- Les listes électorales : consultables par les électeurs, qui s’engagent à ne pas en faire un usage commercial.
- Les bases de fuites françaises revendues ou partagées sur Telegram, souvent recoupées entre elles.
- Les anciens annuaires d’écoles, résultats d’examens, clubs et associations.

Le RGPD permet d’invoquer le droit à l’effacement (article 17) et le droit d’opposition (article 21). Ces droits sont opposables à tout responsable de traitement basé en UE ou ciblant des résidents UE. L’effacement a des exceptions (obligation légale, registres publics) ; l’opposition à la **prospection commerciale**, elle, est un droit absolu : aucune justification à donner.

## 6.3 Désinscription manuelle vs services payants

Les services type DeleteMe (US), Optery, Incogni, Privacy Bee automatisent la désinscription auprès de centaines de courtiers. Avantages : gain de temps. Limites : couverture incomplète (surtout courtiers européens), efficacité partielle (certains courtiers réinscrivent), modèle économique qui suppose une renouvellement (les courtiers re-collectent en continu), confiance à accorder au service lui-même (qui reçoit en bonus une liste de tes données). Les tests indépendants publiés aux États-Unis concluent que ces services font rarement mieux qu’une demande faite à la main. Si tu résides en Californie, le portail public **DROP** permet depuis 2026 d’adresser une seule demande de suppression à tous les courtiers enregistrés.

La désinscription manuelle reste l’option maximaliste : long, fastidieux, mais traçable. Pour la France, deux types de courriers utiles :

- **Demande d’effacement** (article 17 du RGPD), adressée au DPO du courtier. N’envoie **pas** de pièce d’identité d’emblée : l’organisme ne peut réclamer une preuve que s’il a un doute raisonnable sur ton identité (article 12). S’il insiste, envoie une copie barrée, en noir et blanc, avec la photo et le numéro masqués.
- **Opposition à la prospection** (article 21, paragraphes 2 et 3) : aucun motif à fournir, l’organisme doit arrêter. Pour les autres traitements, il faut invoquer sa situation particulière.
- Ajoute une **demande d’accès** (article 15) : elle oblige à dire **d’où viennent** les données, ce qui te mène au courtier précédent.

En cas de refus ou de non-réponse sous un mois : réclamation à la CNIL.

## 6.4 Le piège : la désinscription qui re-confirme

Certains courtiers exigent, pour te désinscrire, que tu confirmes ton identité et tes données déjà détenues. Cela peut paradoxalement *enrichir* leur base si tu fournis des données qu’ils n’avaient pas. Règle : fournis le strict minimum exigé légalement, et conserve une copie de tes envois.

Autre piège : la désinscription via un courtier *re-confirme* qu’un humain réel se cache derrière ce profil. Pour certains courtiers, c’est plus précieux que la donnée brute.

## 6.5 Maintenance : le ré-empilage et la routine semestrielle

Les courtiers ré-acquièrent constamment de nouvelles données (achats de bases, agrégation depuis applications). Une désinscription n’est pas définitive. Il faut prévoir un cycle semestriel ou annuel :

1. Recherche de soi sur les principaux courtiers.
1. Identification des nouveaux apparitions.
1. Réémission des demandes RGPD.
1. Suivi des réponses.

C’est un travail à organiser, à dater, à documenter. Sans cette routine, tout reflue en six mois.

## 6.6 Limite réelle

Tu ne nettoieras jamais à 100 %. Certaines bases ne sont pas indexables, certaines fuites sont irrécupérables (une fois sur Telegram, une donnée y reste), certaines juridictions n’appliquent pas le RGPD. La désinscription est *complémentaire* à la compartimentation, pas un substitut. Pour les nouveaux comptes, tu créeras une nouvelle empreinte ; à toi de l’architecturer mieux.

[^rcs]: Infogreffe, [Occultation de l’adresse du dirigeant au RCS](https://www.infogreffe.fr/occultation-de-l-adresse-du-dirigeant-au-RCS).

-----
