---
title: Chapitre 10 — Principes de l'investigation SOC
source: Cyber/06 Détection & réponse/Détection & SOC/Analyste SOC.md
note: Analyste SOC
up:
- - Analyste SOC
  - ../index.md
- - 'Partie III — Investigation : méthodes par domaine'
  - index.md
---

## 10.1 Ce que signifie investiguer

Investiguer en SOC ne signifie pas « remplir un ticket ». Cela signifie comprendre ce qui s'est passé, avec quelle certitude, et quoi faire. L'investigation est un raisonnement structuré : l'analyste observe des faits (dans les logs), formule des hypothèses (ce qui pourrait s'être passé), les teste (en cherchant les données qui confirment ou contredisent), et conclut (avec un niveau de confiance explicite et des actions recommandées).

L'étape la plus négligée est celle du milieu. Dès qu'une première explication paraît bonne, on a tendance à ne chercher que ce qui la confirme. Il faut donc se forcer à en écrire **au moins deux**, dont une innocente, puis se demander pour chacune : « qu'est-ce que je devrais voir si c'était vrai ? qu'est-ce que je ne devrais surtout pas voir ? ». Une seule observation qui contredit une hypothèse vaut mieux que dix qui la confirment.

Prenons une connexion de nuit sur un serveur. Première hypothèse : un attaquant a volé le compte. Seconde : une intervention planifiée. Si la seconde est vraie, il existe une demande de changement, la machine source est un poste d'administration connu, et la personne répond au téléphone. Trois vérifications de deux minutes, et l'affaire est tranchée dans un sens ou dans l'autre.

Écrire l'hypothèse **avant** de lancer la requête évite aussi de se perdre dans les données. Sans question précise, on fait défiler des lignes en espérant que l'une d'elles paraisse étrange, et au bout d'une heure, elles le paraissent toutes.

## 10.2 Qualification des alertes : la taxonomie opérationnelle

Chaque alerte reçue par le SOC doit être classifiée. Cette classification est une compétence centrale du métier.

**True Positive (VP) :** l'alerte détecte une menace réelle. Action : investigation approfondie, confinement, escalade si nécessaire. Exemple : l'alerte « certutil lancé par Office » sur WKS-PROD-112 est un VP — un document malveillant a effectivement exécuté un téléchargement.

**False Positive (FP) :** l'alerte se déclenche sans menace réelle — la logique de détection a matché sur une activité légitime. Action : documenter le FP, évaluer si la règle doit être tunée, clôturer le ticket. Exemple : une règle qui cherche le mot « mimikatz » se déclenche parce qu'un analyste a tapé ce mot dans un moteur de recherche. Aucun outil n'a été exécuté : c'est la règle qu'il faut corriger.

**Benign True Positive (BTP) :** l'alerte est techniquement correcte (la détection a bien vu ce qu'elle devait voir) mais l'action est légitime. Ce n'est PAS un faux positif — la règle fonctionne correctement. Action : documenter comme BTP (pas comme FP — la distinction est importante pour les métriques), évaluer si une exception est justifiée. Exemple : l'alerte « PsExec remote service creation » se déclenche quand un admin IT utilise PsExec pour un déploiement planifié — la détection est correcte (PsExec a bien été utilisé), mais l'usage est légitime.

**Indéterminé (*inconclusive*) :** l'analyste ne peut pas déterminer si l'alerte est un VP ou un FP avec les données disponibles. Action : enrichir (chercher des données supplémentaires), escalader si le risque est élevé et le doute persiste. Ne JAMAIS clôturer un ticket en « indéterminé » sans avoir documenté ce qui a été vérifié et pourquoi la conclusion est impossible.

La distinction entre faux positif et vrai positif bénin paraît subtile, mais elle commande la suite : le premier demande une **correction** de la règle, le second une **exception**. Les confondre conduit à abîmer une bonne règle pour faire taire un administrateur.

Enfin, « bloqué » n'est pas un verdict. L'antivirus a arrêté le fichier, très bien ; il reste à savoir **comment** ce fichier est arrivé jusque-là, et s'il est arrivé aussi chez quelqu'un d'autre.

| Verdict | Sens | Exemple | Suite |
|---|---|---|---|
| **Vrai positif (VP)** | La menace est réelle | Document piégé qui télécharge un programme | Enquêter, contenir, escalader |
| **Vrai positif bénin (BTP)** | La règle a vu juste, l'action est légitime | PsExec lancé par un administrateur, opération prévue | Clore, exception étroite si cela revient |
| **Faux positif (FP)** | La règle s'est trompée | Une chaîne de texte ressemble à une attaque | Corriger la règle |
| **Indéterminé** | Les données manquent | Poste éteint, journal absent | Dire ce qui manque, faire relire |

## 10.3 Qualification de sévérité et critères d'escalade

La sévérité d'un incident confirmé combine la **criticité technique** (quel type de menace — phishing simple vs mouvement latéral vs ransomware) et la **criticité de l'asset** (un poste utilisateur standard vs un DC vs un serveur SCADA OIV).

| Sévérité | Critères | Exemples | Réponse |
|---|---|---|---|
| **Critique** | Actif critique compromis, mouvement latéral actif, chiffrement, données sensibles | Contrôleur de domaine touché, accès industriel non autorisé | Escalade et confinement immédiats |
| **Haute** | Poste compromis, malware exécuté, C2 actif | Logiciel espion actif, extraction d'identifiants | Enquête prioritaire, confinement rapide |
| **Moyenne** | Suspect non confirmé, tentative bloquée | Lien cliqué sans saisie, balayage interne | Enquête dans les heures qui suivent |
| **Basse** | Écart mineur | Usage non conforme | Traitement courant |

Ces critères s'appliquent dans les deux sens. Un simple cheval de Troie sur le poste d'un administrateur de domaine est plus grave qu'une attaque élaborée sur une machine de test isolée. Et une gravité se **révise** : l'incident classé « haute » à 9 h devient « critique » à 10 h quand on découvre une deuxième machine. Le dire tout de suite fait partie du travail ; personne ne reproche une réévaluation, on reproche un silence.

**Escalader sans attendre** dans ces cas :

- compte privilégié compromis ;
- mouvement latéral confirmé ;
- données sensibles consultées ou sorties ;
- signes avant un chiffrement : clichés supprimés, sauvegardes visées, antivirus arrêté ;
- actif critique, ou étendue inconnue avec un risque élevé.

Dans ces cas, on n'attend pas d'avoir tout compris pour prévenir. Une escalade précoce avec trois faits solides et deux inconnues vaut mieux qu'un rapport complet livré trois heures trop tard.

## 10.4 Le pivoting

Le pivoting est la technique qui permet de naviguer entre les entités pour reconstruire l'histoire. À partir d'une IP source dans une alerte firewall, l'analyste pivote vers le hostname (CMDB/DNS/DHCP), puis vers l'utilisateur connecté (logs d'authentification), puis vers l'activité de cet utilisateur (tous ses logs), puis vers les processus exécutés (EDR/Sysmon), puis vers les connexions réseau de ces processus (Sysmon Event 3, firewall), puis vers les fichiers créés (Sysmon Event 11), etc. Chaque pivot ouvre une nouvelle dimension de l'investigation.

```mermaid
flowchart LR
    A[Adresse IP] --> B[Machine<br/>bail DHCP, DNS]
    B --> C[Utilisateur<br/>4624]
    C --> D[Processus<br/>Sysmon 1, EDR]
    D --> E[Connexions<br/>Sysmon 3, proxy]
    D --> F[Fichiers<br/>Sysmon 11]
    E --> G[Autres machines<br/>vers la même adresse]
    F --> H[Même empreinte<br/>ailleurs dans le parc]
```


Les deux derniers pivots du schéma répondent à la question la plus importante de toute enquête : **qui d'autre ?** Un poste nettoyé pendant que trois autres restent compromis n'a rien résolu ; l'attaquant revient le lendemain, et il sait désormais qu'on le cherche.

Deux habitudes évitent de s'égarer. La première est de noter chaque pivot, parce qu'au bout de dix requêtes personne ne se souvient du chemin parcouru. La seconde est de s'arrêter quand un pivot n'apporte plus rien de neuf. Le tableau complet des pivots est au chapitre 44.

---
