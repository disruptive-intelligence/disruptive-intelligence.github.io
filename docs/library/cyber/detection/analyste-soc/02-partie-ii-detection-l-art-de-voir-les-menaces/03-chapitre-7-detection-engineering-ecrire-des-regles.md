---
title: 'Chapitre 7 — Detection Engineering : écrire des règles de qualité'
source: Cyber/06 Détection & réponse/Détection & SOC/Analyste SOC.md
note: Analyste SOC
up:
- - Analyste SOC
  - ../index.md
- - 'Partie II — Détection : l''art de voir les menaces'
  - index.md
---

## 7.1 Le cycle de vie d'une règle

Le detection engineering suit un cycle structuré. **Besoin :** quelle menace détecter, quel TTP, quel scénario d'attaque. **Données :** quel log source contient les traces (Event ID 1 Sysmon pour l'exécution, Event ID 4769 pour le Kerberoasting, logs proxy pour le C2 web). Le log est-il disponible et correctement parsé dans le SIEM ? **Logique :** quelle condition, quel seuil, quelle fenêtre temporelle. La logique doit cibler la procédure spécifique (pas juste la technique générique). **Rédaction Sigma :** Sigma sert de format commun — la règle est écrite une fois, puis convertie en SPL, KQL ou EQL selon le SIEM. **Conversion :** `sigma-cli` convertit la règle Sigma en requête native du SIEM. **Test :** la règle est exécutée sur les logs historiques (rétro-hunt) pour vérifier la détection et les FP. **Déploiement :** mise en production, monitoring du volume d'alertes. **Tuning :** ajustement des conditions et des exceptions basé sur les FP observés en production. **Revue :** revalidation périodique (la règle est-elle toujours pertinente ? l'environnement a-t-il changé ? les FP sont-ils maîtrisés ?).

Chaque étape laisse une trace écrite. C'est ce qui permet à quelqu'un d'autre de reprendre la règle deux ans plus tard :

| Étape | Question | Livrable |
|---|---|---|
| **1. Besoin** | Quelle menace, quel scénario ? | Une phrase et une technique ATT&CK |
| **2. Données** | Quel journal en garde la trace ? Est-il collecté et bien découpé ? | Un exemple d'événement réel |
| **3. Logique** | Quelle condition, quel seuil, quelle fenêtre ? | La règle en français |
| **4. Rédaction** | Comment l'écrire pour tous les SIEM ? | Fichier Sigma |
| **5. Conversion** | Quelle requête dans mon produit ? | SPL, KQL, ES\|QL |
| **6. Test** | Se déclenche-t-elle sur l'attaque ? Et sur 30 jours d'historique ? | Résultat noté |
| **7. Mise en service** | Que doit faire l'analyste qui la reçoit ? | Fiche de traitement |
| **8. Réglage** | Quel bruit, quelles exceptions ? | Exceptions datées |
| **9. Revue** | Toujours utile ? | Date de prochaine revue |

L'étape la plus souvent sautée est la septième. Une règle sans fiche de traitement déplace seulement le problème vers l'analyste qui la recevra à 4 h du matin, sans savoir ce qu'elle cherche ni ce qu'il doit vérifier. Le chapitre 48 déroule ce cycle de bout en bout, sur un exemple réel.

## 7.2 Sigma en profondeur

Sigma décrit une détection dans un format commun, lisible par un humain, que l'on convertit ensuite pour chaque SIEM. Voici une règle complète, celle qui aurait vu l'attaque du fil rouge :

```yaml
title: Certutil lancé par une application Office pour télécharger un fichier
id: 5f0c7a52-2b1d-4b7e-9a63-0d3f6c1e8a10
status: experimental
description: Détecte certutil.exe lancé par Word, Excel ou PowerPoint avec une option de téléchargement.
references:
    - https://attack.mitre.org/techniques/T1105/
    - https://lolbas-project.github.io/lolbas/Binaries/Certutil/
author: SOC CyberShield
date: 2026-03-10
tags:
    - attack.command-and-control
    - attack.t1105
    - attack.execution
    - attack.t1204.002
logsource:
    category: process_creation
    product: windows
detection:
    selection_parent:
        ParentImage|endswith:
            - '\winword.exe'
            - '\excel.exe'
            - '\powerpnt.exe'
    selection_outil:
        - Image|endswith: '\certutil.exe'
        - OriginalFileName: 'CertUtil.exe'
    selection_option:
        CommandLine|contains:
            - 'urlcache'
            - 'verifyctl'
    condition: all of selection_*
falsepositives:
    - Aucun connu. Documenter tout cas légitime.
level: high
```


Elle se lit de haut en bas. L'en-tête dit ce que l'on cherche et pourquoi. `logsource` indique dans quel type de journal regarder. `detection` contient la logique, avec quelques conventions à connaître :

- dans une même sélection, des champs différents se combinent par **ET** ;
- une liste de valeurs se combine par **OU** ;
- des tirets devant les champs (`selection_outil`) forment aussi un **OU** ;
- `OriginalFileName` retrouve l'outil même s'il a été **renommé**.

Le dernier point est important. Un attaquant copie souvent `certutil.exe` sous un autre nom pour échapper aux règles qui ne regardent que le nom du fichier. Le nom d'origine, inscrit dans le programme, reste le même.

Les **modificateurs**, écrits après le nom du champ, donnent sa puissance au langage :

| Modificateur | Effet |
|---|---|
| `contains`, `startswith`, `endswith` | Morceau, début, fin de texte |
| `all` | Toutes les valeurs doivent être présentes |
| `re` | Expression régulière |
| `base64offset` | Cherche le texte même encodé en base64 |
| `cidr` | Plage d'adresses |
| `windash` | Accepte `-option` et `/option` |

La **condition** combine enfin les sélections avec des opérateurs logiques : `and`, `or`, `not`, `1 of selection_*` (au moins une), `all of selection_*` (toutes).

La conversion se fait avec l'outil officiel, `sigma-cli`. On vérifie d'abord la règle, puis on la convertit :

```text
sigma check certutil.yml
sigma convert -t splunk -p sysmon certutil.yml
```


Résultat obtenu avec la version 4.2 :

```text
EventID=1 (ParentImage IN ("*\\winword.exe", "*\\excel.exe", "*\\powerpnt.exe"))
(Image="*\\certutil.exe" OR OriginalFileName="CertUtil.exe")
(CommandLine IN ("*urlcache*", "*verifyctl*"))
```


**Compter ou enchaîner des événements** se fait avec une **règle de corrélation**[^s7-cor]. L'ancienne écriture `| count() by … > 5` est abandonnée. L'annexe D donne deux corrélations testées.

## 7.3 La gestion des faux positifs

Le faux positif use un SOC plus sûrement que les attaques : trop de FP → fatigue d'alerte → les analystes ne regardent plus → les vrais positifs sont noyés → les attaques passent. Le paradoxe : réduire les FP en ajoutant des exceptions crée des angles morts (un attaquant qui compromet un compte exclu passe sous le radar).

Les bonnes pratiques : chaque exception est documentée (qui, pourquoi, quand, condition exacte), chaque exception est revue périodiquement (l'exception est-elle toujours justifiée ?), les exceptions ne suppriment pas l'événement — elles réduisent la sévérité ou le routent vers une file d'attente de vérification (l'événement reste visible pour le hunting), et le taux de FP est mesuré par règle (une règle dont plus de la moitié des alertes sont fausses est à réécrire, pas à ignorer).

Une exception devrait être la plus étroite possible : ce compte, **et** cette machine, **et** ce programme, **et** ce chemin. Elle porte aussi une **échéance**, faute de quoi elle survivra au logiciel qui l'avait rendue nécessaire. Quelques exemples montrent la différence :

| Mauvaise exception | Bonne exception |
|---|---|
| Exclure `powershell.exe` | Exclure ce script signé, lancé par l'outil de déploiement, sous son compte de service |
| Exclure le compte `admin-it-03` | Exclure ce compte **depuis** son poste d'administration, vers ces serveurs |
| Exclure `C:\Outils\` | Exclure l'empreinte ou l'éditeur du fichier |

Le cas du dossier `C:\Outils\` est typique. L'exception est commode, tout le monde la comprend, et n'importe quel attaquant capable de lire la configuration sait désormais où déposer son programme.

[^s7-cor]: SigmaHQ, [Sigma correlation rules specification](https://github.com/SigmaHQ/sigma-specification/blob/main/specification/sigma-correlation-rules-specification.md).

---
