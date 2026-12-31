---
title: Chapitre 43 — Prestataires numériques et fournisseurs d'IA
source: Cyber/01 CTI & renseignement/Influence & intelligence économique/Due diligence.md
note: Due diligence
up:
- - Due diligence
  - ../index.md
- - Partie VIII — Approfondissements
  - index.md
---

**Objectifs.** Classer les prestataires informatiques selon ce qu'ils peuvent provoquer ; demander des preuves utiles plutôt que des réponses de complaisance ; connaître les textes qui imposent cette vérification ; préparer la sortie dès l'entrée ; traiter les particularités des services d'intelligence artificielle.

**Prérequis.** Chapitres 12, 27 et 31.

Chaque logiciel en ligne, chaque infogérant et chaque hébergeur est un tiers qui détient une partie de notre système. Les attaquants l'ont compris : une entreprise de services compromise ouvre les portes de tous ses clients.

## 43.1 Classer par ce qu'ils peuvent provoquer

On retient deux critères. **L'accès** : que peut faire ce prestataire chez nous, et à quelles données ? **La dépendance** : combien de temps tenons-nous sans lui ? Un outil de sondage sans donnée sensible n'appelle presque rien. L'infogérant qui administre l'annuaire appelle tout.

Un tableau à deux entrées suffit pour décider du niveau d'examen.

| | Interruption supportable plus d'une semaine | Interruption supportable quelques jours | Interruption supportable quelques heures |
|---|---|---|---|
| **Aucun accès, donnée publique** | Simple | Simple | Standard |
| **Données internes** | Standard | Standard | Renforcé |
| **Données sensibles ou accès au réseau** | Renforcé | Renforcé | Renforcé et plan de sortie testé |
| **Droits d'administration** | Renforcé | Renforcé et surveillance des accès | Renforcé, surveillance et plan de sortie testé |

La case dépend de l'usage réel, et non du montant du contrat. Un outil à 40 euros par mois relié à la messagerie de la direction figure dans la troisième ligne.

## 43.2 Questionner utilement

Les questionnaires de trois cents lignes mesurent la patience du répondant. On en tire plus en demandant quelques preuves : le dernier rapport de test d'intrusion, au moins sa synthèse ; le certificat ISO 27001 **avec son périmètre**, qui ne couvre parfois que le siège ; un rapport SOC 2 de type 2 et la liste des exceptions ; la date du dernier essai de restauration ; le délai contractuel de notification d'un incident ; la liste des sous-traitants ultérieurs. Pour l'hébergement sensible, la qualification SecNumCloud de l'ANSSI apporte une assurance que peu de questionnaires égalent.

Les notes de sécurité calculées depuis l'extérieur par des sociétés spécialisées signalent des négligences visibles. Elles ne voient pas l'intérieur et se trompent parfois de périmètre. On s'en sert pour poser une question, pas pour conclure.

| Document reçu | Ce qu'il établit | Ce qu'il n'établit pas |
|---|---|---|
| Certificat ISO 27001 | Un système de gestion audité, sur un périmètre écrit | La sécurité du produit acheté s'il est hors périmètre |
| Rapport SOC 2 de type 2 | Le fonctionnement de contrôles pendant une période | L'absence de faille ; lire les exceptions et la date de fin |
| Synthèse de test d'intrusion | Ce qu'une équipe a trouvé, dans un temps donné | Que les défauts ont été corrigés |
| Qualification SecNumCloud | Un niveau d'exigence élevé pour une offre précise | Que toutes les offres du même fournisseur sont qualifiées |
| Questionnaire rempli | L'engagement du fournisseur sur ses réponses | La réalité des mesures |
| Note de sécurité externe | Des négligences visibles depuis internet | L'organisation interne |

## 43.3 Ce qu'exigent les textes

Le **RGPD** impose de ne recourir qu'à des sous-traitants présentant des garanties suffisantes et de signer un contrat conforme à son article 28. **NIS 2** fait de la sécurité de la chaîne d'approvisionnement une mesure obligatoire pour les entités concernées. **DORA** va plus loin pour le secteur financier : registre de tous les contrats informatiques, évaluation préalable, clauses obligatoires, stratégie de sortie, et surveillance européenne directe des prestataires les plus critiques. Les autorités en ont désigné dix-neuf en décembre 2026, parmi lesquels les grands fournisseurs de cloud, mais aussi des sociétés de conseil, de télécommunications et d'hébergement.[^dora]

Le cours [Gouvernance, risques et conformité (GRC)](../../../gouvernance/gouvernance-risques-et-conformite-grc/index.md) détaille ces régimes, et [Cloud — briques, flux et rattachement](../../../../it/infrastructure/cloud-briques-flux-et-rattachement/index.md) les questions propres à l'hébergement.

En France, la loi n° 2026-1234 du 23 décembre 2026 transpose NIS 2. Ses décrets d'application préciseront le détail des obligations. On ne présume donc pas qu'un fournisseur est concerné : on lui demande sa propre analyse, avec sa date.

## 43.4 Préparer la sortie

La question la plus révélatrice se pose le premier jour : **comment partirons-nous ?** Dans quel format les données seront-elles rendues, en combien de temps, à quel coût ? Un prestataire qui n'a pas de réponse vient de décrire le risque principal.

On peut éprouver cette réponse avant de signer. On demande l'export complet d'un compte de démonstration, puis on essaie de l'ouvrir sans l'outil du fournisseur. L'exercice prend une heure. Il révèle les pièces jointes absentes, les identifiants incompréhensibles et les journaux qui ne sont pas inclus.

## 43.5 Les fournisseurs d'IA

Les services d'intelligence artificielle cumulent les difficultés précédentes et en ajoutent trois. Leur comportement **change sans prévenir** à chaque mise à jour du modèle. Leur chaîne est longue : l'éditeur que l'on paie s'appuie sur un modèle, qui s'appuie sur un hébergeur. Enfin, leurs promesses se vérifient mal par un simple essai.

On demande où vont les données saisies, si elles servent à l'entraînement, et combien de temps elles sont gardées. On demande quel modèle est utilisé, qui en décide et comment on est averti d'un changement. On teste sur nos propres cas, y compris ceux qui doivent être refusés. On regarde le rôle de chacun au sens du règlement européen, car celui qui modifie fortement un système peut devenir fournisseur à son tour. Et l'on vérifie que l'agent, s'il agit, dispose de droits étroits et révocables. Le cours [IA et sécurité](../../../ia/ia-et-securite/index.md) traite l'ensemble.

| Sujet | Question | Réponse insuffisante |
|---|---|---|
| Données | Mes saisies servent-elles à entraîner un modèle ? | « Vos données sont en sécurité » |
| Modèle | Quel modèle est utilisé, et comment suis-je prévenu d'un changement ? | « Nous utilisons la meilleure technologie » |
| Qualité | Quels résultats sur mes propres cas, avec quel taux d'erreur ? | « 98 % de précision », sans protocole |
| Agents | Quelles actions peut-il exécuter seul ? Comment l'arrêter ? | « Un humain reste dans la boucle » |
| Chaîne | Quels sous-traitants reçoivent les données ? | Une liste sans pays ni fonction |
| Sortie | Que récupère-t-on : données, réglages, historique ? | « L'export est possible » |

## Le fil rouge

> 🧵 **Fil rouge — mardi 6 juillet 2027.** Le service après-vente de Vercors veut acheter un assistant d'IA pour répondre aux clients. L'éditeur, une société de douze personnes, a rempli les 180 lignes du questionnaire en une heure. Toutes les réponses sont « oui ».
>
> Léa remplace le questionnaire par quatre demandes : le nom du modèle et de l'hébergeur, l'export d'un compte, le contrat avec le sous-traitant, et un essai sur cinquante demandes réelles anonymisées. L'essai révèle que l'assistant promet une prise en charge sous garantie dans trois cas où elle n'est pas due. « Cent quatre-vingts réponses parfaites, note Karim, et la seule qui comptait était dans l'essai. »
>
> Hélène Marchetti accepte sous conditions : pas d'engagement commercial formulé par l'outil, relecture des réponses sur la garantie, export mensuel, et droit de résiliation en cas de changement de modèle non annoncé.

## Erreurs fréquentes

| Erreur | Correction |
|---|---|
| Envoyer le même questionnaire à l'hébergeur et au vendeur de fournitures | Adapter les questions au dommage possible |
| Ranger un certificat sans lire son périmètre | Vérifier l'offre, les sites et les dates |
| Croire que la sous-traitance transfère la responsabilité | Garder un responsable interne, avec un pouvoir d'arrêt |
| Découvrir le format d'export le jour du départ | Tester la restitution avant la signature |
| Évaluer une IA sur la démonstration de l'éditeur | Apporter ses propres cas, dont ceux qui doivent être refusés |

## Exercice guidé

> 📝 **Exercice.** Une société de quinze personnes propose de gérer la paie de 900 salariés. Elle présente un certificat ISO 27001 au nom de son hébergeur. Que demandez-vous ?

*Corrigé.* Le certificat concerne l'hébergeur et ne dit rien de la société qui traite la paie. Le niveau est renforcé, car les données sont sensibles et l'interruption supportable se compte en jours. On demande ses propres mesures de sécurité, la liste des personnes ayant accès aux données, l'authentification utilisée, la date de la dernière restauration, le contrat prévu par l'article 28 du RGPD, les sous-traitants, et un essai d'export. On examine aussi sa santé financière : si elle s'arrête en cours de mois, qui verse les salaires ?

## Auto-évaluation

1. Quels sont les deux critères de classement d'un prestataire numérique ?
2. Pourquoi lire le périmètre d'un certificat ?
3. Que teste-t-on avant de signer pour préparer la sortie ?
4. Pourquoi un changement de modèle d'IA justifie-t-il un nouvel essai ?

*Réponses : (1) l'accès qu'il détient et la dépendance qu'il crée ; (2) parce qu'il peut couvrir un autre site ou un autre service que celui acheté ; (3) l'export complet, puis sa lecture sans l'outil du fournisseur ; (4) parce que le comportement peut changer sans modification visible du produit.*

[^dora]: Autorité bancaire européenne, [désignation des prestataires critiques](https://eba.europa.eu/publications-and-media/press-releases/eba-eiopa-and-esma-designate-19-ict-third-party-providers-critical-based-their-2026-dora-designation), 16 décembre 2026.

---
