---
title: Chapitre 16 — Principes de l'investigation IR
source: Cyber/06 Détection & réponse/Réponse à incident/Réponse à incident.md
note: Réponse à incident
up:
- - Réponse à incident
  - ../index.md
- - Partie IV — Investigation et analyse
  - index.md
---

## 16.1 Agir vite sans détruire la preuve

La tension fondamentale de l'investigation IR : collecter des évidences (rigueur, temps) tout en fournissant des réponses rapides aux décideurs (vitesse, pragmatisme). La méthode de résolution est le triage : collecte rapide des artefacts critiques d'abord (30 minutes par machine avec KAPE ou Velociraptor), image complète ensuite (si le temps et les ressources le permettent). Le triage répond à la plupart des questions en une fraction du temps ; l'image complète apporte le reste, mais elle immobilise la machine pendant des heures.

On réserve donc l'image complète aux machines qui le méritent : le patient zéro, un contrôleur de domaine, le serveur d'où sont parties les données. Et dans tous les cas, on travaille sur des copies, jamais sur l'original. Une analyse faite directement sur le serveur compromis modifie les dates d'accès, écrase des zones libres, et rend indémêlable ce qui vient de l'attaquant et ce qui vient de l'enquêteur.

## 16.2 Investigation orientée décision

Chaque action d'investigation doit répondre à une question opérationnelle concrète. « Ce serveur est-il compromis ? » → pour décider de l'isoler. « L'attaquant a-t-il les privilèges domain admin ? » → pour décider de l'ampleur du confinement et du reset des comptes. « Des données personnelles ont-elles été exfiltrées ? » → pour décider de la notification CNIL. « Le krbtgt est-il compromis ? » → pour décider si un double reset est nécessaire. Si une action d'investigation ne répond à aucune question décisionnelle en cours, elle est dé-priorisée — ce n'est pas qu'elle est inutile, c'est qu'elle n'est pas urgente.

Une question revient souvent dans ce travail, et elle est moins évidente que les autres : « depuis quand est-il là ? ». Elle décide de la sauvegarde que l'on pourra restaurer. Si l'attaquant est entré il y a cinq semaines, la sauvegarde de la semaine dernière contient ses portes dérobées. De même, « par où est-il entré ? » n'est pas une curiosité d'enquêteur : redémarrer sans avoir fermé cette porte, c'est l'inviter à revenir.

| Question | Décision qui en dépend |
|---|---|
| Ce serveur est-il compromis ? | L'isoler |
| L'attaquant est-il administrateur du domaine ? | Ampleur de l'éviction |
| Des données personnelles sont-elles sorties ? | Notifier la CNIL |
| Depuis quand est-il là ? | Choisir la sauvegarde à restaurer |
| Par où est-il entré ? | Fermer la porte avant de redémarrer |

## 16.3 Hypothèses et itérativité

L'investigateur formule des hypothèses (« le point d'entrée est probablement un phishing sur le sous-traitant RH, car le premier compte compromis est un compte VPN du sous-traitant ») et les teste contre les données. Chaque hypothèse confirmée ouvre de nouvelles pistes. L'investigation n'est pas linéaire — elle est itérative, avec des allers-retours constants entre collecte, analyse, et reformulation des hypothèses.

Une hypothèse n'est utile que si elle dit **ce qu'on devrait trouver** si elle est vraie, et ce qui la ferait tomber. Sans cela, on se contente d'accumuler des indices compatibles, et presque tout est compatible avec presque tout.

| Hypothèse | Si vraie, on trouve | Elle tombe si |
|---|---|---|
| Entrée par le VPN du prestataire | Connexion VPN avant le premier événement interne, adresse inhabituelle | Traces internes plus anciennes que la connexion |
| Déploiement par stratégie de groupe | Événement 5136, fichiers récents dans SYSVOL | Aucune modification, machines touchées hors du domaine |

Garder deux hypothèses ouvertes le plus longtemps possible est la meilleure protection contre ce travers. L'équipe qui a décidé dès la première heure que « c'est le prestataire » ne regardera plus jamais ailleurs.

## 16.4 Fil rouge — BLACKTIDE : les priorités d'investigation

> **🔍 BLACKTIDE — Épisode 16**
>
> Samedi 08h30. Nadia établit les 4 questions prioritaires pour les 12 prochaines heures, chacune assignée à un analyste :
>
> **Q1 (Thomas/PRIS) :** Quel est le patient zéro ? Remonter au point d'entrée initial. → Investigation forensic sur le poste du DRH GestPaie et les logs VPN.
>
> **Q2 (Léa/PRIS) :** Le compte krbtgt est-il compromis ? → Investigation AD, analyse des logs de réplication, vérification des tickets Kerberos.
>
> **Q3 (Karim/SOC) :** Quel est le volume exact de données exfiltrées ? Quelles données ? → Analyse des logs proxy, identification des fichiers accédés avant l'exfiltration.
>
> **Q4 (Fatima/SOC) :** L'attaquant est-il toujours actif dans le réseau ? → Surveillance temps réel des communications C2, monitoring des authentifications suspectes.

---
