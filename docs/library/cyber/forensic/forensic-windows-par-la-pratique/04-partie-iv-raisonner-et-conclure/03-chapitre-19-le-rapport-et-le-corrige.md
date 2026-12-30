---
title: Chapitre 19 — Le rapport et le corrigé
source: Cyber/04 Forensic/Forensic Windows par la pratique.md
note: Forensic Windows par la pratique
up:
- - Forensic Windows par la pratique
  - ../index.md
- - Partie IV — Raisonner et conclure
  - index.md
---

## 19.1 Deux lecteurs, un document

Le rapport est la seule partie visible du travail. Il s'adresse à deux publics opposés. La direction lira une page et veut savoir ce qui s'est passé, ce qui est sorti et ce qu'il faut décider. Un confrère lira les annexes et veut pouvoir refaire l'analyse. On écrit donc d'abord une synthèse sans jargon, puis un développement technique, puis les pièces.

La structure suivante convient à la plupart des cas.[^c19-nist]

1. **Synthèse**, une page : les réponses aux questions posées, avec leur degré de confiance.
2. **Mission et périmètre** : demandeur, date, matériel examiné, ce qui n'a pas été examiné.
3. **Méthode** : collecte, empreintes, outils et versions.
4. **Constatations**, dans l'ordre chronologique, chacune avec sa source.
5. **Analyse** : hypothèses examinées, celles qui sont écartées et pourquoi.
6. **Limites** : sources manquantes, périodes non couvertes.
7. **Recommandations**, classées par urgence.
8. **Annexes** : chronologie complète, empreintes, indicateurs, journal d'enquête.

La sixième partie est la plus négligée et la plus précieuse. Dire ce que l'on ne sait pas rend crédible ce que l'on affirme.

## 19.2 Écrire une constatation

Une bonne constatation tient en trois phrases : ce que l'on observe, où, et ce que l'on en déduit.

> **Constatation 4. Lancement de `majfacture.exe`.** Le fichier Prefetch de ce programme indique deux exécutions, le 17 novembre 2026 à 09:14:07 et 09:15:22 UTC. La clé UserAssist du compte `lea` et le fichier `PcaAppLaunchDic.txt` confirment un lancement depuis l'explorateur à la seconde de ces heures. **Conclusion (établie)** : le programme a été lancé deux fois par l'interface graphique, dans la session du compte `lea`.

Comparer avec la version que l'on écrit spontanément : « Léa a exécuté le malware à 10 h 14 ». Quatre mots, quatre problèmes. Léa est un compte, « malware » est un jugement non démontré, l'heure n'a pas de fuseau, et aucune source n'est citée.

## 19.3 Le corrigé de l'affaire

Voici la chronologie à laquelle on doit arriver. Les heures sont données en exemple ; les vôtres seront différentes. Ce qui compte, ce sont l'ordre et les sources.

| Heure UTC | Fait | Sources |
|---|---|---|
| 09:11:40 | Téléchargement de `maj_facturation.zip` par Edge | Historique du navigateur, marque du web, USN |
| 09:13:05 | Extraction dans les téléchargements | USN, marque du web du programme |
| 09:14:07 | Premier lancement de `majfacture.exe` | Prefetch, UserAssist, PCA, Sysmon 1 |
| 09:15:22 | Second lancement | Prefetch, Sysmon 1 |
| 09:19:30 | Commandes de reconnaissance | Prefetch de cinq outils, 4688, historique PowerShell |
| 09:22:10 | Copie dans `ProgramData\MajFacture` | MFT, USN |
| 09:22:40 | Valeur ajoutée à la clé `Run` | Registre, Sysmon 13 |
| 09:23:05 | Tâche planifiée `MajFacture` | Fichier XML, 4698, registre |
| 09:26:18 | Commande PowerShell encodée | 4104, 4688, `trace.txt` |
| 09:28:02 | Compte `support_lab` créé, puis ajouté aux administrateurs | 4720, 4732 |
| 09:30:15 | Ouverture de deux documents du dossier `Contrats` | Raccourcis, Jump Lists, ShellBags |
| 09:31:10 | Création de `envoi.zip` | USN |
| 09:31:44 | Lecture de l'archive et envoi | Prefetch, Sysmon 1 et 3, SRUM |
| 09:34:20 | Dates du programme ramenées à 2019 | Écart 0x10 et 0x30, USN, Sysmon 2 |
| 09:34:51 | Suppression de `envoi.zip` | USN |
| 09:35:12 | Journal `System` effacé | 104 |
| 09:36:00 | Archive d'origine mise à la corbeille | Corbeille |

Les réponses aux cinq questions s'écrivent alors ainsi.

**1. Un programme malveillant a-t-il été lancé ?** Un programme nommé `majfacture.exe` a été lancé plusieurs fois à partir de 09:14:07 UTC le 17 novembre (établi). Il s'agit en réalité de l'outil légitime `curl`, renommé et détourné. Le programme n'est pas malveillant par nature ; l'usage qui en est fait l'est.

**2. D'où venait-il ?** D'une archive téléchargée avec Edge depuis une adresse identifiée (établi). Ce qui a conduit l'utilisatrice à cette page n'est pas visible sur le poste ; la messagerie doit être examinée.

**3. Peut-il revenir ?** Oui. Une clé `Run` et une tâche planifiée relancent le programme à chaque ouverture de session, et un compte administrateur supplémentaire donne un accès indépendant (établi).

**4. Des documents sont-ils sortis ?** Une archive a été créée, lue par ce programme et des données ont été envoyées vers la même adresse (établi). Le dossier `Contrats` est le contenu le plus vraisemblable, d'après l'historique des commandes et les fichiers ouverts juste avant (probable). Par précaution, les trois documents sont à considérer comme divulgués.

**5. A-t-on effacé des traces ?** Oui : dates falsifiées, archive supprimée, journal `System` effacé (établi).

## 19.4 Ce que l'on recommande

Les recommandations découlent des constatations, et rien d'autre. Dans l'ordre : garder le poste isolé et conserver les preuves ; désactiver le compte `support_lab` ; changer les mots de passe utilisés sur ce poste depuis une machine saine ; chercher la même adresse, le même fichier et le même nom de tâche sur tous les autres postes ; examiner la messagerie ; réinstaller la machine plutôt que la nettoyer. La réinstallation est préférable, car on n'est jamais certain d'avoir trouvé tous les mécanismes de retour.

Si les contrats contiennent des données personnelles, une notification à la CNIL peut être nécessaire dans les 72 heures. Ce n'est pas à l'enquêteur d'en décider, mais c'est à lui de donner l'information sans attendre le rapport final. Le cours [Réponse à incident](../../../detection/reponse-a-incident/index.md) décrit cette phase.

## 19.5 Se corriger

Comparer sa chronologie avec `journal-scenario.txt`, ligne par ligne, et classer les écarts.

- **Manqué** : une action du journal absente de l'analyse. Quel artefact l'aurait montrée ?
- **Erreur de date** : fuseau, sens de la date, ou source trop approximative ?
- **Surinterprété** : une conclusion plus forte que la preuve.
- **Inventé** : un fait qui n'a pas eu lieu. C'est l'erreur la plus grave, et elle vient presque toujours d'un artefact mal compris.

On garde cette liste. Elle devient, affaire après affaire, sa propre feuille de contrôle.

## 19.6 À retenir

- Une page pour décider, le reste pour vérifier.
- Observation, source, déduction, degré de confiance.
- Les limites font partie des résultats.
- Le compte n'est pas la personne.

[^c19-nist]: NIST, [SP 800-86 : Guide to Integrating Forensic Techniques into Incident Response](https://csrc.nist.gov/pubs/sp/800/86/final).

---
