---
title: 'Chapitre 44 — L''enquête en dix minutes : quoi chercher, et où'
source: Cyber/06 Détection & réponse/Détection & SOC/Analyste SOC.md
note: Analyste SOC
up:
- - Analyste SOC
  - ../index.md
- - 'Partie IX — Pratiquer : du premier journal à la première règle'
  - index.md
---

*Une alerte donne une valeur : une adresse, un nom de fichier, un compte. La vraie difficulté du débutant n'est pas de lire cette valeur, c'est de savoir où la chercher ensuite. Ce chapitre sert de carte.*

## 44.1 J'ai ceci, je cherche cela

Le tableau se lit de gauche à droite. On part de ce que l'on a, on choisit ce que l'on veut savoir, et la dernière colonne dit quelle source ouvrir :

| J'ai… | Je cherche… | Où |
|---|---|---|
| **Une adresse interne** | La machine à cette heure | Bail DHCP, DNS, EDR |
| | L'utilisateur | 4624 sur la machine |
| **Une adresse externe** | Qui d'autre l'a contactée | Pare-feu, proxy |
| | Quel programme | Sysmon 3, EDR |
| | À qui elle appartient | Whois, réputation |
| **Un domaine** | Première demande dans le parc | DNS |
| | Date de création | Whois, RDAP |
| | Quel programme | Sysmon 22 |
| **Une empreinte** | Autres machines | EDR, Sysmon 1, 7 |
| | Réputation | VirusTotal, **par l'empreinte** |
| **Un nom de fichier** | Qui l'a créé | Sysmon 11 |
| | A-t-il été exécuté ? | Sysmon 1, 4688, Prefetch |
| **Un compte** | Toutes ses connexions, 7 jours | 4624, 4625, Entra ID, VPN |
| | Ses actions sensibles | 4672, 4720, 4732, audit |
| **Un processus** | Parent et enfants | EDR, Sysmon 1 |
| | Ses connexions et fichiers | Sysmon 3, 11, 22 |
| **Une machine** | Alertes des 30 derniers jours | SIEM, dossiers |
| | Tâches et services récents | 4698, 7045 |
| **Un e-mail** | Autres destinataires | Passerelle |
| | Clics | Proxy, protection des liens |

Prenons un exemple. Le pare-feu signale une adresse externe suspecte. On cherche d'abord **qui d'autre** l'a contactée, dans le pare-feu : une deuxième machine apparaît. On cherche ensuite **quel programme** a établi la connexion, dans l'EDR : `rundll32.exe`. Puis on part de ce processus pour trouver son **parent**, et ainsi de suite. Chaque réponse devient le point de départ de la question suivante.

## 44.2 Les dix minutes

Dix minutes suffisent pour une première décision sur la plupart des alertes. Non pas pour tout comprendre, mais pour savoir s'il faut continuer :

| Minute | Geste | Sortie attendue |
|---|---|---|
| **0 à 1** | Lire toute l'alerte, pas seulement le titre | Quoi, où, quand, qui |
| **1 à 2** | Situer la machine et la personne | Rôle, importance |
| **2 à 3** | Chercher les tickets passés | Déjà vu ? même verdict ? |
| **3 à 6** | Regarder 30 min avant et après | Ce qui a causé, ce qui a suivi |
| **6 à 8** | Chercher ailleurs dans le parc | Une ou plusieurs machines |
| **8 à 9** | Écrire deux explications et le fait qui les sépare | Hypothèse |
| **9 à 10** | Décider : clore, approfondir, contenir, escalader | Verdict provisoire |

Deux étapes sont souvent sacrifiées quand la file est longue. La troisième, chercher les tickets passés, prend une minute et en fait parfois gagner trente : un collègue a peut-être déjà expliqué exactement la même alerte. La cinquième, chercher ailleurs dans le parc, est celle qui distingue un incident isolé d'une intrusion.

Si un signe grave apparaît, **ne pas attendre** la dixième minute.

## 44.3 Trois questions qui tranchent souvent

Quand le doute persiste, trois questions débloquent la situation plus souvent que n'importe quelle requête supplémentaire.

**Est-ce nouveau ?** Une première fois sur cette machine est intéressante, une première fois dans tout le parc l'est beaucoup plus. À l'inverse, une action observée chaque lundi à 9 h depuis deux ans a probablement une explication, qu'il reste à écrire quelque part.

**Est-ce que cela a marché ?** Une attaque bloquée, une attaque tentée, un programme exécuté et une connexion établie ne demandent pas la même réaction. Beaucoup d'alertes décrivent l'intention sans dire le résultat ; c'est à l'analyste de le chercher.

**Qui peut confirmer ?** Un appel de deux minutes vaut parfois vingt requêtes. L'utilisateur, l'administrateur ou le responsable de l'application savent souvent immédiatement si l'action est la leur.

La procédure de tri détaillée est dans [Traiter les alertes de sécurité au quotidien](../../traiter-les-alertes-de-securite-au-quotidien/index.md).

## 44.4 Écrire pendant, pas après

La mémoire est mauvaise, surtout sous pression. On garde donc un bloc de notes ouvert dès la première minute, avec une ligne par étape :

```text
07:46 UTC  Sysmon 1 WKS-PROD-112 : certutil télécharge lib.dll — parent cmd, parent Word
07:49      Proxy : téléchargement OK, 2,4 Mo
07:51      EDR : même empreinte ailleurs ? non
07:53      Pare-feu : même destination ailleurs ? OUI, WKS-IT-045  <<<
```


Le style n'a aucune importance. Ce qui compte, c'est l'heure, la source et le résultat. Les recherches **sans** résultat se notent aussi : elles prouvent ce qui a été vérifié, et évitent qu'un collègue recommence. Au moment de rédiger le ticket, tout est déjà là, et la rédaction prend cinq minutes au lieu d'une demi-heure.

---
