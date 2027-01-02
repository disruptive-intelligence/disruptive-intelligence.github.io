---
title: 'Chapitre 69 — RGPD : obligations et articulation sécurité'
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome IV, Maîtriser les réglementations.md
note: GRC — Tome IV, Maîtriser les réglementations
up:
- - GRC — Tome IV, Maîtriser les réglementations
  - ../index.md
- - Partie XI — Les données personnelles
  - index.md
---

## 69.1 Le RGPD vu par la sécurité

Le RGPD n'est pas qu'un sujet juridique, c'est un sujet de sécurité. Trois de ses articles touchent directement le travail du RSSI. L'article 32 impose des mesures techniques et organisationnelles « appropriées » au risque : chiffrement, pseudonymisation, capacité à restaurer, tests réguliers. Les articles 33 et 34 organisent la notification des violations de données, qui est un processus de réponse à incident avec un délai légal. L'article 35 impose, pour les traitements à risque élevé, une analyse d'impact qui ressemble beaucoup à une analyse de risques. Le cours traite le RGPD sous cet angle opérationnel.

Le mot « appropriées » déroute souvent les ingénieurs, qui aimeraient une liste. Il signifie que le niveau attendu dépend des risques, de l'état de l'art et des coûts. Dans les faits, la CNIL apprécie ce niveau par rapport aux recommandations publiées, les siennes et celles de l'ANSSI. Ne pas les suivre est possible, à condition de pouvoir expliquer pourquoi, et ce que l'on a mis à la place.

## 69.2 Les principes, les bases légales, les droits

**Sept principes** encadrent tout traitement : licéité, loyauté et transparence ; limitation des finalités ; minimisation des données ; exactitude ; limitation de la conservation ; intégrité et confidentialité ; responsabilisation. Le dernier, l'*accountability*, est celui qui change le plus le quotidien : il ne suffit pas de respecter les règles, il faut pouvoir démontrer qu'on les respecte.

**Six bases légales** peuvent justifier un traitement : le consentement, l'exécution d'un contrat, une obligation légale, la sauvegarde des intérêts vitaux, une mission d'intérêt public, l'intérêt légitime. Le consentement n'est donc qu'une possibilité parmi six, et rarement la bonne dans une relation de travail ou pour une administration.

**Les droits des personnes** sont l'accès, la rectification, l'effacement, la portabilité, l'opposition, la limitation et le droit de ne pas faire l'objet d'une décision entièrement automatisée. Ils supposent un processus interne, car la réponse est due dans un délai d'un mois. Côté technique, on ne découvre pas le jour de la demande que l'application ne sait ni extraire ni supprimer les données d'une personne.

## 69.3 Responsable de traitement ou sous-traitant : savoir qui l'on est

Cette distinction commande presque tout le reste. Le **responsable de traitement** décide pourquoi et comment les données sont utilisées. Le **sous-traitant** les traite pour son compte. Une même entreprise peut être les deux à la fois.

C'est le cas de Néoforma. Pour la paie de ses salariés et pour ses prospects, elle est responsable de traitement. Pour les dossiers de patients, elle agit comme sous-traitant des hôpitaux. En cas de fuite, elle n'est donc pas la première à notifier la CNIL : elle doit alerter ses clients « dans les meilleurs délais », et chaque hôpital, en tant que responsable, dispose de 72 heures à partir du moment où il en a connaissance. En pratique, 200 clients vont demander en même temps quelles données, combien de patients et depuis quand. Un sous-traitant qui n'a pas préparé cette réponse perd ses clients avant d'avoir perdu son procès.

Le contrat prévu par l'article 28 fixe l'objet, la durée, la nature des données, les obligations de sécurité, les conditions de recours à d'autres sous-traitants, l'aide apportée au responsable et le sort des données en fin de contrat (Ch.90).

## 69.4 Les obligations clés

- **Le registre des traitements** (article 30) recense qui traite quoi, pourquoi, avec qui et combien de temps. Bien tenu, il alimente aussi l'inventaire des actifs.
- **La protection dès la conception et par défaut** (article 25) impose d'intégrer ces questions au projet, au lieu de les traiter après la mise en service.
- **L'analyse d'impact** (AIPD, article 35) est obligatoire lorsque le traitement est susceptible d'engendrer un risque élevé, notamment pour les données de santé à grande échelle. Si le risque résiduel demeure élevé, il faut consulter la CNIL avant de commencer.
- **Le DPO** (article 37) est obligatoire pour les organismes publics, et pour ceux dont l'activité de base consiste à suivre des personnes ou à traiter des données sensibles à grande échelle.
- **Les transferts hors de l'Union** exigent une garantie : décision d'adéquation, clauses contractuelles types ou règles internes approuvées (Ch.101).

## 69.5 La violation de données

72 heures, et pas seulement en cas de vol

Une violation de données est une atteinte à la confidentialité, à l'intégrité ou à la disponibilité de données personnelles. Un rançongiciel qui chiffre un fichier de paie est une violation, même si rien n'a été copié. Un courriel envoyé au mauvais destinataire aussi.

La décision se prend en trois temps. La violation est-elle susceptible d'engendrer un risque pour les personnes ? Si non, on la consigne dans un registre interne, avec la justification. Si oui, on la notifie à la CNIL dans les 72 heures qui suivent le moment où l'on en a pris connaissance, quitte à compléter ensuite. Si le risque est élevé, on informe aussi les personnes concernées, en termes simples et avec des conseils utiles.

```mermaid
flowchart TB
    V["Violation constatée"] --> Q1{"Risque pour<br/>les personnes ?"}
    Q1 -- "Non" --> R["Registre interne<br/>avec justification"]
    Q1 -- "Oui" --> N["Notification à la CNIL<br/>sous 72 heures"]
    N --> Q2{"Risque élevé ?"}
    Q2 -- "Oui" --> P["Information des personnes<br/>dans les meilleurs délais"]
    Q2 -- "Non" --> S["Compléments à la CNIL<br/>et registre"]
    P --> S
```


Une réforme européenne est en discussion. Dans le projet appelé Digital Omnibus, le Conseil de l'Union a proposé le 21 octobre 2026 de ne notifier que les violations à risque élevé, avec un délai porté à 96 heures. Ce texte n'est pas adopté : la règle des 72 heures reste entièrement applicable[^c10-omnibus].

## 69.6 Ce que la CNIL sanctionne vraiment

Les amendes peuvent atteindre 10 M€ ou 2 % du chiffre d'affaires mondial pour les manquements aux obligations de sécurité et de documentation, et 20 M€ ou 4 % pour les manquements aux principes et aux droits. En 2025, la CNIL a prononcé 83 sanctions pour un total de 486,8 M€, dont l'essentiel concerne deux décisions sur les cookies[^c10-bilan]. Un organisme public qui n'est pas l'État lui-même peut être sanctionné, comme l'ont montré les décisions récentes.

Trois affaires éclairent ce qui est attendu en matière de sécurité. En décembre 2025, l'éditeur Nexpublica a été sanctionné à hauteur de 1,7 M€ : les faiblesses de son logiciel étaient connues par des audits et n'avaient pas été corrigées à temps[^c10-nex]. En janvier 2026, Free Mobile et Free ont reçu 27 M€ et 15 M€ d'amende, la CNIL relevant l'absence de mesures élémentaires qui auraient rendu l'attaque plus difficile[^c10-free]. Le même mois, France Travail a été sanctionné à hauteur de 5 M€[^c10-ft].

La leçon commune intéresse directement la GRC. Ce n'est pas l'attaque qui est punie, c'est l'écart entre ce que l'organisme savait devoir faire et ce qu'il a fait. Un audit dont les constats restent sans suite est un document à charge. Un audit suivi d'un plan financé et daté est un document à décharge.

La CNIL a par ailleurs indiqué ce qu'elle attend, en principe, des bases qui contiennent les données de plusieurs millions de personnes[^c10-bases] : authentification multifacteur pour les accès externes, journalisation exploitée et conservée entre six mois et un an, limitation des volumes que l'on peut extraire, encadrement des sous-traitants. Elle relève que près de 80 % des violations de grande ampleur de 2024 ont été permises par l'usurpation d'un compte protégé par un simple mot de passe. Néoforma, avec 3 millions de patients, est exactement dans ce cas.

## 69.7 Fil rouge : le chantier RGPD de Néoforma

Néoforma traite des données de santé au sens de l'article 9 pour 3 millions de patients. Marine et le DPO découpent le travail en deux. D'un côté, les traitements propres à l'entreprise : douze sont recensés au registre, dont deux qui conservaient des données depuis bien trop longtemps. De l'autre, la plateforme : l'AIPD est préparée par Néoforma et mise à la disposition des hôpitaux, qui en ont besoin pour la leur. L'hébergement HDS est requis, et une procédure de violation est écrite avec un message type destiné aux clients, prêt à partir dans les heures qui suivent.

Marine articule ce chantier avec le programme de sécurité global. Les mesures de l'article 32 sont celles du plan de traitement des risques. Il n'y a pas deux plans d'action, il y en a un, avec une colonne qui indique à quelles obligations chaque mesure répond.

## 69.8 En pratique : une ligne du registre des traitements

Le registre effraie parce qu'on l'imagine comme un recensement de toutes les bases de données. On le tient en réalité par **finalité** : une ligne par raison d'utiliser des données. Voici celle de la prise de rendez-vous en ligne, vue par un hôpital client de Néoforma.

| Rubrique | Contenu |
|---|---|
| Finalité | Permettre aux patients de prendre, déplacer et annuler un rendez-vous |
| Responsable | L'hôpital |
| Base légale | Mission d'intérêt public |
| Personnes concernées | Patients, représentants légaux |
| Données | Identité, coordonnées, spécialité demandée, date. La spécialité révèle une information de santé |
| Destinataires | Secrétariats, service concerné |
| Sous-traitants | Néoforma (plateforme), hébergeur certifié HDS, opérateur d'envoi de SMS |
| Transferts hors Union | Aucun ; vérifié auprès de l'opérateur de SMS |
| Durée | Deux ans après le rendez-vous, puis suppression |
| Sécurité | MFA des agents, chiffrement, journalisation des consultations, SMS sans mention de la spécialité |

La remarque sur la spécialité montre l'intérêt de l'exercice. « Rendez-vous le 12 en oncologie » est une donnée de santé, même si personne ne l'avait envisagé. Le contenu du SMS a été modifié à la suite de cette ligne. Une durée de conservation écrite n'a par ailleurs de valeur que si un traitement automatique l'applique.

## 69.9 Conduire une analyse d'impact, étape par étape

L'AIPD est obligatoire lorsque le risque pour les personnes est élevé. Les autorités européennes ont retenu **neuf critères** pour le repérer : notation ou profilage, décision automatisée, surveillance systématique, données sensibles, grande échelle, croisement de fichiers, personnes vulnérables, technologie nouvelle, traitement qui peut priver d'un droit ou d'un service. À partir de deux critères, l'analyse est en principe requise[^c10-aipd]. La plateforme de Néoforma en réunit au moins trois : données sensibles, grande échelle, personnes vulnérables.

Le travail suit quatre temps.

1. **Décrire** le traitement : finalité, données, parcours de la donnée, acteurs, durées.
2. **Justifier** : chaque donnée est-elle nécessaire ? La base légale tient-elle ? Comment les personnes sont-elles informées, et comment exercent-elles leurs droits ?
3. **Apprécier les risques pour les personnes**, autour de trois événements : accès illégitime, modification non désirée, disparition. Pour chacun, on décrit ce que vivrait un patient, et non ce que perdrait l'entreprise.
4. **Décider** : mesures, risque résiduel, avis du DPO, validation par le responsable de traitement.

La CNIL met à disposition une méthode, des modèles et un logiciel libre. Si le risque résiduel reste élevé, elle doit être consultée avant la mise en œuvre. Le document se révise lorsque le traitement change, par exemple à l'ajout d'un outil d'IA.

## 69.10 Répondre à une demande d'accès sans se tromper

Une personne écrit : « Je veux toutes les données que vous avez sur moi. » Le délai est d'un mois, prolongeable de deux mois si la demande est complexe, à condition de prévenir la personne dans le premier mois. La réponse est gratuite, sauf demande manifestement infondée ou excessive.

1. **Enregistrer** la date de réception. Une demande faite oralement ou adressée au mauvais service compte aussi.
2. **Vérifier l'identité** de manière proportionnée. Exiger une pièce d'identité d'un client déjà connecté à son compte est excessif.
3. **Transmettre** si l'on est sous-traitant : Néoforma renvoie la demande à l'hôpital, qui répond.
4. **Chercher partout** : application, messagerie, dossiers partagés, enregistrements téléphoniques, prestataires.
5. **Protéger les autres** : masquer les informations qui concernent un tiers.
6. **Répondre** de façon compréhensible, par un canal sûr, et conserver la trace de l'envoi.

La quatrième étape prend neuf dixièmes du temps quand l'inventaire des données n'existe pas. La cinquième provoque les pires erreurs : envoyer le dossier à la mauvaise personne transforme une demande ordinaire en violation de données.

[^c10-omnibus]: Journal du Net, [ce que change le mandat du Conseil du 21 octobre 2026](https://www.journaldunet.com/cybersecurite/1557131-digital-omnibus-ce-que-change-le-mandat-du-conseil-du-21-octobre-2026/).
[^c10-bilan]: CNIL, [Sanctions et mesures correctrices : bilan 2025](https://cnil.fr/fr/bilan-sanctions-2025).
[^c10-nex]: CNIL, [sanction de 1,7 M€ à l'encontre de Nexpublica France](https://cnil.fr/fr/securite-des-donnees-sanction-de-1-700-000-euros-lencontre-de-la-societe-nexpublica-france), décembre 2025.
[^c10-free]: CNIL, [sanction de 42 M€ à l'encontre de Free Mobile et Free](https://cnil.fr/fr/sanction-free-2026), janvier 2026.
[^c10-ft]: CNIL, [sanction de 5 M€ à l'encontre de France Travail](https://cnil.fr/en/node/168112), janvier 2026.
[^c10-bases]: CNIL, [consignes pour renforcer la sécurité des grandes bases de données](https://cnil.fr/fr/consignes-pour-renforcer-la-securite-des-grandes-bases-de-donnees), avril 2025.
[^c10-aipd]: CNIL, [L'analyse d'impact relative à la protection des données](https://cnil.fr/fr/RGPD-analyse-impact-protection-des-donnees-aipd).
