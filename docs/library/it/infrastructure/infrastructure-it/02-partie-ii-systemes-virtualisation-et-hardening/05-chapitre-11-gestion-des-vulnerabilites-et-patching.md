---
title: Chapitre 11 — Gestion des vulnérabilités et patching
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Infrastructure IT.md
note: Infrastructure IT
up:
- - Infrastructure IT
  - ../index.md
- - Partie II — Systèmes, virtualisation et hardening
  - index.md
---

Le cycle de vie d'une vulnérabilité : découverte (chercheur, vendor, attaquant) → attribution CVE (MITRE) → publication d'un advisory (vendor, CERT) → publication d'un patch → déploiement → vérification. La fenêtre entre la publication de l'advisory et le déploiement du patch est la surface d'attaque — les APT exploitent les CVE dans les heures suivant la publication (cf. cours APT Ch.3 — Ivanti, Fortinet, Citrix).

Le scoring : **CVSS** (Common Vulnerability Scoring System — Base score 0-10 + Temporal + Environmental ; les limites : un CVSS 9.8 sur un système isolé sans données sensibles est moins urgent qu'un CVSS 7.5 sur le contrôleur de domaine), **EPSS** (Exploit Prediction Scoring System — probabilité qu'une vulnérabilité soit exploitée dans les 30 prochains jours — plus opérationnel que le CVSS seul), **CISA KEV** (Known Exploited Vulnerabilities — la liste des vulnérabilités activement exploitées in the wild, la priorité absolue indépendamment du CVSS).

Les outils de scan : **Nessus/Tenable** (le plus répandu), **Qualys** (cloud-native), **OpenVAS** (open source). Scan authentifié (avec des credentials — voit les vulnérabilités internes, les patches manquants, les configurations) vs non authentifié (depuis l'extérieur — voit ce qu'un attaquant voit). Le processus de patching : WSUS/SCCM/Intune pour Windows, apt/yum pour Linux, Ansible pour l'automatisation multi-plateforme. SLA par criticité : critique < 48h, élevé < 15 jours, moyen < 30 jours, faible trimestriel. La gestion des assets end-of-life (les Windows Server 2012 de CargoPlex : pas de patch disponible → seules options : isoler, surveiller, et migrer).

## Du rapport de scan à la décision

Le scan de CargoPlex annonce 347 vulnérabilités. Envoyé tel quel à l'équipe système, ce fichier ne produira rien. Lucas pose donc trois questions pour chaque ligne importante. La machine est-elle joignable par quelqu'un de mal placé ? La faille est-elle déjà utilisée dans de vraies attaques ? Que peut-on atteindre ensuite ?

Prenons deux cas. Une faille notée 9,8 touche un serveur de test isolé, éteint la nuit. Une autre, notée 7,5, touche l'équipement VPN visible d'Internet et figure dans la liste des failles exploitées. La seconde passe devant, et de loin. Le score décrit la gravité de la faille en général ; il ne connaît ni votre réseau, ni ce que contient votre serveur.

Lucas regroupe ensuite par action et non par faille. Mettre à jour un seul composant commun en corrige quarante. Retirer un logiciel que personne n'utilise en supprime vingt autres sans aucun correctif. La liste passe de 347 lignes à une douzaine de travaux, ce qu'une équipe peut réellement planifier.

## Les délais ont besoin d'une exception prévue

Une règle comme « critique sous 48 heures » est utile si elle dit aussi à partir de quand on compte, sur quelles machines, et que faire lorsque c'est impossible. Pour une faille déjà exploitée sur un équipement exposé, deux jours sont trop longs. Pour un serveur interne bien isolé, ils peuvent être inutilement courts et faire prendre un risque de panne.

Quand le délai ne peut pas être tenu, l'équipe l'écrit, propose une protection provisoire et demande une décision à la personne qui porte le risque. Ce n'est pas de la paperasse. C'est ce qui sépare un risque choisi d'un risque oublié, et l'histoire du chapitre 31 commence par un correctif disponible depuis trois semaines que personne n'avait explicitement décidé de reporter.

## Corriger, puis vérifier

L'outil de déploiement indique 98 % de réussite. Que sont devenus les 2 % ? Ce sont souvent les machines les plus anciennes, éteintes, hors du domaine ou sans place sur le disque, donc les plus fragiles. Certains correctifs ne prennent effet qu'après un redémarrage que personne n'ose faire. Un nouveau scan authentifié, comparé à l'inventaire, montre ce qui est vraiment corrigé, et surtout ce qui n'est vu par aucun outil.

---
