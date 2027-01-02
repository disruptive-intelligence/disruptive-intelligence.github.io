---
title: Chapitre 53 — Investigation économique
source: Cyber/01 CTI & renseignement/Influence & intelligence économique/Intelligence économique — Tome III, Protéger et conquérir.md
note: Intelligence économique — Tome III, Protéger et conquérir
up:
- - Intelligence économique — Tome III, Protéger et conquérir
  - ../index.md
- - 'Partie VII — Protéger : garder ce qui a de la valeur'
  - index.md
---

fraude, compliance et IE défensive

L'investigation défensive s'ouvre sur un soupçon : un salarié détourne du savoir-faire, un partenaire contourne des sanctions, une fuite est constatée. Elle vise à établir les faits avant de décider, et avant de saisir les autorités si nécessaire. Mal menée, elle fait plus de dégâts que la fuite.

## 53.1 La leçon Renault

L'affaire Renault devrait être racontée à tous ceux qui prennent leurs fonctions dans la sécurité d'une entreprise.

En **janvier 2011**, trois cadres dirigeants sont mis à pied puis licenciés, accusés d'espionnage sur la voiture électrique. Le dossier repose sur une dénonciation anonyme et sur une « source » que le service de sécurité refuse de nommer. En **mars 2011**, l'accusation s'effondre. La direction présente ses excuses, et le numéro deux du groupe y laissera son poste. En **mars 2024**, l'ancien salarié de la sécurité qui vendait ces « informations » est condamné pour **escroquerie** à trois ans de prison, dont un ferme.[^ie-renault]

Les **fautes de méthode** sont celles que ce cours cherche à éviter : une source unique, invérifiable et payée ; aucune hypothèse alternative ; une décision prise avant l'enquête ; des autorités prévenues trop tard. Une ACH de dix lignes (31.3) aurait posé la bonne question : et si la source mentait ?

## 53.2 Conduire l'enquête

Une enquête interne suit un ordre, et chaque étape protège la suivante :

1. **Cadrer** par écrit : les faits, le périmètre, qui est informé. Trois à cinq personnes, dont un juriste.
2. **Préserver** avant de comprendre : copies conformes, journaux, empreintes numériques. Voir le cours Forensic.
3. **Ne pas alerter** le suspect, ni modifier son poste.
4. **Tester les explications innocentes** : erreur, usage toléré, compte partagé.
5. **Entendre** la personne en fin d'enquête, avec ses droits.
6. **Décider** : clore, sanctionner, porter plainte. Et corriger la faille.

La quatrième étape est celle que l'on saute le plus volontiers. Elle protège pourtant l'entreprise autant que le salarié : une accusation qui s'effondre devant le conseil de prud'hommes coûte plus cher que quelques jours de vérification.

**Quand appeler l'État ?** Dès qu'un intérêt étranger est plausible, et **avant** toute confrontation. L'interlocuteur est la DGSI, ou la DRSD si l'activité touche la défense. Une confrontation prématurée ne prévient pas seulement le salarié : elle prévient aussi celui pour qui il travaille.

## 53.3 Ce que l'entreprise peut faire, et ne pas faire

L'employeur a un pouvoir de contrôle, encadré par le droit du travail, le RGPD et le secret des correspondances. Voici les situations les plus courantes :

| Acte | Règle |
|---|---|
| Ouvrir un fichier du poste professionnel | Permis : il est présumé professionnel |
| Ouvrir un dossier marqué « personnel » | Seulement en présence du salarié ou après l'avoir appelé, sauf risque particulier |
| Lire sa messagerie **personnelle** | Interdit, même ouverte sur le poste de l'entreprise |
| Exploiter les journaux de connexion | Possible, si les règles d'information et de protection des données sont respectées |
| Filmer ou géolocaliser en secret | Illicite en principe |
| Fouiller un sac, un vestiaire | Très encadré ; jamais de force |
| Mandater un enquêteur | Un professionnel **agréé** (CNAPS), avec un contrat et des moyens licites |
| Sanctionner | Engager la procédure dans les **2 mois** suivant la connaissance des faits |

Deux évolutions sont à connaître. D'abord, **la preuve déloyale n'est plus écartée d'office** au civil. Depuis un arrêt du 22 décembre 2023, le juge peut l'admettre si elle est **indispensable** et l'atteinte proportionnée.[^ie-preuve] Ce n'est pas une permission : l'acte reste une faute, parfois un délit, et l'admission de la preuve n'efface pas la responsabilité de celui qui l'a obtenue.

Ensuite, **le lanceur d'alerte est protégé**. Avant de chercher « la fuite », il faut vérifier qu'il ne s'agit pas d'un signalement légitime. Traquer l'auteur d'une alerte justifiée transforme un problème interne en affaire publique.

## 53.4 La conformité, versant préventif

La conformité est l'autre face de l'investigation. Elle évite d'avoir à enquêter, et elle retire à l'adversaire une prise juridique.

Sur les **sanctions**, il s'agit de filtrer clients, banques et navires, et surtout de surveiller les **réexportations** par un pays tiers. Un client nouveau, dans un pays voisin d'un pays sous embargo, qui commande soudain de gros volumes, mérite une question.

Sur le **double usage**, le piège est l'immatériel. Une technologie s'exporte aussi par courriel, par un partage de fichiers ou par une assistance technique. Les composites de haute performance figurent dans les listes européennes (règlement 2021/821), et beaucoup d'ingénieurs l'ignorent.

L'**anticorruption**, enfin, porte sur les intermédiaires, les cadeaux et les invitations. L'agent commercial payé au pourcentage dans un pays à risque reste la situation à surveiller en premier.

> **📋 SENTINELLE — Épisode 12 : négligence ou approche ciblée ?**
>
> Camille ouvre une enquête sur Houston, avec un juriste, sans accuser Philippe.
>
> - **Négligence ?** Aucun brief avant départ, aucune relecture de la présentation. La faute est d'abord celle de l'organisation.
> - **Approche ciblée ?** Le « professeur » existe. Son laboratoire est financé par GlobalComposites. Il a posé la même question à un autre exposant.
> - **Complicité ?** Rien ne l'indique. Philippe a tout déclaré et remis la carte.
>
> **Conclusion :** approche ciblée, probable ; négligence collective, certaine ; intention de Philippe, écartée. Il ne sera pas sanctionné. Il présentera lui-même le cas aux équipes : le lendemain, deux ingénieurs signalent des approches qu'ils avaient tues.

[^ie-renault]: Le Journal de l'automobile, [L'affaire des faux espions de Renault se solde par des peines de prison](https://journalauto.com/constructeurs/laffaire-des-faux-espions-de-renault-se-solde-par-des-peines-de-prison/), mars 2024.
[^ie-preuve]: CMS Francis Lefebvre, [La preuve obtenue de manière déloyale est désormais recevable, sous conditions](https://cms.law/en/fra/legal-updates/revirement-de-jurisprudence-la-preuve-obtenue-de-maniere-deloyale-est-desormais-recevable-mais-dans-certaines-conditions), sur l'arrêt d'assemblée plénière du 22 décembre 2023.
