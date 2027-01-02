---
title: Attaque et détection dans le cloud
source: Cyber/06 Détection & réponse/Détection & SOC/Attaque et détection dans le cloud.md
format: cours
revue: '2027-01-02'
---

*Comprendre comment on s'introduit dans un compte cloud ou un cluster Kubernetes, savoir où cela se voit, écrire les bonnes règles et reprendre la main.*

**Cours complet — 28 chapitres • 8 parties • 6 annexes**

*cloud • AWS • Azure • Entra ID • Google Cloud • Kubernetes • CloudTrail • GuardDuty • détection • réponse à incident*

---

## Avant-propos

À 2 h 14, une clé d'accès oubliée depuis quatre ans se réveille. Elle demande à AWS : « qui suis-je ? » À 2 h 16, elle crée un utilisateur. À 2 h 17, cet utilisateur est administrateur. À 2 h 52, une copie de la base de données est partagée avec un compte inconnu. Aucun programme malveillant n'a été installé. Aucun antivirus n'a rien vu, parce qu'il n'y avait rien à voir. Neuf appels légitimes à une interface légitime ont suffi.

L'attaque d'un environnement cloud ressemble peu à celle d'un réseau classique. L'adversaire ne saute pas de machine en machine : il passe d'une **identité** à une autre. Il n'a pas besoin d'apporter ses outils, puisque la plateforme en fournit d'excellents. Et ses traces se trouvent dans des journaux que beaucoup d'équipes n'ont jamais ouverts.

Ce cours raconte ces attaques du point de vue de ceux qui doivent les voir. Chaque technique est présentée avec ce qui la rend possible, ce qu'elle laisse derrière elle et ce qui la bloque. Kubernetes occupe une partie entière, parce qu'il est devenu le lieu où une faille dans une application se transforme en accès au compte cloud.

On suppose connues les notions de base. [Cloud — briques, flux et rattachement](../../../it/infrastructure/cloud-briques-flux-et-rattachement/index.md) explique les réseaux, les comptes et la responsabilité partagée. [Conteneurs — Docker & Kubernetes](../../../it/conteneurs/conteneurs-docker-kubernetes/index.md) et [Kubernetes](../../../it/conteneurs/kubernetes/index.md) présentent les pods, les nœuds et le plan de contrôle. [Gestion des identités et des accès (IAM)](../../hardening/gestion-des-identites-et-des-acces-iam/index.md) traite des comptes humains.

> **Avertissement.** Les techniques décrites sont documentées publiquement par les fournisseurs, MITRE et les équipes de réponse à incident. Elles servent à détecter et à se protéger. On ne les essaie que dans un compte de laboratoire à soi, avec une alerte de budget. Les programmes Python du cours ont été exécutés sur des données fictives ; les commandes et les requêtes destinées aux plateformes viennent des documentations et n'ont pas été rejouées ici.

## Fil rouge : Opération BRUME

Boussole exploite une plateforme de réservation pour les refuges de montagne. Quarante salariés, sept cents refuges, un site qui tourne sur AWS et un cluster Kubernetes, un annuaire Microsoft Entra ID, quelques traitements chez Google. L'été, trente mille randonneurs s'y connectent chaque jour.

Adèle Kermarec est la première analyste sécurité de l'entreprise. Elle vient d'un centre de surveillance où elle a passé cinq ans à lire des journaux Windows. À son arrivée, en septembre, elle demande où sont les journaux du cloud. On lui répond : « Dans le cloud. »

---

## Sommaire

- [Partie I — Penser comme le cloud](01-partie-i-penser-comme-le-cloud.md)
    - [Chapitre 1 — Trois idées à désapprendre](01-partie-i-penser-comme-le-cloud.md#chapitre-1-trois-idees-a-desapprendre)
    - [Chapitre 2 — Par où l'on entre](01-partie-i-penser-comme-le-cloud.md#chapitre-2-par-ou-lon-entre)
    - [Chapitre 3 — Quatre affaires pour comprendre](01-partie-i-penser-comme-le-cloud.md#chapitre-3-quatre-affaires-pour-comprendre)
    - [Chapitre 4 — La carte des techniques](01-partie-i-penser-comme-le-cloud.md#chapitre-4-la-carte-des-techniques)
- [Partie II — Les identités](02-partie-ii-les-identites.md)
    - [Chapitre 5 — Clés, sessions et jetons](02-partie-ii-les-identites.md#chapitre-5-cles-sessions-et-jetons)
    - [Chapitre 6 — Lire une politique de droits](02-partie-ii-les-identites.md#chapitre-6-lire-une-politique-de-droits)
    - [Chapitre 7 — Les droits qui en cachent d'autres](02-partie-ii-les-identites.md#chapitre-7-les-droits-qui-en-cachent-dautres)
    - [Chapitre 8 — Entra ID, applications et consentements](02-partie-ii-les-identites.md#chapitre-8-entra-id-applications-et-consentements)
- [Partie III — Les techniques, une par une](03-partie-iii-les-techniques-une-par-une.md)
    - [Chapitre 9 — Le service de métadonnées](03-partie-iii-les-techniques-une-par-une.md#chapitre-9-le-service-de-metadonnees)
    - [Chapitre 10 — Le stockage](03-partie-iii-les-techniques-une-par-une.md#chapitre-10-le-stockage)
    - [Chapitre 11 — Machines, fonctions et automatisation](03-partie-iii-les-techniques-une-par-une.md#chapitre-11-machines-fonctions-et-automatisation)
    - [Chapitre 12 — Rester et se cacher](03-partie-iii-les-techniques-une-par-une.md#chapitre-12-rester-et-se-cacher)
- [Partie IV — Kubernetes](04-partie-iv-kubernetes/index.md)
    - [Chapitre 13 — Un cloud dans le cloud](04-partie-iv-kubernetes/01-chapitre-13-un-cloud-dans-le-cloud.md)
    - [Chapitre 14 — Le jeton dans le pod](04-partie-iv-kubernetes/02-chapitre-14-le-jeton-dans-le-pod.md)
    - [Chapitre 15 — Sortir du conteneur](04-partie-iv-kubernetes/03-chapitre-15-sortir-du-conteneur.md)
    - [Chapitre 16 — Le réseau, les secrets, le plan de contrôle](04-partie-iv-kubernetes/04-chapitre-16-le-reseau-les-secrets-le-plan-de-contr.md)
- [Partie V — Les journaux](05-partie-v-les-journaux/index.md)
    - [Chapitre 17 — Ce qui est enregistré, et ce qui ne l'est pas](05-partie-v-les-journaux/01-chapitre-17-ce-qui-est-enregistre-et-ce-qui-ne-l-e.md)
    - [Chapitre 18 — Lire un événement](05-partie-v-les-journaux/02-chapitre-18-lire-un-evenement.md)
    - [Chapitre 19 — Lire l'audit de Kubernetes](05-partie-v-les-journaux/03-chapitre-19-lire-l-audit-de-kubernetes.md)
- [Partie VI — Détecter](06-partie-vi-detecter.md)
    - [Chapitre 20 — Ce que donnent les outils du fournisseur](06-partie-vi-detecter.md#chapitre-20-ce-que-donnent-les-outils-du-fournisseur)
    - [Chapitre 21 — Douze règles à écrire d'abord](06-partie-vi-detecter.md#chapitre-21-douze-regles-a-ecrire-dabord)
    - [Chapitre 22 — Relier les points](06-partie-vi-detecter.md#chapitre-22-relier-les-points)
    - [Chapitre 23 — Les leurres et la chasse](06-partie-vi-detecter.md#chapitre-23-les-leurres-et-la-chasse)
- [Partie VII — Répondre](07-partie-vii-repondre.md)
    - [Chapitre 24 — Contenir sans détruire](07-partie-vii-repondre.md#chapitre-24-contenir-sans-detruire)
    - [Chapitre 25 — Enquêter](07-partie-vii-repondre.md#chapitre-25-enqueter)
    - [Chapitre 26 — Rattraper et reconstruire](07-partie-vii-repondre.md#chapitre-26-rattraper-et-reconstruire)
- [Partie VIII — Le programme](08-partie-viii-le-programme.md)
    - [Chapitre 27 — Les garde-fous qui changent tout](08-partie-viii-le-programme.md#chapitre-27-les-garde-fous-qui-changent-tout)
    - [Chapitre 28 — Une feuille de route](08-partie-viii-le-programme.md#chapitre-28-une-feuille-de-route)
- [Annexes](09-annexes.md)
    - [Annexe A — Auto-évaluation en vingt questions](09-annexes.md#annexe-a-auto-evaluation-en-vingt-questions)
    - [Annexe B — Fiche réflexe : une clé cloud a fuité](09-annexes.md#annexe-b-fiche-reflexe-une-cle-cloud-a-fuite)
    - [Annexe C — Atelier : un cluster d'essai](09-annexes.md#annexe-c-atelier-un-cluster-dessai)
    - [Annexe D — Exercices et corrigés](09-annexes.md#annexe-d-exercices-et-corriges)
    - [Annexe E — Glossaire](09-annexes.md#annexe-e-glossaire)
    - [Annexe F — Pour aller plus loin](09-annexes.md#annexe-f-pour-aller-plus-loin)
