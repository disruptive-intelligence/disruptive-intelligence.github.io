---
title: Chapitre 83 — Diffusion Restreinte et secret de la défense nationale
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome IV, Maîtriser les réglementations.md
note: GRC — Tome IV, Maîtriser les réglementations
up:
- - GRC — Tome IV, Maîtriser les réglementations
  - ../index.md
- - Partie XIII — État, défense et santé
  - index.md
---

Une PME d'usinage reçoit un plan par courriel. En bas de page figure « Diffusion Restreinte ». L'assistante l'imprime, l'enregistre sur le partage commun et le transfère au sous-traitant qui fait le traitement de surface. Elle a agi vite et bien, selon les habitudes de la maison. Elle vient de faire trois erreurs.

## 83.1 Deux mondes qu'il ne faut pas confondre

La **Diffusion Restreinte** est une mention de protection. Elle signale une information sensible, qui ne doit pas sortir du cercle de ceux qui en ont besoin. Ce n'est **pas** un niveau de classification.

Le **secret de la défense nationale** est une classification. Depuis le 1er juillet 2021, il comporte deux niveaux : **Secret** et **Très Secret**. Les anciens termes, comme « Confidentiel Défense », se rencontrent encore sur des documents anciens. L'instruction générale interministérielle n° 1300 en fixe les règles[^c83-igi].

| | Diffusion Restreinte | Secret, Très Secret |
|---|---|---|
| Nature | Mention de protection | Classification |
| Texte principal | II 901 | Code de la défense, code pénal, IGI 1300 |
| Accès | Besoin d'en connaître, information sur les règles | Habilitation **et** besoin d'en connaître |
| Systèmes | Homologués, conformes à l'II 901 | Homologués, physiquement très protégés, règles propres à chaque niveau |
| En cas de faute | Sanctions disciplinaires ou contractuelles, et selon le cas pénales | Délit de compromission, même par négligence |

## 83.2 Le besoin d'en connaître

Cette expression domine tout le reste. Être habilité ne donne pas le droit de lire. Il faut aussi que la mission l'exige. Un ingénieur habilité au niveau Secret n'a pas à consulter le dossier de son voisin, même par curiosité professionnelle.

Le réflexe à acquérir tient en une question polie : « En avez-vous besoin pour votre travail ? » Celui qui la pose n'insulte personne. Celui qui s'en vexe n'a pas compris le métier.

## 83.3 Traiter de la Diffusion Restreinte dans une entreprise

L'**instruction interministérielle n° 901**, de janvier 2015, encadre les systèmes qui traitent cette information. L'ANSSI l'accompagne d'un guide d'architecture[^c83-901]. L'idée directrice est simple : **séparer**.

Une petite entreprise choisit souvent entre trois organisations. Un **poste isolé**, sans réseau, dans un bureau fermé. C'est rustique et suffisant pour quelques plans. Un **petit réseau dédié**, avec des postes qui ne servent qu'à cela. Un **système complet**, relié à celui du donneur d'ordre par des moyens agréés.

Les échanges passent par des solutions de chiffrement que l'ANSSI a **agréées** pour cet usage. Un fichier compressé avec un mot de passe ne convient pas, un service de partage grand public non plus. Le système est homologué avant d'être utilisé (chapitre 85). Le maintien de ces règles est vérifié par le client, l'État ou un auditeur qualifié.

L'assistante du début aurait dû enregistrer le plan sur le poste dédié, vérifier que le sous-traitant avait les moyens de le recevoir, et prévenir l'officier de sécurité que le client avait utilisé un courriel ordinaire. Car la première erreur, c'est le client qui l'a commise.

## 83.4 Travailler avec du classifié

Une entreprise n'accède à une information classifiée que dans le cadre d'un contrat qui le prévoit. Elle est **habilitée** en tant que personne morale, ses locaux sont évalués, et chaque personne concernée l'est individuellement. Une enquête administrative précède la décision. Elle prend des mois. On ne promet donc pas une équipe habilitée pour lundi.

L'**officier de sécurité** est le point d'entrée obligatoire. Il tient les habilitations, organise les formations, autorise les déplacements de documents, signale les incidents. Un RSSI ne s'improvise pas dans ce rôle et ne décide pas à sa place.

La compromission est un délit. Le code pénal la punit de peines qui vont, selon les cas, de trois à sept ans d'emprisonnement[^c83-penal]. Elle peut résulter d'une imprudence. En pratique, celui qui constate une anomalie s'arrête, ne touche à rien, ne copie rien et appelle l'officier de sécurité. Supprimer un message reçu par erreur semble prudent. Cela détruit en fait la trace nécessaire à l'évaluation.

## 83.5 D'autres secrets à ne pas mélanger

Le **potentiel scientifique et technique de la Nation** protège des savoirs et des laboratoires, avec des zones à régime restrictif. Le **secret des affaires** protège l'information de l'entreprise, si elle a pris des mesures pour la garder. Le **secret médical** et le **secret professionnel** ont leurs propres règles. Un document peut relever de plusieurs régimes. On applique alors toutes les protections, et on ne les remplace pas par une mention maison du type « Confidentiel Direction ».

[^c83-igi]: SGDSN et ANSSI, [IGI n° 1300 sur la protection du secret de la défense nationale](https://cyber.gouv.fr/igi1300/), arrêté du 9 août 2021 ; vie-publique.fr, [présentation de la réforme](https://www.vie-publique.fr/eclairage/281595-reforme-de-la-politique-de-protection-du-secret-de-la-defense-nationale).
[^c83-901]: ANSSI, [instruction interministérielle n° 901](https://cyber.gouv.fr/instruction-interministerielle-n901) du 28 janvier 2015.
[^c83-penal]: Code pénal, [articles 413-9 à 413-12](https://www.legifrance.gouv.fr/codes/id/LEGISCTA000006165357/).
