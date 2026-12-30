---
title: 'Chapitre 1 — Introduction : pourquoi la GRC existe'
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/Gouvernance, risques et conformité (GRC).md
note: Gouvernance, risques et conformité (GRC)
up:
- - Gouvernance, risques et conformité (GRC)
  - ../index.md
- - Partie I — Gouvernance de la sécurité
  - index.md
---

## 1.1 Le constat : la technique seule ne suffit pas

On peut avoir les meilleurs firewalls, le SIEM le plus cher et l'EDR le plus avancé, et se faire compromettre par un prestataire que personne n'a audité, par un processus de patching inexistant, par un employé qui clique sur un lien de phishing ou par un espace de stockage cloud laissé public. La technique est nécessaire, elle n'est pas suffisante.

Quand on remonte la chaîne des causes d'un incident coûteux, on tombe rarement sur l'absence d'un produit. On tombe sur une décision que personne n'a prise. Les données n'étaient pas classées, donc personne ne savait lesquelles étaient critiques. Le prestataire disposait d'un accès administrateur que personne ne surveillait, parce que personne n'en était responsable. Le plan de réponse n'existait pas, si bien que le jour J chacun a improvisé. Les accès n'étaient jamais revus, et les comptes fantômes se sont accumulés. Ce sont des défauts de gouvernance, et aucun outil ne les corrige.

Les chiffres vont dans le même sens. Le rapport de Verizon sur les violations de données place en 2026 l'exploitation de vulnérabilités devant le vol d'identifiants comme premier vecteur d'entrée[^c1-dbir]. Or une vulnérabilité exploitée dispose le plus souvent d'un correctif. Ce qui a manqué, c'est un inventaire à jour, un propriétaire désigné, un délai fixé et quelqu'un pour vérifier qu'il est tenu.

Le cours GRC donne le cadre qui permet à la technique d'être efficace. Sans ce cadre, les investissements techniques sont dispersés, les risques sont mal priorisés et les incidents sont gérés dans le chaos.

## 1.2 Les trois piliers

**La gouvernance** répond à la question « qui décide quoi ? ». Elle définit la politique de sécurité (PSSI), les rôles et les responsabilités, les comités, le budget et la stratégie. Sans elle, personne ne sait qui est responsable de quoi, et les décisions sont prises au cas par cas, sans cohérence, par celui qui se trouve là au moment où la question se pose.

**La gestion des risques** répond à la question « qu'est-ce qui peut mal tourner, et par quoi commence-t-on ? ». Elle identifie les menaces, évalue leur vraisemblance et leur impact, puis définit les actions à mener. Sans elle, on investit au hasard : 100 K€ dans un pare-feu applicatif alors que les comptes administrateur n'ont pas d'authentification multifacteur.

**La conformité** répond à la question « quelles règles s'imposent à nous ? ». Elle assure le respect du RGPD, de NIS 2, de PCI DSS, de HDS, de DORA et des autres textes applicables. Sans elle, l'organisation s'expose à des sanctions financières, à des poursuites et à une perte de confiance de ses clients.

Ces trois piliers s'alimentent mutuellement. L'analyse de risques guide le choix des mesures, la conformité impose un plancher sous lequel on ne descend pas, et la gouvernance arbitre les priorités et alloue les ressources. Le schéma ci-dessous montre qu'il s'agit d'une boucle : les incidents, les audits et les contrôles renvoient sans cesse de la matière vers l'analyse de risques et vers la direction.

```mermaid
flowchart TB
    D["Direction<br/>stratégie, budget, arbitrages"] --> G["Gouvernance<br/>PSSI, rôles, comités"]
    G --> R["Risques<br/>analyse, registre, plan de traitement"]
    G --> C["Conformité<br/>RGPD, NIS 2, HDS, contrats"]
    R --> M["Mesures de sécurité"]
    C --> M
    M --> P["Preuves, indicateurs,<br/>audits, incidents"]
    P --> R
    P --> D
```


## 1.3 Risk ≠ Compliance ≠ Security

Ces trois notions sont distinctes et souvent confondues.

La **conformité** est une obligation minimale. Elle vérifie qu'on respecte un référentiel. On peut être déclaré entièrement conforme et se faire pirater le lendemain : si la politique existe mais que personne ne l'applique, la conformité n'est qu'un décor.

La **sécurité** consiste à traiter le risque réel, c'est-à-dire à protéger les actifs contre des menaces concrètes, y compris quand aucun texte ne le demande. Une entreprise peut être correctement protégée et non conforme, par exemple parce qu'elle chiffre et sauvegarde tout sans jamais avoir rédigé son registre des traitements. Elle est solide techniquement et vulnérable juridiquement.

Le **risque**, enfin, appelle une décision de l'entreprise. Accepter un risque est un choix de la direction, documenté et signé. Ce n'est pas un oubli, et ce n'est pas au technicien de le faire à sa place.

La conformité sans sécurité est un leurre. La sécurité sans gouvernance est fragile. Le risque sans décision formelle est de la négligence.

## 1.4 La sécurité vue du COMEX

Le COMEX ne parle pas en CVE ni en indicateurs de compromission. Il parle en risques pour l'activité, en coût, en impact sur le chiffre d'affaires et en obligations réglementaires. Un RSSI qui présente « 47 vulnérabilités critiques » sera écouté poliment puis oublié. Un RSSI qui présente « un risque d'arrêt de production estimé à 2 M€, ramené à un niveau acceptable par 80 K€ d'investissement » obtiendra une décision.

La différence ne tient pas au vocabulaire seulement. Dans le premier cas, on demande à la direction de comprendre un sujet technique et d'en tirer elle-même la conclusion. Dans le second, on lui apporte un choix : ce que l'on risque, ce que coûte la réduction du risque, ce qui restera après, et ce qui se passe si l'on ne fait rien. C'est la forme dans laquelle elle traite déjà les risques financiers, juridiques ou industriels.

Il faut aussi connaître ce que la direction a désormais à perdre. Depuis la transposition de NIS 2, le pilotage de la sécurité numérique et la formation des dirigeants font partie des obligations légales des entités concernées, et la direction d'une entité essentielle défaillante peut se voir interdire temporairement d'exercer ses fonctions (Ch.11). Le langage de l'entreprise est la première compétence du RSSI, et c'est celle que ce cours enseigne.

## 1.5 Les rôles clés

Le **RSSI** (ou CISO) pilote la sécurité de l'information. Son rattachement le plus courant est la DSI ; le plus efficace est la direction générale, ou à défaut une direction des risques. La raison est simple : le RSSI doit pouvoir dire que la DSI prend un risque excessif, ce qui est délicat lorsque le DSI signe son évaluation annuelle. Quand le rattachement à la DSI est inévitable, on compense par un accès direct et régulier au directeur général.

Le **DPO** (délégué à la protection des données) veille au respect du RGPD. Il exerce ses missions en toute indépendance et ne doit pas se trouver en conflit d'intérêts. Un RSSI qui serait aussi DPO contrôlerait des mesures qu'il a lui-même décidées : le cumul est donc à éviter, même dans une petite structure.

Le **Risk Manager** gère les risques de l'entreprise au sens large, dont le cyber n'est qu'une partie. Il apporte ses échelles, son registre et son accès au COMEX ; le RSSI a tout intérêt à s'y raccrocher plutôt qu'à inventer les siens. Le **Compliance Officer** suit la conformité réglementaire de l'entreprise. L'**audit interne** contrôle l'ensemble avec un regard extérieur.

Cette répartition suit un modèle connu sous le nom de **trois lignes de maîtrise**, que l'ANSSI reprend dans sa doctrine d'homologation. La première ligne met en œuvre : la DSI, les équipes projet, les métiers. La deuxième définit les règles, conseille et contrôle : le RSSI, le DPO, la gestion des risques. La troisième vérifie de façon indépendante : l'audit interne ou, pour une homologation, le comité dédié. Le modèle sert surtout à repérer les confusions de rôle, car une même personne ne peut pas décider, exécuter et contrôler sans que le contrôle perde sa valeur.

Dans une ETI comme Néoforma, le RSSI porte souvent plusieurs de ces casquettes. C'est la réalité du terrain, à condition de l'assumer explicitement et de faire contrôler par un tiers ce que l'on a soi-même construit.

## 1.6 Fil rouge — COMPLIANCE : l'état des lieux

> **📊 COMPLIANCE — Épisode 1**
>
> Marine arrive chez Néoforma et consacre ses premiers jours à faire le tour du système d'information. Il n'y a pas de PSSI, pas d'analyse de risques, pas de comité de sécurité. L'antivirus est géré par la DSI entre deux tickets de support. Les sauvegardes se trouvent sur un NAS installé dans la même salle que les serveurs, et personne n'a testé une restauration depuis 18 mois. Les métiers ont souscrit cinq services SaaS sans en parler à l'informatique, dont un qui stocke des données de patients. L'hébergeur du datacenter n'est pas certifié HDS, ce qui constitue une non-conformité immédiate.
>
> Elle rédige une note d'une page au directeur général : « Nous sommes exposés à une sanction de la CNIL, à la perte des clients CHU qui exigent ISO 27001, et à un rançongiciel contre lequel nous n'avons pas de parade. Je demande 400 K€ par an. En face, nous évitons plus de 2 M€ de pertes potentielles et nous conservons nos trois plus gros clients. »

[^c1-dbir]: SecurityWeek, [les chiffres du DBIR 2026](https://www.securityweek.com/verizon-dbir-2026-vulnerability-exploitation-overtakes-credential-theft-as-top-breach-vector/), d'après le *Data Breach Investigations Report* de Verizon.

---
