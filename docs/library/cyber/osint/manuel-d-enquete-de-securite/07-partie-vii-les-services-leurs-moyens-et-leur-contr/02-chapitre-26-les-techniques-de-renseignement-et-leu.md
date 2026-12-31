---
title: Chapitre 26 — Les techniques de renseignement et leur contrôle
source: Cyber/02 OSINT/Méthode & enquête/Manuel d'enquête de sécurité.md
note: Manuel d'enquête de sécurité
up:
- - Manuel d'enquête de sécurité
  - ../index.md
- - Partie VII — Les services, leurs moyens et leur contrôle
  - index.md
---

Écouter une conversation, localiser un téléphone, sonoriser une pièce ou pénétrer dans un ordinateur porte une atteinte grave à la vie privée. En France, seuls des services désignés par la loi peuvent le faire à titre préventif, pour des raisons limitées et sous contrôle. **Un employeur, un cabinet privé ou un particulier commettrait une infraction pénale.**

## 26.1 Les raisons admises

La loi du 24 juillet 2015 a donné un cadre d'ensemble à ces pratiques. L'article L. 811-3 du code de la sécurité intérieure énumère les intérêts qui peuvent justifier une technique de renseignement.

1. L'indépendance nationale, l'intégrité du territoire et la défense nationale.
2. Les intérêts majeurs de la politique étrangère et la prévention de toute forme d'ingérence étrangère.
3. Les intérêts économiques, industriels et scientifiques majeurs.
4. La prévention du terrorisme.
5. La prévention des atteintes à la forme républicaine des institutions et de certaines violences collectives.
6. La prévention de la criminalité et de la délinquance organisées.
7. La prévention de la prolifération des armes de destruction massive.

Une finalité propre concerne la sécurité des prisons. En dehors de cette liste, aucune demande n'est recevable. « Vérifier un candidat » n'y figure pas. Une enquête d'habilitation n'autorise donc pas, à elle seule, une écoute.

## 26.2 Le chemin d'une demande

```mermaid
flowchart TB
    A["Le service rédige<br/>une demande motivée"] --> B["Avis de la CNCTR<br/>24 h, ou 72 h en formation collégiale"]
    B --> C["Décision du Premier ministre"]
    C --> D["Mise en œuvre<br/>pour une durée limitée"]
    D --> E["Contrôle après coup<br/>par la CNCTR"]
    E -->|"irrégularité"| F["Recommandation,<br/>puis Conseil d'État"]
```


La **Commission nationale de contrôle des techniques de renseignement** examine chaque demande. Elle pose trois questions, que tout enquêteur pourrait faire siennes. La mesure est-elle **nécessaire** : existe-t-il un lien entre la personne et la menace invoquée ? Est-elle **proportionnée** : l'atteinte correspond-elle à l'enjeu ? Pour les techniques les plus intrusives, le renseignement pourrait-il être obtenu **autrement** ?

L'autorisation est limitée dans le temps : quatre mois au plus pour les techniques les moins intrusives, deux mois, voire trente jours, pour les autres. Le renouvellement exige une nouvelle justification.

## 26.3 Les chiffres, et comment les lire

En 2025, **25 332 personnes** ont été surveillées par au moins une technique, pour **100 813 demandes**. Les avis défavorables ont représenté **0,4 %** des demandes.[^t2-s2-cnctr]

Ces nombres invitent à trois erreurs. La première confond demandes et personnes : une même personne peut faire l'objet de plusieurs techniques, renouvelées plusieurs fois, ce qui explique environ quatre demandes pour une personne. La deuxième consiste à voir dans le faible taux de refus la preuve d'un contrôle de façade. La commission répond qu'il ne traduit ni une vigilance réduite ni une complaisance, notamment parce que des échanges ont lieu avec les services. Un critique répondra qu'un contrôleur commente ici son propre travail. Les deux remarques se défendent, et le chiffre seul ne tranche pas.

La troisième erreur porte sur les motifs. Si l'on compte les **personnes**, la criminalité organisée arrive en tête, avec environ trois personnes sur dix. Si l'on compte les **demandes**, le terrorisme domine, avec un tiers du total. Les deux phrases sont exactes. Celui qui n'en cite qu'une raconte la moitié de l'histoire.

## 26.4 L'algorithme

Depuis 2015, la loi autorise un traitement automatisé de données de connexion destiné à repérer des comportements révélateurs d'une menace. Il ne porte pas sur le contenu des communications. En mai 2026, la délégation parlementaire au renseignement indiquait que **huit** algorithmes avaient été mis en service depuis 2017, dont **six** fonctionnaient encore. Elle estimait que l'outil n'avait pas encore donné toute sa mesure.[^t2-s2-dpr] Selon elle, il ne peut être assimilé à une surveillance de masse. Des associations de défense des libertés soutiennent le contraire depuis l'origine. Le lecteur dispose ainsi des deux positions, et du chiffre qui permet d'en discuter.

## 26.5 Les droits d'une personne

Toute personne peut demander à la CNCTR de vérifier qu'elle n'est pas, ou n'a pas été, surveillée **irrégulièrement**. La demande se fait par courrier postal, avec les identifiants à contrôler et les justificatifs. La commission a reçu **105 réclamations** en 2025 et a répondu en vingt-sept jours en moyenne.

La réponse ne dira jamais si une surveillance existe. Elle indique que les vérifications ont été faites, « sans confirmer ni infirmer ». La formule frustre, et elle s'explique : une réponse claire à une personne non surveillée révélerait, par contraste, la surveillance des autres. Après cette démarche, une formation spécialisée du **Conseil d'État** peut être saisie. Elle a accès aux informations secrètes et peut ordonner la destruction de renseignements irrégulièrement recueillis.

Ce contrôle concerne seulement les techniques prévues par la loi. Il ne couvre ni les enquêtes judiciaires, qui ont leurs juges, ni la surveillance illégale d'un conjoint ou d'un employeur, qui relève d'une plainte.

## 26.6 Exercice

**Mission.** Un article affirme : « Un Français sur sept cents est sur écoute, et la commission de contrôle dit oui à tout. » Corrigez-le, à l'aide des chiffres du chapitre et d'une population d'environ 69 millions d'habitants.

**Corrigé.** Le rapport entre 69 millions et 25 332 donne environ une personne sur **2 700**, et non sur sept cents. On obtient à peu près sept cents en divisant la population par le nombre de **demandes** : l'auteur a confondu les deux. « Sur écoute » est inexact, car les techniques sont variées ; beaucoup portent sur des données de connexion. « Français » l'est également : les personnes surveillées ne sont pas toutes françaises. Enfin, 0,4 % d'avis défavorables ne signifie pas « oui à tout ». On peut écrire : « En 2025, environ une personne sur 2 700 a fait l'objet d'au moins une technique de renseignement ; la commission a rendu un avis défavorable pour quatre demandes sur mille, proportion que ses critiques jugent trop faible et qu'elle explique par ses échanges préalables avec les services. »

[^t2-s2-cnctr]: CNCTR, [10e rapport d'activité 2025](https://www.vie-publique.fr/files/rapport/pdf/303861.pdf), 2026.
[^t2-s2-dpr]: Délégation parlementaire au renseignement, communication sur le chiffrement et la technique de l'algorithme, mai 2026.
