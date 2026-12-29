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

- **Trier d'abord** : une collecte ciblée prend 20 à 30 minutes par machine et répond à la plupart des questions.
- **Copier entièrement ensuite**, seulement les machines qui le méritent : patient zéro, contrôleur de domaine, serveur d'où sont parties les données.
- **Travailler sur des copies**, jamais sur l'original.

## 16.2 Investigation orientée décision

| Question | Décision qui en dépend |
|---|---|
| Ce serveur est-il compromis ? | L'isoler |
| L'attaquant est-il administrateur du domaine ? | Ampleur de l'éviction |
| Des données personnelles sont-elles sorties ? | Notifier la CNIL |
| Depuis quand est-il là ? | Choisir la sauvegarde à restaurer |
| Par où est-il entré ? | Fermer la porte avant de redémarrer |

Une analyse qui ne répond à aucune question en cours peut attendre. Elle n'est pas inutile, elle n'est pas urgente.

## 16.3 Hypothèses et itérativité

Une hypothèse utile dit **ce qu'on devrait trouver** si elle est vraie, et ce qui la ferait tomber :

| Hypothèse | Si vraie, on trouve | Elle tombe si |
|---|---|---|
| Entrée par le VPN du prestataire | Connexion VPN avant le premier événement interne, adresse inhabituelle | Traces internes plus anciennes que la connexion |
| Déploiement par stratégie de groupe | Événement 5136, fichiers récents dans SYSVOL | Aucune modification, machines touchées hors du domaine |

Garder deux hypothèses ouvertes le plus longtemps possible évite de ne chercher que ce qui confirme la première.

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
