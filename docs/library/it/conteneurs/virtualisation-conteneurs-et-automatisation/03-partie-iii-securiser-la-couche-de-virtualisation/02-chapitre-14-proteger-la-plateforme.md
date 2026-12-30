---
title: Chapitre 14 — Protéger la plateforme
source: IT/08 Conteneurs & automatisation/Virtualisation/Virtualisation, conteneurs et automatisation.md
note: Virtualisation, conteneurs et automatisation
up:
- - Virtualisation, conteneurs et automatisation
  - ../index.md
- - Partie III — Sécuriser la couche de virtualisation
  - index.md
---

## 14.1 Isoler l'administration

La première mesure est aussi la plus efficace. L'interface d'administration des hôtes et le serveur de gestion se trouvent sur un réseau à part, joignable seulement depuis des postes d'administration dédiés. L'ANSSI demande une interface réseau dédiée à l'administration de chaque hyperviseur, jamais accessible depuis la production ni depuis Internet[^c14-anssi]. Les cartes de gestion à distance, les baies de stockage et la console de sauvegarde suivent la même règle.

Ce cloisonnement ne coûte presque rien au moment de la construction. Il coûte cher après, et c'est pourquoi il faut l'exiger dès le premier schéma.

## 14.2 Séparer les comptes

Relier la console de virtualisation à l'annuaire de l'entreprise est commode : une seule identité, un seul mot de passe. C'est aussi ce qui transforme la compromission de l'annuaire en perte totale. Les comptes d'administration de la plateforme gagnent donc à être *indépendants* de l'annuaire de production, nominatifs et protégés par une authentification multifacteur résistante à l'hameçonnage.

On garde un **compte de secours** local, au mot de passe long, conservé sous enveloppe, et dont chaque utilisation déclenche une alerte.

On découpe ensuite les droits. Celui qui redémarre des machines n'a pas besoin de copier leurs disques. Les droits sensibles, à surveiller en priorité, sont ceux qui permettent d'exporter ou de cloner une VM, d'ouvrir sa console, de monter un disque et de supprimer.

## 14.3 Durcir les hôtes

L'ANSSI a publié un guide consacré aux infrastructures VMware[^c14-vmware]. Ses principes valent pour les autres plateformes :

- désactiver SSH et l'accès direct au shell, et ne les ouvrir que le temps d'une intervention ;
- interdire l'administration directe des hôtes, en passant toujours par le serveur de gestion, ce que VMware nomme le mode *lockdown* ;
- activer le démarrage sécurisé, et n'autoriser que les programmes signés et installés normalement ;
- supprimer les services inutiles et remplacer les certificats par défaut ;
- envoyer les journaux vers un serveur *extérieur* à la plateforme.

Sur un hôte Proxmox ou Hyper-V, on durcit aussi le Linux ou le Windows sous-jacent, et l'on s'interdit d'y installer autre chose. Un hyperviseur n'est pas un serveur de fichiers, et l'on n'y navigue pas sur le web.

## 14.4 Corriger vite, sans interrompre

Une faille critique d'hyperviseur se corrige en jours. Le cluster rend cela possible : on vide un hôte, on le met à jour, on le remet en service, puis on passe au suivant. Le serveur de gestion, quant à lui, peut redémarrer en pleine journée ; les VM continuent de tourner sans lui. Beaucoup d'équipes l'ignorent et attendent inutilement la nuit.

Le cours [Vulnerability management & intelligence](../../../../cyber/vulnerabilites/vulnerability-management-intelligence/index.md) explique comment fixer ces priorités.

## 14.5 Protéger les machines elles-mêmes

Chiffrer les disques virtuels empêche de lire une copie volée. La clé doit alors se trouver ailleurs que sur la plateforme, dans un serveur dédié. Un **TPM virtuel** permet d'activer BitLocker et le démarrage sécurisé dans l'invité.

Pour les charges les plus sensibles, l'**informatique confidentielle** va plus loin. Avec SEV-SNP chez AMD ou TDX chez Intel, la mémoire de la VM est chiffrée par le processeur, et l'hyperviseur lui-même ne peut pas la lire. Cette technique intéresse surtout ceux qui confient leurs données à un tiers, et nous la retrouverons dans le cours consacré au cloud.

## 14.6 Ne pas mélanger les mondes

Faut-il réunir sur un même hôte un serveur exposé à Internet et un contrôleur de domaine ? L'ANSSI recommande de regrouper des machines de sensibilité *homogène*. La cloison logique est solide, mais elle n'a pas la même force que deux machines distinctes.

En pratique, une organisation moyenne sépare au moins deux ensembles : un petit cluster pour le cœur de confiance, avec l'annuaire, l'administration et la sauvegarde, et un autre pour tout le reste. HELIOMED a franchi ce pas après son incident, avec deux serveurs modestes et un témoin.

> **À retenir.** Réseau d'administration à part, comptes à part, sauvegardes à part. Ces trois séparations valent plus que tous les réglages fins.

[^c14-anssi]: ANSSI, *Les essentiels : virtualisation*. https://messervices.cyber.gouv.fr/documents-guides/anssi_essentiels_virtualisation_v1.0.pdf
[^c14-vmware]: ANSSI, *Fondamentaux : sécurisation d'une infrastructure VMware*, avril 2024. https://messervices.cyber.gouv.fr/documents-guides/anssi-fondamentaux-securisation_infrastructure_vmware_v1-0.pdf
