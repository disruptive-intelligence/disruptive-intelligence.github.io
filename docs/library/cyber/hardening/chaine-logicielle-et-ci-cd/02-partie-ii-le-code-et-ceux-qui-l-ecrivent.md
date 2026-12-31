---
title: Partie II — Le code et ceux qui l'écrivent
source: Cyber/05 Hardening/Applications/Chaîne logicielle et CI-CD.md
note: Chaîne logicielle et CI-CD
up:
- - Chaîne logicielle et CI-CD
  - index.md
---

## Chapitre 5 — Le poste du développeur

### 5.1 Un poste de confiance déguisé

Le poste d'une développeuse détient en général l'accès au code, au cloud, aux bases de test et parfois à la production. Il exécute toute la journée des programmes venus d'Internet. On lui accorde souvent les droits d'administrateur, et l'on y désactive parfois la protection qui « ralentit la compilation ».

Traité comme un poste de bureau, il est l'un des plus dangereux de l'entreprise.

### 5.2 Ce que cherchent les voleurs

Les programmes malveillants de 2026 visent une liste d'endroits d'une grande constance. Le compte rendu de TanStack énumère les services de secrets et de métadonnées du cloud, les jetons Kubernetes et Vault, le fichier `~/.npmrc`, les jetons GitHub présents dans l'environnement, l'outil en ligne de commande ou le fichier `.git-credentials`, et les clés SSH privées.[^ts5]

On peut transformer cette liste en programme de travail. Pour chaque emplacement, on se demande si le secret pourrait ne pas s'y trouver.

- **Clés SSH** : les générer dans une clé physique, ou exiger une confirmation à chaque usage.
- **Accès au cloud** : passer par une connexion unique à durée courte, jamais par une clé permanente dans un fichier.
- **Jetons de publication** : aucun sur un poste ; c'est la chaîne qui publie.
- **Fichiers `.env`** : remplacés par un coffre qui fournit les valeurs au lancement.

### 5.3 Isoler ce que l'on essaie

L'installation d'un paquet peut exécuter du code avant même que l'on ouvre le projet. On travaille donc dans un conteneur de développement ou une machine virtuelle dépourvus de secrets, au moins pour les projets que l'on découvre. Les éditeurs récents le proposent sans effort particulier.

Les **extensions d'éditeur** méritent la même méfiance que les paquets. Elles s'exécutent avec tous les droits de l'utilisateur, se mettent à jour seules et sont peu contrôlées. Une liste d'extensions autorisées, courte et tenue à jour, élimine l'essentiel du risque.

### 5.4 L'assistant de programmation

Un agent de code lit des fichiers, installe des paquets et lance des commandes. Il hérite des droits du poste. Le 14 juillet 2026, Unit 42 a observé une machine compromise parce que l'ouverture d'un projet dans un assistant avait déclenché le chargement automatique d'un paquet piégé.[^u425] Le chapitre 14 traite ce sujet, ainsi que les paquets imaginaires que les modèles suggèrent parfois.

[^ts5]: TanStack, [*Postmortem: TanStack npm supply-chain compromise*](https://tanstack.com/blog/npm-supply-chain-compromise-postmortem), 11 mai 2026, section *What the malware does*.
[^u425]: Unit 42, [*The npm Threat Landscape*](https://unit42.paloaltonetworks.com/monitoring-npm-supply-chain-attacks/), section sur AsyncAPI.

---


## Chapitre 6 — Le dépôt et ses règles

### 6.1 Qui a écrit cela ?

Dans Git, le nom de l'auteur d'une modification est un champ de texte libre. N'importe qui peut écrire au nom de n'importe qui. L'attaquant de TanStack a signé sa modification du nom d'un assistant d'IA connu, et celui de Trivy a usurpé des développeurs réels.

La **signature** des modifications rétablit un lien avec une clé. Elle se fait avec une clé SSH, une clé GPG ou une identité d'entreprise. Pour qu'elle serve, il faut la rendre obligatoire sur les branches importantes, et comprendre ce qu'elle garantit : que cette clé a signé, et non que la personne était d'accord ni que le code est bon.

### 6.2 Protéger les branches, toutes

La règle de base est connue. La branche principale n'accepte que des modifications relues par quelqu'un d'autre, dont les contrôles automatiques ont réussi. On interdit la réécriture de l'historique, et l'on applique la règle **aux administrateurs aussi**.

L'affaire AsyncAPI montre où elle échoue. En juillet 2026, les dépôts du projet avaient une branche principale bien protégée. Des branches de préversion, nommées `next` et `schema`, ne l'étaient pas, et la chaîne de publication les écoutait aussi. L'attaquant y a poussé son code directement.[^asyncapi]

On retourne donc la question. Au lieu de « quelles branches faut-il protéger ? », on demande : « **quelles branches et quelles étiquettes déclenchent une publication ou un déploiement ?** » Chacune doit être protégée au même niveau. Les étiquettes de version aussi : on interdit de les déplacer ou de les supprimer.

### 6.3 Les fichiers qui commandent

Tous les fichiers n'ont pas le même pouvoir. Une modification du dossier des workflows, du fichier de construction, du Dockerfile ou du fichier de verrouillage des dépendances peut prendre le contrôle de la chaîne. On désigne pour eux des relecteurs obligatoires, par un fichier `CODEOWNERS`.

```text
# .github/CODEOWNERS
/.github/workflows/     @cadence-soins/plateforme
/Dockerfile             @cadence-soins/plateforme
/package-lock.json      @cadence-soins/plateforme
/infra/                 @cadence-soins/plateforme
/.github/CODEOWNERS     @cadence-soins/plateforme
```


La dernière ligne protège le fichier lui-même. Sans elle, on commence par s'ajouter à la liste.

### 6.4 Une relecture honnête

Une relecture ne détecte pas tout, et elle détecte d'autant moins que la modification est longue. Le relecteur d'une mise à jour de dépendances voit quatre mille lignes changées dans un fichier de verrouillage et clique sur « Approuver ». C'est humain. On compense en lui montrant autre chose : la liste des paquets **ajoutés**, l'âge de leur dernière version, ceux qui exécutent un script. Le chapitre 9 fournit de quoi l'extraire.

### 6.5 Les accès au dépôt

Le reste relève de la gestion ordinaire des identités, traitée dans [Gestion des identités et des accès (IAM)](../gestion-des-identites-et-des-acces-iam/index.md) : second facteur résistant à l'hameçonnage pour tous, comptes des anciens fermés, applications tierces recensées. On regarde de près les **applications** connectées au dépôt. Beaucoup ont demandé des droits d'écriture sur tout, pour afficher un badge.

[^asyncapi]: Unit 42, [*The npm Threat Landscape*](https://unit42.paloaltonetworks.com/monitoring-npm-supply-chain-attacks/), section sur AsyncAPI, juillet 2026.

---


## Chapitre 7 — Les secrets dans le code

### 7.1 Une fuite qui ne s'efface pas

Une clé écrite dans un fichier, envoyée au dépôt puis supprimée à la modification suivante est toujours là. L'historique conserve chaque version. Si le dépôt est public, des robots l'ont copiée en quelques minutes. Réécrire l'historique est long, incomplet, et ne change rien aux copies déjà faites.

Une seule réponse fonctionne : **révoquer** la clé, puis en créer une autre. Le nettoyage de l'historique vient après, si l'on y tient.

### 7.2 Trois filets

On place un contrôle à trois moments. Sur le poste, un crochet Git refuse l'envoi si un secret est reconnu. Sur la plateforme, une protection à la réception bloque la poussée. Dans la chaîne, une analyse complète repasse sur tout l'historique, car les formats reconnus évoluent.

```bash
# Avant l'envoi, sur ce qui est prêt à être enregistré
gitleaks git --staged --redact

# Une fois, sur tout l'historique du dépôt
gitleaks git . --redact --report-path rapport.json
```


Aucun outil ne reconnaît un mot de passe sans forme particulière. On ajoute ses propres motifs pour les secrets maison, et l'on préfère, quand on en crée, un préfixe reconnaissable.

### 7.3 Le vrai remède

Un secret qui n'existe pas ne fuit pas. Partout où c'est possible, on remplace la clé permanente par une **identité temporaire**, obtenue au moment de l'usage. Le chapitre 15 explique le mécanisme. Ce qui reste va dans un coffre, avec un propriétaire, une date de renouvellement et une liste de ceux qui s'en servent.

> **Fil rouge, épisode 2**
>
> L'analyse de l'historique de Cadence trouve quarante et un secrets. Trente-trois sont périmés. Sept appartiennent à des environnements de test. Le quarante et unième ouvre le stockage des sauvegardes de production. Il a été déposé en 2021 par un stagiaire, dans un fichier nommé `test2_old.py`, et il fonctionne encore.
>
> Nour le révoque à 11 h 04. À 11 h 09, une tâche nocturne oubliée de tous cesse de fonctionner et envoie un message d'erreur à une adresse qui n'existe plus.

---


## Chapitre 8 — Les personnes qui entretiennent le code des autres

### 8.1 Une économie du don

Une grande partie du logiciel mondial repose sur des bénévoles. XZ était l'œuvre d'une seule personne, qui avait parlé publiquement de sa fatigue. L'attaquant a exploité cette situation avec patience, en offrant de l'aide.

Le risque n'est donc pas seulement technique. Une bibliothèque entretenue par une personne épuisée est un point de fragilité, quelle que soit la qualité de son code. Les entreprises qui en dépendent peuvent y remédier : financer, contribuer, libérer du temps de leurs salariés. C'est une mesure de sécurité, et l'une des moins chères.

### 8.2 Évaluer une dépendance

Avant d'adopter une bibliothèque, on regarde quelques signes, sans en faire un tribunal :

| Question | Pourquoi |
|---|---|
| Combien de personnes peuvent publier ? | Une seule est fragile ; vingt sont difficiles à protéger |
| À quand remonte la dernière version ? | Un projet arrêté ne corrigera rien |
| Comment les failles sont-elles signalées et traitées ? | Révèle le sérieux de l'équipe |
| Le paquet publié correspond-il au dépôt ? | L'écart cachait la porte dérobée de XZ |
| Combien de dépendances entraîne-t-elle ? | On les adopte toutes |
| En a-t-on vraiment besoin ? | Quarante lignes se réécrivent en une heure |

L'outil *OpenSSF Scorecard* automatise une partie de ces vérifications et donne une note. Elle compare des projets entre eux et ne prouve rien.

### 8.3 Quand un inconnu insiste

Si l'on entretient soi-même un projet, quelques signaux invitent à ralentir : des comptes récents qui réclament un nouveau responsable, une pression pour publier vite, un contributeur excellent dont personne n'a jamais entendu la voix, des fichiers binaires ajoutés « pour les tests ». On n'accuse personne. On demande simplement une seconde relecture et l'on n'accorde le droit de publier qu'à des gens que quelqu'un connaît.

---
