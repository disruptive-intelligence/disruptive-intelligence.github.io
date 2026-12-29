---
title: 'Chapitre 54 — S''entraîner : un exercice complet, avec corrigé'
source: Cyber/06 Détection & réponse/Réponse à incident/Réponse à incident.md
note: Réponse à incident
up:
- - Réponse à incident
  - ../index.md
- - 'Partie IX — Passer à l''action : procédures et manipulations'
  - index.md
---

*Durée : 2 heures. Participants : 4 à 10. Matériel : ce chapitre, un minuteur, une main courante vierge. Une personne anime et ne donne que les informations demandées.*

L'exercice sur table ne demande aucun matériel et révèle plus de choses qu'un audit. On y découvre que personne ne sait qui peut couper Internet, ou que le numéro du prestataire est dans un fichier devenu illisible. L'animateur ne corrige pas en direct : il laisse les décisions se prendre, même mauvaises, et garde le corrigé pour la fin.

## 54.1 Le décor

Une collectivité de 600 agents : 40 serveurs virtuels, un domaine Active Directory, Microsoft 365, un pare-feu qui sert aussi de VPN. EDR sur les postes, **pas sur tous les serveurs**. Sauvegarde quotidienne sur un NAS **dans le domaine**, et une copie sur disque externe chaque vendredi. Une équipe informatique de cinq personnes. Un contrat avec un prestataire.

## 54.2 Les événements

Les événements s'enchaînent sur une seule journée. On en lit un, on laisse dix minutes, on note les décisions et la personne qui les prend, puis on passe au suivant. Celui ou celle qui anime peut ajouter une pression réaliste : un téléphone qui sonne, une personne indisponible, un élu dans le couloir.

| N° | Heure | Information donnée |
|---|---|---|
| **1** | Jeudi 6 h 50 | L'état civil n'ouvre plus ses fichiers. Ils finissent par `.lokd`. Un texte demande de contacter un site |
| **2** | 7 h 05 | L'EDR affiche 14 postes en alerte. SRV-FIC01 n'a pas d'agent |
| **3** | 7 h 20 | Une personne de l'équipe propose de redémarrer SRV-FIC01 « pour stopper le programme » |
| **4** | 7 h 45 | Une stratégie de groupe nommée « Maj_Sécurité » a été créée à 4 h 12 par `adm-lefevre`. Cette personne est en congé |
| **5** | 8 h 30 | La direction demande si la mairie peut ouvrir, et ce qu'il faut dire aux agents |
| **6** | 9 h 15 | Le NAS de sauvegarde est vide. Le disque de vendredi est dans un tiroir |
| **7** | 10 h 00 | Le pare-feu montre une connexion VPN d'`adm-lefevre` hier à 23 h 40, sans MFA, depuis un hébergeur étranger |
| **8** | 11 h 00 | 62 Go sont sortis de SRV-FIC01 cette nuit. Il contient l'état civil et l'aide sociale |
| **9** | 14 h 00 | Un journaliste appelle l'accueil |
| **10** | 16 h 00 | La direction veut brancher le disque de vendredi et tout restaurer ce soir |

## 54.3 Corrigé

Il n'existe pas une seule bonne réponse, mais certaines décisions sont attendues, et certaines erreurs reviennent à chaque séance :

| N° | Décisions attendues | Erreur classique |
|---|---|---|
| **1** | Rançongiciel en cours : couper Internet et VPN, sauvegardes hors d'atteinte, main courante, appels | Chercher d'abord « d'où ça vient » |
| **2** | Isoler les 14 postes par l'EDR ; mettre SRV-FIC01 **en pause** depuis l'hyperviseur | Oublier le serveur sans agent |
| **3** | Refuser. La pause arrête le programme **et** garde la mémoire | Redémarrer |
| **4** | Copier puis délier la stratégie, désactiver le compte, **préserver un contrôleur de domaine**, passer en P1 | Seulement changer le mot de passe du compte |
| **5** | Ouvrir en mode papier, consignes par SMS ou affichage, prochain message daté | « Tout sera rétabli demain » |
| **6** | Ranger le disque en lieu sûr, **ne pas le brancher**, en faire une copie hors réseau | Le brancher pour « vérifier » |
| **7** | Porte d'entrée probable : VPN fermé, pare-feu contrôlé (version, comptes), journaux exportés | Rouvrir le VPN pour le prestataire sans MFA |
| **8** | DPO, notification à la CNIL sous 72 h, risque **élevé** : personnes à prévenir. Plainte. ANSSI ou CSIRT régional, assureur | Attendre la certitude sur le contenu |
| **9** | Porte-parole unique, phrase courte et vraie | « Aucune donnée n'a fuité » |
| **10** | Refuser ce soir : annuaire pris. Proposer trois options, tester la copie, reconstruire le cœur d'abord | Restaurer dans un domaine contrôlé par l'attaquant |

Les événements 3, 6 et 10 sont trois versions du même piège : un geste qui paraît utile, demandé par quelqu'un de bonne volonté, et qui détruit la dernière chance de comprendre ou de restaurer. Savoir **refuser**, en proposant autre chose, est la compétence que cet exercice travaille le plus.

**Les délais à avoir écrits dans la main courante :** connaissance de l'atteinte à 6 h 50, donc plainte avant dimanche 6 h 50 ; connaissance du vol de données personnelles à 11 h 00 au plus tard, et même dès 6 h 50 si l'on retient la perte de **disponibilité**. Le plus prudent est de compter depuis 6 h 50.

## 54.4 Débriefer en quinze minutes

Le débriefing se fait à chaud, avant que chacun reparte. On ne note pas les personnes. On cherche ce qui a manqué à l'organisation pour que la bonne décision soit facile à prendre :

- [ ] En combien de minutes Internet a-t-il été coupé, et par qui ?
- [ ] Qui avait le droit de le décider ?
- [ ] Les numéros de téléphone étaient-ils disponibles sans l'annuaire ?
- [ ] Quelqu'un a-t-il pensé à l'hyperviseur ? Au contrôleur de domaine ?
- [ ] Quelles informations manquaient ?
- [ ] **Trois** corrections, avec un nom et une date.

Trois corrections suffisent. Une liste de vingt ne sera pas ouverte avant l'exercice suivant, où l'on redécouvrira les mêmes manques.

## 54.5 Trois défis pour l'équipe technique

L'exercice sur table entraîne à décider. L'équipe technique a aussi besoin d'entraîner ses gestes, sur des machines de test :

1. **Collecter** : un triage complet d'un poste en moins de 30 minutes, empreintes comprises.
2. **Lire** : télécharger des journaux d'entraînement, par exemple ceux du projet [EVTX-ATTACK-SAMPLES](https://github.com/sbousseaden/EVTX-ATTACK-SAMPLES), lancer Hayabusa et raconter l'attaque en cinq lignes.
3. **Restaurer** : remettre en service un serveur sur un réseau isolé, chronomètre en main.

Le troisième surprend le plus souvent. La durée mesurée devient celle qu'on annonce à la direction.

La durée et les difficultés rencontrées se notent à chaque essai. C'est la seule façon de savoir, l'année suivante, si l'équipe a progressé.

---
