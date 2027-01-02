---
title: Chapitre 3 — Lire une loi, une norme, un référentiel
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome I, Gouverner la sécurité.md
note: GRC — Tome I, Gouverner la sécurité
up:
- - GRC — Tome I, Gouverner la sécurité
  - ../index.md
- - Partie I — Comprendre la GRC
  - index.md
---

« C'est obligatoire ? » La question revient dix fois par semaine. Pour y répondre, il ne suffit pas de connaître des titres. Il faut savoir ouvrir un texte, trouver la phrase qui compte et comprendre ce qu'elle exige vraiment. Cela s'apprend en une heure.

## 3.1 Qui parle, et avec quelle force

| Document | Qui l'écrit | Force | Exemple |
|---|---|---|---|
| **Règlement européen** | Parlement et Conseil | S'applique directement dans tous les États | RGPD, DORA |
| **Directive européenne** | Parlement et Conseil | Fixe un but ; chaque État écrit sa loi | NIS 2 |
| **Loi** | Parlement français | S'impose | Loi du 23 décembre 2026 |
| **Décret, arrêté** | Gouvernement, ministre | Précise la loi, s'impose | Décret sur le cloud de l'État |
| **Instruction, circulaire** | Administration | S'impose aux services, parfois à d'autres par renvoi | IGI 1300, II 901 |
| **Norme** | Organisme de normalisation | Volontaire, sauf contrat ou renvoi d'un texte | ISO 27001 |
| **Recommandation, guide** | Autorité | Pas obligatoire, mais un juge ou un contrôleur s'y réfère | Guides de l'ANSSI, de la CNIL |
| **Contrat** | Les parties | Fait loi entre elles | Annexe de sécurité |

![Quatre niveaux de force, de la loi au simple conseil](../../../../assets/grc-tome-i-gouverner-la-securite-grc-force-textes.svg)

*Une norme volontaire devient obligatoire dès qu'un contrat ou une loi y renvoie.*

La dernière ligne est la plus sous-estimée. Une exigence signée avec un client s'impose autant qu'une loi, et le client la connaît mieux que vous.

Une norme volontaire peut devenir obligatoire par trois portes : un contrat, un appel d'offres, ou une loi qui y renvoie. C'est ainsi qu'ISO 27001 devient nécessaire pour héberger des données de santé.

## 3.2 Les verbes

Dans une norme ISO, un petit mot décide de tout. **« Doit »** (*shall*) exprime une exigence : l'auditeur la vérifie. **« Il convient de »** (*should*) exprime une recommandation. **« Peut »** (*may* ou *can*) exprime une permission ou une possibilité. ISO 27001 est écrite avec « doit ». ISO 27002, avec « il convient de ». La première se certifie, la seconde non.

Dans une loi, on cherche l'indicatif : « l'opérateur notifie », « la personne responsable prend les mesures ». Cet indicatif vaut un ordre. On cherche aussi les adjectifs, « approprié », « proportionné », « sans retard injustifié ». Ils laissent une marge et vous demandent, en échange, de justifier votre choix.

## 3.3 Dans quel ordre lire

On ne lit pas un règlement de la première à la dernière page. L'ordre suivant fait gagner des heures.

1. **Le champ d'application.** Sommes-nous visés ? Si non, on note pourquoi et l'on ferme.
2. **Les définitions.** « Incident important », « fournisseur », « données de santé » n'ont pas le sens de tous les jours.
3. **Les obligations**, souvent concentrées dans quelques articles.
4. **Les sanctions et le contrôle.**
5. **Les dates**, tout à la fin.
6. **Les considérants**, au début d'un texte européen. Ils n'obligent pas, mais ils expliquent l'intention. Devant une phrase obscure, on y revient.

Le RGPD compte 99 articles. Un RSSI travaille tous les jours avec une dizaine.

## 3.4 Transformer une phrase en travail

Voici l'article 32 du RGPD, résumé : prendre des mesures appropriées au risque, comprenant selon les besoins le chiffrement, la capacité à rétablir, et des tests réguliers. On en tire une fiche.

| Élément | Réponse |
|---|---|
| Exigence, avec nos mots | Savoir restaurer les données et l'avoir vérifié |
| Qui est visé chez nous | Les trois applications qui contiennent des données de clients |
| Mesure interne | Restauration complète, deux fois par an |
| Preuve | Procès-verbal daté, durée, anomalies |
| Propriétaire | Responsable de l'exploitation |
| Ce qui reste à interpréter | « Régulier » : nous retenons six mois, pour telle raison |

La dernière ligne est le cœur du métier. On interprète, on l'écrit, on l'assume. Un lecteur qui découvre la fiche dans trois ans doit pouvoir refaire le raisonnement.

## 3.5 Lire une version, pas un souvenir

Les textes changent. On note toujours la **version**, la **date de consultation** et le **lien** officiel. Sur Légifrance, on peut afficher un article tel qu'il était à une date donnée. C'est utile pour juger une situation passée : on applique la règle du jour des faits, pas celle d'aujourd'hui.

Trois sources trompent souvent : un résumé commercial qui transforme un projet en obligation, une traduction approximative, et une réponse produite par une IA. Cette dernière peut citer un article inexistant avec beaucoup d'aplomb. On peut s'en servir pour s'orienter. On ne signe rien sans avoir ouvert le texte.

## 3.6 Quand il faut un juriste

Vous êtes à la limite du champ d'application. Deux textes semblent s'opposer. Une sanction pénale est possible. Un client interprète la clause autrement. Dans ces cas, on prépare une page : les faits, la question en une phrase, notre lecture, ce que l'on fera selon la réponse. Un juriste répond vite et bien à une question ainsi posée. À un « que dit NIS 2 ? », il répondra par un cours.
