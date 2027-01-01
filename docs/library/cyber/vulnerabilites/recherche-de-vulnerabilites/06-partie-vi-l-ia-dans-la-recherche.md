---
title: Partie VI — L'IA dans la recherche
source: Cyber/07 Vulnérabilités & MCS/Connaître & prioriser/Recherche de vulnérabilités.md
note: Recherche de vulnérabilités
up:
- - Recherche de vulnérabilités
  - index.md
---

## Chapitre 16 — Ce qui a changé

### 16.1 Quelques repères

| Date | Fait |
|---|---|
| Novembre 2024 | Google annonce 26 failles trouvées grâce à des points d'entrée écrits par un modèle, dont une dans OpenSSL (CVE-2024-9143)[^g24] |
| Août 2025 | Finale du concours AIxCC de la DARPA : des systèmes autonomes trouvent 54 failles artificielles réparties sur 63 épreuves, en corrigent 43 et découvrent 18 failles **réelles**, pour environ 152 dollars par tâche[^darpa] |
| Janvier 2026 | curl met fin à ses primes, submergé par des rapports sans valeur[^curl] |
| 2026 | Le programme « Patch the Planet » associe des modèles et des ingénieurs sur 19 projets libres : centaines de problèmes identifiés, dizaines de correctifs intégrés[^ptp] |
| Décembre 2026 | OpenSSH publie une version consacrée en grande partie à des défauts signalés avec l'aide de l'IA[^ossh] |

Les deux histoires sont vraies en même temps. La même technologie produit des découvertes que des années de tests n'avaient pas faites, et des montagnes de rapports inventés. La différence tient à une chose : la **vérification** avant l'envoi.

### 16.2 Pourquoi cela fonctionne

Un modèle lit du code comme un auditeur pressé et infatigable. Il reconnaît des motifs, comprend les commentaires et les intentions, propose des hypothèses. Il ne sait pas toujours quand il se trompe.

Associé à des outils qui **exécutent**, il devient utile. Le modèle suppose, l'outil tranche. Le fuzzer trouve l'entrée, l'assainisseur confirme la faute, le test vérifie la correction. Les systèmes finalistes du concours combinaient tous ces éléments.

[^g24]: Google, [*Leveling Up Fuzzing: Finding more vulnerabilities with AI*](https://security.googleblog.com/2024/11/leveling-up-fuzzing-finding-more.html), novembre 2024.
[^darpa]: DARPA, [*AIxCC results*](https://www.darpa.mil/news/2025/aixcc-results), août 2025 ; analyse dans [*SoK: DARPA's AI Cyber Challenge*](https://arxiv.org/abs/2602.07666), 2026.
[^curl]: Daniel Stenberg, [*The end of the curl bug-bounty*](https://daniel.haxx.se/blog/2026/01/26/the-end-of-the-curl-bug-bounty/), janvier 2026.
[^ptp]: OpenAI, [*Patch the Planet*](https://openai.com/index/patch-the-planet/), 2026. Chiffres donnés par l'entreprise.
[^ossh]: OpenSSH, [notes de la version 10.7](https://www.openssh.com/txt/release-10.7), 28 décembre 2026.

---


## Chapitre 17 — Construire une chaîne qui vérifie

### 17.1 Cinq rôles

```mermaid
flowchart TB
    A["Cartographier<br/>entrées, frontières"] --> B["Proposer<br/>des hypothèses"]
    B --> C["Prouver<br/>entrée, trace, test"]
    C -->|échec| B
    C --> D["Dédoublonner<br/>et juger la gravité"]
    D --> E["Relecture humaine"]
    E --> F["Correctif et test"]
```


La troisième étape est celle qui compte. Un résultat qui n'a pas été **reproduit** reste une hypothèse, aussi bien écrit soit-il. On exige une entrée qui déclenche la faute, une trace, et la version exacte du logiciel.

### 17.2 Les pièges

- **La faute hors d'atteinte** : elle existe, et aucune donnée extérieure n'y mène.
- **Le faux appelant** : la preuve utilise la fonction d'une manière que le programme n'emploie pas.
- **La gravité gonflée** : tout devient « critique ».
- **Le correctif complaisant** : il fait taire le test sans traiter la cause, ou supprime la fonction gênante.
- **Le doublon** : la faille est connue, parfois déjà corrigée dans la version suivante.

Pour juger un correctif, on vérifie dans les deux sens. Le test doit **échouer** sans la correction et **réussir** avec. Le reste des tests doit continuer de passer.

### 17.3 L'agent est lui-même une cible

Un agent qui lit du code inconnu lit aussi les commentaires, et un commentaire peut contenir des instructions à son intention. Il exécute des programmes douteux. On l'installe donc dans une machine jetable, sans secret, avec un accès réseau limité à l'indispensable. Et l'on n'envoie pas le code d'un client à un service extérieur sans son accord. [IA et sécurité](../../ia/ia-et-securite/index.md) traite ce sujet en profondeur.

---


## Chapitre 18 — Chercher les sœurs d'une faille

### 18.1 La faute se répète

Une faille corrigée décrit une erreur de raisonnement. On la transforme en **règle** : « quand on appelle telle fonction, on doit avoir vérifié telle chose ». Puis on cherche partout où cette règle n'est pas respectée.

C'est l'usage où les outils récents brillent. Un travail de recherche de 2026 est parti de 19 325 CVE de gravité élevée, a retrouvé 2 710 correctifs et en a tiré 1 033 règles de détection. Appliquées à 14 programmes, elles ont produit 644 résultats accompagnés d'une preuve à l'exécution.[^bug] Les ingénieurs de Patch the Planet font le même constat sur l'efficacité des modèles dans cette tâche.

### 18.2 À la main

La méthode ne demande pas d'IA. Après chaque correction dans son propre code :

1. écrire en **une phrase** ce qui n'avait pas été vérifié ;
2. chercher les fonctions semblables et les copies ;
3. écrire une règle Semgrep ou CodeQL qui trouve l'ancienne version et **pas** la nouvelle ;
4. la lancer sur tous les dépôts ;
5. l'ajouter aux contrôles automatiques.

En une heure, on transforme un incident en protection durable.

[^bug]: [*The History Is the Detector: Executing CVE Patch History, End-to-End*](https://arxiv.org/abs/2609.05335), 2026.

---


## Chapitre 19 — Le nouveau goulot

### 19.1 Trop de découvertes

Si l'on trouve plus vite que l'on ne corrige, la file s'allonge. Une étude de 2026 modélise cette situation comme une file d'attente : dès que les découvertes exploitables dépassent la capacité de correction, le retard croît rapidement et le risque augmente plus vite que lui. Elle conclut que la **segmentation** du réseau réduit parfois davantage la propagation que la seule vitesse de correction.[^queue]

Un mainteneur bénévole dispose de trois heures le dimanche. Lui envoyer quarante rapports exacts n'est pas un service. C'est une charge. Les programmes sérieux apportent des correctifs, des tests et du temps.

### 19.2 Des deux côtés

L'équipe d'OpenSSH observe que des défauts trouvés par un outil sont ensuite retrouvés indépendamment par d'autres personnes. Elle en déduit que des adversaires, qui ne préviennent personne, les trouvent probablement aussi. Un défaut gardé secret n'est donc plus à l'abri parce qu'il est discret.

Pour une organisation, trois conséquences pratiques :

- raccourcir le délai entre la publication d'un correctif et son **déploiement** ;
- réduire ce qui est **exposé**, puisque chaque composant exposé sera examiné ;
- supposer qu'une faille inconnue existe, et prévoir de **détecter** ses effets.

Le cours [Vulnerability management & intelligence](../vulnerability-management-intelligence/index.md) traite cette organisation.

[^queue]: M. R. Faghani, [*When Discovery Outpaces Remediation*](https://arxiv.org/abs/2606.11022), 2026. Résultats de simulation.

> **Fil rouge, épisode 3**
>
> Anouk soumet `libmaree` à un assistant spécialisé. Il rend onze failles, toutes « critiques », dans un anglais impeccable. Elle essaie de les reproduire. Quatre n'existent pas. Trois sont celles qu'elle avait déjà. Deux sont inaccessibles. Deux sont nouvelles, et l'une est meilleure que toutes les siennes.
>
> Elle rédige **un** message, avec trois fichiers joints de quelques octets, un correctif et un test. Elle relit le nom du destinataire et retire le mot « critique » de l'objet. Malo Rivoal est bénévole. C'est son week-end.

---
