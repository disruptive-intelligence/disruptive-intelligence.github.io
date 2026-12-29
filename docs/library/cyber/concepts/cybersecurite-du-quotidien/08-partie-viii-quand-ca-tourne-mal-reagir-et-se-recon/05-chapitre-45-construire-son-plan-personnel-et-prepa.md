---
title: Chapitre 45 — Construire son plan personnel et préparer l'héritage numérique
source: Cyber/11 Concepts/Au quotidien/Cybersécurité du quotidien.md
note: Cybersécurité du quotidien
up:
- - Cybersécurité du quotidien
  - ../index.md
- - 'Partie VIII — Quand ça tourne mal : réagir et se reconstruire'
  - index.md
---

*Le dernier chapitre transforme tout ce qui a été appris en un plan d'action concret et personnalisé — y compris la question rarement traitée mais essentielle de la transmission numérique.*

On sort d'un cours de quarante-quatre chapitres avec beaucoup d'idées, et le risque est de n'en appliquer aucune. Un plan tient sur une page, et il est propre à chacun : celui d'une étudiante n'est pas celui d'un parent de trois enfants.

## 45.1 L'inventaire personnel

L'**inventaire des comptes critiques** : les 5-10 comptes dont la compromission serait la plus grave — email maître, banque, gestionnaire de mots de passe, cloud principal, messagerie principale, et les fournisseurs d'identité utilisés via FranceConnect (Ameli, impôts, La Poste, France Identité). Ce sont ceux qui doivent avoir les mots de passe les plus forts et le MFA le plus robuste.

L'**inventaire des appareils** : téléphone principal, ordinateur, éventuel second appareil — chacun doit être verrouillé, chiffré, à jour, avec la localisation à distance activée.

Le **plan de sauvegarde** : quelles données, sur quels supports, à quelle fréquence. Par exemple, les photos dans le cloud et sur un disque externe tous les 3 mois, les codes de récupération imprimés dans un lieu sûr, et un export chiffré du gestionnaire de mots de passe.

Le **plan de réaction** répond à trois questions, à écrire avant d'en avoir besoin :

- si le téléphone disparaît : verrouiller → SIM → banque → email → sessions ;
- si un compte est compromis : mot de passe → email maître → sessions → MFA → réglages → comptes liés ;
- si un paiement frauduleux apparaît : opposition → contestation → plainte.

## 45.2 Les 10 habitudes qui couvrent 80 % du risque

*« 80 % » est un ordre de grandeur, pas une statistique : ces dix gestes répondent aux menaces les plus fréquentes du Ch.1.*

Si vous ne deviez garder qu'une page de ce cours, ce serait celle-ci :

1. Un mot de passe unique par compte, dans un gestionnaire.
2. Passkey, clé physique ou application de codes sur les comptes critiques ; validation dans l'application pour la banque.
3. Mises à jour automatiques partout.
4. Verrouillage systématique du téléphone et de l'ordinateur.
5. Sauvegardes régulières, dont une hors ligne.
6. Vérifier avant de cliquer, scanner ou valider.
7. Localisation et protection contre le vol activées.
8. Nettoyer les images et documents avant de partager.
9. Raccrocher et rappeler.
10. Codes de récupération hors du téléphone.

Les deux premières protègent les comptes, et empêchent à elles seules la plupart des piratages. Les autres limitent les dégâts le jour où l'une des barrières cède, ce qui finit toujours par arriver.

Le **mot de sécurité familial** : convenir avec ses proches (parents, conjoint, enfants) d'un mot ou d'une phrase à demander dans toute situation d'urgence où l'identité doit être confirmée — protection contre le deepfake vocal. Il ne figure jamais en ligne, dans un message ou dans une publication. Il se choisit de vive voix, vit dans la mémoire des membres de la famille, et se change s'il a été entendu.

## 45.3 Préparer l'héritage numérique

*La question rarement abordée : que devient votre vie numérique si vous ne pouvez plus y accéder — accident, maladie, décès ?*

Sans préparation : les proches se retrouvent à devoir prouver leur lien à des fournisseurs étrangers, parfois sans succès. Les photos de famille restent verrouillées dans iCloud, les comptes en ligne continuent d'exister sans personne pour les fermer, les abonnements continuent de prélever, et les messages sur les réseaux sociaux restent en suspens.

**Les outils des plateformes** : la plupart des géants du numérique ont mis en place des mécanismes — encore mal connus — pour préparer la transmission.

- **Apple — Contact légataire** : Réglages > [votre nom] > Connexion et sécurité. La personne aura besoin de la **clé d'accès** générée ce jour-là **et** d'un acte de décès. Il faut donc imprimer cette clé et la lui remettre.[^q45-apple]
- **Google — Gestionnaire de compte inactif** : ce qui se passe après une période d'inactivité que vous choisissez (contacts prévenus, données transmises, suppression).
- **Facebook — Contact légataire** : compte de commémoration ou suppression.
- **Microsoft** : pas d'équivalent simple ; démarche à faire par les ayants droit.
- **Gestionnaire de mots de passe** : plusieurs proposent un **accès d'urgence**, accordé à un proche après un délai si vous ne vous y opposez pas.

**Le coffre papier minimal** : un document — chez un notaire, dans un coffre, ou chez un proche de confiance — contenant le strict nécessaire pour qu'une personne de confiance puisse intervenir en cas d'incapacité ou de décès. On y met la **liste** des comptes essentiels, sans les mots de passe, et les contacts utiles (employeur, banque, mutuelle, opérateur). Le mot de passe maître et les codes de secours vont dans une **enveloppe scellée à part**. Ajouter le code du téléphone, souvent la première chose dont les proches ont besoin.

Ce document mérite autant de soin qu'un testament. C'en est un, de fait, pour votre vie numérique.

**Le testament numérique** : la loi française reconnaît le droit de définir des directives concernant la conservation, l'effacement, et la communication des données après le décès (article 85 de la loi Informatique et Libertés modifiée). Elles se donnent auprès de chaque service, ou de façon générale. En pratique, les consigner chez un notaire est le plus simple. Sans directives, les héritiers gardent certains droits, dont celui de faire fermer les comptes.[^q45-cnil]

Certains gestionnaires de mots de passe proposent enfin un **accès d'urgence** : un proche désigné demande l'accès, et l'obtient après un délai si vous ne vous y opposez pas. C'est utile en cas d'hospitalisation, bien avant la question du décès.

**Le geste minimum**, même sans formaliser : informer une personne de confiance qu'il existe un gestionnaire de mots de passe, où les codes de récupération sont stockés, et qui prévenir en cas d'urgence. Cette conversation de 5 minutes peut épargner des semaines de difficultés à vos proches.

## 45.4 Maintenir : la cybersécurité comme habitude, pas comme projet

La sécurité n'est pas un projet qui se termine. Les comptes évoluent, les outils changent, les menaces se transforment. L'entretien demande peu de temps, à condition d'avoir une date.

**Chaque trimestre**, cinq minutes suffisent : sessions actives, appareils liés, abonnements, et le disque de sauvegarde que l'on branche, puis que l'on débranche.

**Chaque année**, un quart d'heure : comptes critiques, contacts de récupération, codes imprimés, contact légataire, partages cloud. En profiter pour restaurer réellement un fichier. Une sauvegarde que l'on n'a jamais testée n'est qu'un espoir.

**Après un événement** enfin, sans attendre la date prévue : séparation, déménagement, changement d'opérateur ou d'employeur, fuite de données.

Le piège inverse : la sur-paranoïa qui paralyse. Si la cybersécurité personnelle devient une charge mentale qui empêche d'utiliser le numérique sereinement, c'est qu'elle est mal calibrée. Le but : un cadre qui rend le numérique plus serein, pas plus stressant.

> **🔵 Lina — Épilogue :** 6 mois après le début du cours. Gestionnaire de mots de passe (Bitwarden), authentification forte sur les 8 comptes critiques (TOTP pour email/cloud/gestionnaire/FranceConnect/Ameli/impôts/messagerie ; validation par l'app bancaire pour la banque), iPhone et MacBook chiffrés et à jour, Find My activé, codes de récupération imprimés chez ses parents, sauvegarde trimestrielle sur disque externe, profil Instagram en privé, partages Google Drive nominatifs, mot de sécurité familial convenu avec sa mère, et contact légataire Apple désigné. Elle n'est pas devenue paranoïaque — elle a construit des habitudes. Le jour où elle reçoit un faux appel de sa banque, elle raccroche, rappelle le vrai numéro, et signale la tentative. 30 secondes. Zéro dégât. La méthode a remplacé la vigilance vague — et c'est ce qui change tout.

[^q45-apple]: Apple, [Ajouter un contact légataire](https://support.apple.com/fr-fr/102631).
[^q45-cnil]: CNIL, [Mort numérique : quels sont vos droits ? Quels sont les droits des héritiers ?](https://www.cnil.fr/fr/mort-numerique-effacement-informations-personne-decedee).

---

> ### 🟦 Réflexes — Fin de Partie VIII
>
> **À configurer** :
> - Plan de réaction écrit : numéros opposition SIM/banque, ordre des actions, IMEI
> - Contact légataire Apple / Gestionnaire de compte inactif Google
> - Coffre papier minimal chez un proche de confiance ou notaire
> - Revue annuelle planifiée (date dans l'agenda)
>
> **À éviter** :
> - Réinitialiser un téléphone sans l'avoir retiré de son compte Apple/Google avant de le vendre
> - Retirer de son compte un téléphone **volé**
> - Vendre un appareil après un simple formatage rapide
> - Confier son vrai mot de passe à un SAV
> - Restaurer la sauvegarde d'un appareil suspecté compromis
> - Payer pour « récupérer » de l'argent ou un compte perdu
>
> **À vérifier** :
> - Localisation à distance toujours active et fonctionnelle
> - Sessions actives sur les comptes critiques (trimestriel)
> - Partages cloud actifs (semestriel)
> - Vous savez où sont vos codes de récupération MFA
> - Une personne de confiance sait où trouver l'essentiel en cas d'urgence
>
> **Si quelque chose arrive** :
> - Compte compromis → mot de passe → email maître → sessions → MFA → réglages → comptes liés
> - Téléphone perdu/volé → verrouiller à distance → SIM → banque → email → sessions → plainte
> - Fraude bancaire → opposition immédiate → contestation écrite → plainte → médiateur si refus
> - Doute → 17Cyber

---
