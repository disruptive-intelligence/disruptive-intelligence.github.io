---
title: Chapitre 5 — Vrai ou faux positif ?
source: Cyber/06 Détection & réponse/Détection & SOC/Traiter les alertes de sécurité au quotidien.md
note: Traiter les alertes de sécurité au quotidien
up:
- - Traiter les alertes de sécurité au quotidien
  - ../index.md
- - Partie I — Comprendre l'alerte
  - index.md
---

## Quatre verdicts, pas deux

| Verdict | Définition | Exemple | Suite |
|---|---|---|---|
| **Vrai positif** | La menace est réelle | Un trojan est arrivé par mail | Traiter |
| **Vrai positif bénin** | L'outil a raison, mais l'activité est autorisée | Un administrateur lance un scan de ports prévu | Documenter, ajuster |
| **Faux positif** | L'outil se trompe | Une application métier prise pour un trojan | Corriger la détection |
| **Indéterminé** | Les données manquent | Journaux effacés, machine réinstallée | Dire ce qui manque, surveiller |

« Bloqué » n'est pas un verdict. Un trojan bloqué est un **vrai positif** contenu.

## Six questions pour trancher

1. **Le fichier est-il signé ?** Par qui ? L'éditeur correspond-il au nom du programme ?
2. **Est-il à sa place ?** `svchost.exe` ailleurs que dans `C:\Windows\System32` est suspect.
3. **Est-il répandu ?** Présent sur 400 postes depuis deux ans, ou sur un seul depuis ce matin ?
4. **Le contexte colle-t-il ?** Une mise à jour, un déploiement, une intervention sont-ils en cours ?
5. **Que dit la réputation du hash ?** Et de quand date la première analyse ?
6. **L'utilisateur l'explique-t-il ?** Et cette explication se vérifie-t-elle ?

| Indice | Vers le faux positif | Vers le vrai positif |
|---|---|---|
| Signature | Valide, éditeur attendu | Absente, invalide, éditeur sans rapport |
| Emplacement | `C:\Program Files\` | `Temp`, `Public`, `AppData` |
| Prévalence | Nombreux postes, même version | Un seul poste |
| Nom de détection | Générique, une seule machine de l'éditeur réagit | Famille précise, plusieurs éditeurs d'accord |
| Moment | Pendant un déploiement connu | La nuit, le week-end, juste après un mail |
| Parent | Outil de télédistribution, installateur connu | Office, navigateur, script |

!!! warning "Trois pièges"

    - **Signé ne veut pas dire sain.** Des certificats sont volés, et les outils d'accès distant détournés sont parfaitement signés.
    - **Zéro détection sur VirusTotal ne prouve rien** pour un fichier apparu il y a une heure.
    - **« C'est un faux positif, on l'a tous les jours »** : une alerte quotidienne est peut-être un vrai problème que personne n'a corrigé.

## Le doute profite à l'enquête

Quand deux indices se contredisent, garder « indéterminé » et chercher **le** fait qui départage : l'exécution, l'origine, ou l'accord d'un responsable. Un « je ne sais pas » écrit dans le ticket vaut mieux qu'un « faux positif » inventé.

---
