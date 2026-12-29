---
title: Chapitre 12 — Triage initial et premières mesures conservatoires
source: Cyber/06 Détection & réponse/Réponse à incident/Réponse à incident.md
note: Réponse à incident
up:
- - Réponse à incident
  - ../index.md
- - Partie III — Détection, qualification et triage
  - index.md
---

## 12.1 Les 30 premières minutes

Quatre réponses attendues, même approximatives :

1. **Est-ce réel ?** Exclure la maintenance et l'erreur de configuration. Appeler la personne supposée être derrière le compte.
2. **Quoi ?** Machine source, machines contactées, comptes utilisés.
3. **Est-ce encore en cours ?** Processus vivant, session ouverte, fichiers qui changent.
4. **Quelle gravité provisoire ?** P1 à P4, révisable.

**Ce qu'il faut demander à la personne qui signale :**

- Que voyez-vous exactement ? Pouvez-vous photographier l'écran ?
- Depuis quand ? Qu'avez-vous fait juste avant ?
- Avez-vous cliqué, ouvert un fichier, saisi un mot de passe, appelé un numéro ?
- D'autres personnes ont-elles la même chose ?
- L'ordinateur est-il toujours allumé et connecté ?

Terminer par une consigne claire : « Laissez l'ordinateur allumé, débranchez le câble réseau, coupez le Wi-Fi, n'y touchez plus. Merci d'avoir appelé. »

La liste à cocher est en Annexe B. Le déroulé des premières heures est au chapitre 41.

## 12.2 Ce que l'on sait et ce que l'on ne sait pas

Écrire deux colonnes, dès le début :

| Ce qu'on sait | Ce qu'on ne sait pas |
|---|---|
| PsExec exécuté sur DC01 à 22 h 17, compte `svc_deploy` | Depuis quand l'attaquant est là |
| Tentative de désactiver Defender par stratégie de groupe | Combien de machines sont touchées |
| Aucune opération prévue ce soir | Si des données sont sorties |

Chaque « on ne sait pas » devient une question confiée à quelqu'un. Marquer aussi la solidité : **vu dans un journal**, **rapporté par une personne**, ou **supposé**.

## 12.3 Premières mesures conservatoires

**Toujours possibles, sans alerter l'attaquant :**

- exporter les journaux avant leur écrasement, et suspendre leur rotation ;
- augmenter la journalisation sur les systèmes suspects ;
- démarrer une capture réseau si le moyen existe ;
- placer les machines sous surveillance renforcée ;
- vérifier l'état des sauvegardes, sans s'y connecter avec un compte du domaine.

**Isoler tout de suite ou observer ?**

| Situation | Choix |
|---|---|
| Chiffrement ou suppression en cours | **Couper sans attendre** |
| Vol de données en cours | **Couper le canal** |
| Outil d'attaque actif sur un contrôleur de domaine | Décision dans l'heure, avec le responsable |
| Présence ancienne et discrète, sans destruction | Observation courte et encadrée possible |

## 12.4 Fil rouge — BLACKTIDE : le triage

> **🔍 BLACKTIDE — Épisode 12**
>
> 22h30-23h00. Karim confirme : PsExec sur DC01, DC02 et DC03. Modification GPO tentée sur les 3 DC. Exécution d'un binaire inconnu sur DC01 (empreinte inconnue de VirusTotal ; le fichier n'est pas envoyé, il est mis de côté pour le PRIS). Le compte svc_deploy est un compte de service pour le déploiement de logiciel via SCCM — il a des droits élevés mais est rarement utilisé manuellement. L'authentification avec ce compte provient de FS01-Lyon, un serveur de fichiers.
>
> Mesures conservatoires immédiates : augmentation du logging sur les 3 DC (activation de la journalisation de la ligne de commande, Event ID 4688), capture réseau activée sur le segment DMZ et le segment serveurs via le port mirroring du switch core, sauvegarde des Event Logs actuels des 3 DC sur un partage hors domaine (clé USB branchée par l'admin d'astreinte, sous les instructions de Nadia).
>
> Pas d'isolation réseau à ce stade. Nadia veut d'abord comprendre l'étendue avant de décider du périmètre de confinement.

---
