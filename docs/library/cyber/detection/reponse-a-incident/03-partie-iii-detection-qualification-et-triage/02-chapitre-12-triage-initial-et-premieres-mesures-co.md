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

Le triage initial est l'évaluation rapide qui transforme une alerte en décision d'action. Les objectifs des 30 premières minutes sont de confirmer le vrai positif (exclure le faux positif, l'erreur de configuration, l'opération de maintenance planifiée), d'identifier les systèmes visiblement impactés (la machine source de l'alerte, les machines contactées, les comptes utilisés), d'évaluer la sévérité initiale (P4 à P1, avec possibilité de réévaluation), et de prendre les premières mesures conservatoires.

Quatre questions suffisent à les atteindre, même avec des réponses approximatives. **Est-ce réel ?** Le plus rapide est souvent d'appeler la personne supposée être derrière le compte. **Quoi ?** On relève la machine source, les machines contactées et les comptes utilisés. **Est-ce encore en cours ?** Un processus vivant, une session ouverte ou des fichiers qui changent sous nos yeux n'appellent pas la même urgence qu'une trace vieille de trois jours. **Quelle gravité provisoire ?** On en choisit une, en sachant qu'on la révisera.

Quand l'alerte vient d'une personne et non d'un outil, la qualité de ce premier échange compte énormément. Elle est souvent gênée, parfois inquiète d'avoir fait une bêtise. Il faut la remercier avant de l'interroger, puis poser des questions simples :

- Que voyez-vous exactement ? Pouvez-vous photographier l'écran ?
- Depuis quand ? Qu'avez-vous fait juste avant ?
- Avez-vous cliqué, ouvert un fichier, saisi un mot de passe, appelé un numéro ?
- D'autres personnes ont-elles la même chose ?
- L'ordinateur est-il toujours allumé et connecté ?

L'appel se termine par une consigne claire : « Laissez l'ordinateur allumé, débranchez le câble réseau, coupez le Wi-Fi, n'y touchez plus. Merci d'avoir appelé. » Quelqu'un qui a été bien reçu rappellera la prochaine fois. Quelqu'un qui s'est fait réprimander attendra le lundi.

La liste à cocher est en Annexe B. Le déroulé des premières heures est au chapitre 41.

## 12.2 Ce que l'on sait et ce que l'on ne sait pas

L'exercice fondamental du triage consiste à lister explicitement les faits confirmés et les inconnues. Cette discipline évite les conclusions prématurées et oriente l'investigation. Format recommandé :

**Ce qu'on sait :** « L'EDR a détecté l'exécution de PsExec sur DC01 à 22h17, depuis le profil du compte svc_deploy. Une modification de GPO visant à désactiver Defender a été tentée. Le compte svc_deploy n'est pas utilisé par les administrateurs ce soir. »

**Ce qu'on ne sait pas :** « Depuis quand l'attaquant est-il dans le réseau. Combien de systèmes sont compromis. Si des données ont été exfiltrées. Si d'autres DC sont touchés. Si l'attaquant est toujours actif en ce moment. »

Une troisième information mérite d'être notée à côté de chaque fait : sa **solidité**. A-t-il été vu dans un journal, rapporté par une personne, ou seulement supposé ? Au bout de quelques heures, les suppositions répétées en réunion finissent par passer pour des faits, et l'on construit tout un plan sur une phrase que quelqu'un avait commencée par « j'imagine que ».

Cette distinction structure le raisonnement et guide les questions d'investigation suivantes : chaque « on ne sait pas » devient une question précise, confiée à quelqu'un, avec une échéance.

## 12.3 Premières mesures conservatoires

À ce stade, l'objectif n'est pas de contenir (c'est trop tôt — on ne connaît pas l'étendue) mais de préserver la capacité d'investigation et de limiter les risques immédiats sans alerter l'attaquant. Les mesures conservatoires incluent l'augmentation du niveau de logging sur les systèmes suspects (activer la journalisation de la ligne de commande des processus si elle ne l'est pas, augmenter la verbosité du logging AD), la capture réseau sur les segments critiques (si un NDR ou une capacité de capture existe), la sauvegarde immédiate des logs disponibles (avant qu'ils ne soient écrasés par la rotation), et la mise en surveillance renforcée des systèmes identifiés (le SOC concentre son attention sur les machines suspectes).

La vérification de l'état des sauvegardes fait partie de ces mesures, à une condition : ne pas s'y connecter avec un compte du domaine. Si l'attaquant guette les identifiants d'administration, ce serait lui offrir le dernier qui lui manque.

L'isolation réseau n'est pas systématiquement la bonne décision à ce stade. Si l'attaquant ne sait pas qu'il est détecté, l'isoler maintenant l'alertera et il pourra activer des mécanismes de destruction (wiper, chiffrement accéléré) ou détruire des preuves. Le dilemme du confinement est traité en détail au Ch.23.

Cette prudence a une limite. Quand la destruction a déjà commencé, il n'y a plus rien à cacher et chaque minute compte. Le choix entre isoler et observer peut se résumer ainsi :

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
