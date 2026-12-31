---
title: Partie VII — Détecter et répondre
source: Cyber/05 Hardening/Applications/Chaîne logicielle et CI-CD.md
note: Chaîne logicielle et CI-CD
up:
- - Chaîne logicielle et CI-CD
  - index.md
---

## Chapitre 25 — Ce qu'il faut regarder

### 25.1 Trois sources

Les équipes de surveillance voient bien les postes et les serveurs. Elles voient rarement la chaîne. On leur apporte trois sources.

Le **journal d'audit** du dépôt enregistre les changements de règles, de droits, de secrets et de workflows. Le **journal d'exécution** des workflows dit ce qui a tourné, quand, sur quel code. Le **trafic réseau** des machines de construction montre vers où elles parlent.

### 25.2 Dix signaux

- Une protection de branche est retirée, même pour une minute.
- Un workflow est ajouté ou modifié par quelqu'un qui ne le fait jamais.
- Une étiquette de version existante change de cible.
- Une publication a lieu alors que l'exécution correspondante a **échoué**.
- Une version paraît sans modification correspondante dans le dépôt.
- Une version perd son attestation d'origine.
- Un paquet grossit brusquement. Celui de Red Hat est passé de 200 Ko à 4,3 Mo.[^u25]
- Une machine de construction contacte une adresse jamais vue.
- Un processus lit la mémoire d'un autre sur une machine de construction.
- Un dépôt public inconnu apparaît sous le compte d'un développeur. Les vers y déposent leur butin.

Le quatrième aurait trahi TanStack en une minute. C'est aussi l'un des plus faciles à automatiser : à chaque nouvelle version visible sur le registre, on vérifie qu'une exécution réussie lui correspond.

### 25.3 Les leurres

On dépose dans la chaîne une fausse clé d'accès au cloud, qui n'ouvre rien et déclenche une alerte quand elle est utilisée. Un programme voleur ramasse tout ce qui ressemble à un secret. Il essaiera celui-là, et l'on saura quand et d'où. Peu de mesures offrent un tel rapport entre l'effort et le résultat.

[^u25]: Unit 42, [*The npm Threat Landscape*](https://unit42.paloaltonetworks.com/monitoring-npm-supply-chain-attacks/), section sur les paquets `@redhat-cloud-services`, juin 2026.

---


## Chapitre 26 — « Sommes-nous touchés ? »

Une alerte tombe : telle bibliothèque, versions x et y, piégées entre 19 h 20 et 21 h. Voici l'ordre des gestes.

### 26.1 Les dix premières minutes

On **gèle** : plus aucune construction ni aucun déploiement, le temps de comprendre. Chaque construction supplémentaire peut télécharger le paquet.

On **cherche**, dans quatre endroits : les fichiers de verrouillage de toutes les branches, l'inventaire des versions déployées, le journal du miroir interne, le journal des constructions de la période. Une absence dans le verrou actuel ne suffit pas. Une installation non stricte a pu prendre la version piégée puis passer à la suivante.

```bash
# Le paquet a-t-il figuré dans un verrou, sur n'importe quelle branche ?
git log --all --oneline -S '"node_modules/dates"' -- '**/package-lock.json' package-lock.json

# Est-il installé ici, et par qui a-t-il été demandé ?
npm ls dates --all

# Sur les postes : traces dans le cache local de npm
npm cache ls | grep dates
```


### 26.2 Qui l'a exécuté ?

La question décisive n'est pas « est-il dans notre produit ? » mais « **sur quelles machines s'est-il exécuté ?** ». Un paquet voleur de secrets a pu faire tout son travail sur la machine de construction et n'être jamais livré. On dresse la liste : postes, machines de construction, serveurs.

### 26.3 Renouveler les secrets, dans le bon ordre

Tout ce qui était lisible depuis ces machines est considéré comme volé. On commence par couper la capacité de l'attaquant à **se propager** : jetons de publication, accès aux dépôts. Viennent ensuite les accès au cloud, puis le reste.

Deux pièges ont coûté cher. Le premier est d'oublier un secret. L'intrusion de mars chez l'éditeur de Trivy a été menée avec un accès conservé après un premier incident, incomplètement nettoyé. Le second est de se tromper : chez Cline, l'équipe a supprimé le mauvais jeton, et le bon, volé, est resté valable.[^cl26] On **vérifie** donc chaque révocation, en essayant l'ancien secret.

L'ordre a une dernière raison. Le programme de mai 2026 installait un service qui essayait le jeton GitHub volé toutes les soixante secondes et **effaçait le dossier personnel** de l'utilisateur si ce jeton était révoqué.[^dms] On isole donc la machine et l'on arrête ce qui s'y exécute **avant** de révoquer.

### 26.4 Reconstruire

Les machines touchées sont réinstallées, pas nettoyées. Les caches de la chaîne sont vidés, tous. Les artefacts construits pendant la période sont marqués comme suspects et reconstruits à partir d'un état sain. Puis on rouvre, un projet à la fois.

[^dms]: Unit 42, [*The npm Threat Landscape*](https://unit42.paloaltonetworks.com/monitoring-npm-supply-chain-attacks/), section *The Dead-Man's Switch*.
[^cl26]: Snyk, [*How "Clinejection" turned an AI bot into a supply chain attack*](https://snyk.io/blog/cline-supply-chain-attack-prompt-injection-github-actions), 2026.

---


## Chapitre 27 — Quand c'est vous qui avez été piégé

### 27.1 L'autre côté

Un client, un chercheur ou un inconnu vous écrit : votre dernière version contient quelque chose d'étrange. Dans presque toutes les affaires récentes, l'alerte est venue de l'extérieur. La première mesure consiste donc à avoir une **adresse lisible** et quelqu'un pour la lire un dimanche.

### 27.2 Les gestes

1. **Accuser réception** en quelques minutes. Le chercheur sait des choses que vous ignorez.
2. **Retirer** les versions du registre ou, à défaut, les déclarer obsolètes avec un message explicite. Prévenir l'équipe de sécurité du registre : elle seule peut supprimer les fichiers rapidement.
3. **Couper la source** : suspendre la chaîne de publication, retirer les droits de publier à tous sauf deux personnes.
4. **Dire** publiquement ce que l'on sait, avec les versions exactes et la conduite à tenir. Une information partielle et rapide vaut mieux qu'un communiqué parfait le lendemain.
5. **Chercher l'étendue** : les autres paquets, les autres dépôts, les autres comptes.
6. **Publier une version saine**, au numéro supérieur, pour que les mises à jour automatiques y conduisent.
7. **Raconter**, une fois la crise passée, avec les heures et les erreurs.

L'équipe de TanStack a suivi à peu près ce chemin. Première version retirée 33 minutes après l'alerte, ensemble traité en 77 minutes, compte rendu complet publié. Cette transparence a permis à d'autres de corriger la même faiblesse avant d'être attaqués.

### 27.3 Les obligations

Un fabricant soumis au *Cyber Resilience Act* signale l'incident sur la plateforme européenne sous vingt-quatre heures. Une entité relevant de NIS 2 prévient l'ANSSI. Si des données personnelles ont fui, la CNIL doit être informée sous soixante-douze heures. Le chapitre 9 du cours [Réponse à incident](../../detection/reponse-a-incident/index.md) détaille ces démarches.

> **Fil rouge, épisode 6**
>
> Le 14 juillet, jour férié, une nouvelle alerte : des paquets AsyncAPI. Le téléphone de Nour sonne pendant le défilé. Elle ouvre son ordinateur sur un coin de table, tape une requête sur le miroir interne et obtient une ligne : *aucun téléchargement*. La règle des sept jours a bloqué la version, comme toutes les autres.
>
> Durée de l'enquête : une minute quarante. Elle remet l'ordinateur dans son sac. Son fils n'a pas remarqué qu'elle s'était levée.

---


## Chapitre 28 — S'entraîner et attaquer sa propre chaîne

### 28.1 L'exercice

Un exercice sur table suffit pour commencer. On annonce : « Le paquet `dates`, version 4.0.2, publié hier à 15 heures, vole des secrets. » On lance un chronomètre et l'on pose cinq questions. Qui l'utilise ? Où s'est-il exécuté ? Quels secrets y étaient lisibles ? Qui peut les renouveler, et dans quel ordre ? Que dit-on aux clients ?

La première fois, il faut une demi-journée. La troisième, vingt minutes.

### 28.2 Le test d'intrusion

On fait examiner la chaîne comme on fait examiner une application, avec un accord écrit et un périmètre. On demande au testeur de partir de deux positions : un inconnu qui peut ouvrir une proposition, et un développeur dont le poste est compromis. La question est la même dans les deux cas : *peut-il faire arriver un fichier en production sans que quelqu'un d'autre l'approuve ?*

Un environnement volontairement vulnérable, comme *CI/CD Goat*, permet de s'exercer sans risque. On l'installe sur une machine isolée.

---
