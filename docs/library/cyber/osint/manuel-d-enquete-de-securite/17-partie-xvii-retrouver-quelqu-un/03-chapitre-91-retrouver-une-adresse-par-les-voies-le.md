---
title: Chapitre 91 — Retrouver une adresse par les voies légales
source: Cyber/02 OSINT/Méthode & enquête/Manuel d'enquête de sécurité.md
note: Manuel d'enquête de sécurité
up:
- - Manuel d'enquête de sécurité
  - ../index.md
- - Partie XVII — Retrouver quelqu'un
  - index.md
---

Un ancien client a déménagé sans payer. Un salarié parti doit recevoir un rappel de salaire. Une caisse de retraite cherche l'un de ses assurés. Aucun de ces cas ne justifie une filature. Tous possèdent une solution, et la plus rapide est presque toujours **d'écrire**.

## 91.1 La logique : du connu vers l'inconnu

La recherche d'adresse, *skip tracing* en anglais, suit un ordre. On part de la dernière adresse **certaine**, puis on avance d'un déplacement à la fois. Celui qui saute directement au nom dans un moteur de recherche trouve trois homonymes et choisit celui qui l'arrange.

On dresse une ligne pour chaque adresse : à partir de quand, jusqu'à quand, selon quelle source, vérifiée par quoi. Une adresse sans date ne vaut rien. Beaucoup de bases commerciales montrent comme « actuelle » une adresse quittée depuis cinq ans.

## 91.2 Le modèle du fisc américain

L'administration fiscale américaine publie la procédure que ses agents suivent pour retrouver un contribuable. C'est l'une des plus détaillées au monde.[^t4-irm2] Elle repose sur une idée que l'on peut généraliser : **l'effort dépend de l'enjeu**.

Avant de classer un dossier « introuvable », l'agent doit au minimum écrire à la dernière adresse, téléphoner aux numéros connus, se déplacer pour observer l'extérieur du lieu, interroger les outils de recherche, contacter les organismes qui versent de l'argent à la personne et relire sa dernière déclaration. Au-delà d'un certain montant s'ajoutent une demande à la poste, les immatriculations, les registres immobiliers et l'emploi. Plus haut encore : licences professionnelles, passeport, comptes à l'étranger, puis rapport de crédit. Les montants des seuils sont masqués dans la version publique. L'annexe R donne la liste.

Trois remarques du manuel ont une portée générale.

**Les factures suivent les gens.** Celui qui évite ses créanciers n'avertit pas toujours la poste. Il transfère pourtant son contrat d'électricité. L'administration peut demander l'information au fournisseur, au besoin par un acte contraignant. Un particulier ne le peut pas.

**La base n'est pas la preuve.** Si tous les fichiers disent que la personne habite là, mais que la maison est vide, c'est la maison qui a raison.

**On ne se connecte pas.** Les agents peuvent lire ce qui est public sur les réseaux sociaux. Ils n'y publient pas et n'y interagissent pas à titre officiel.

## 91.3 En France : qui obtient l'adresse, et comment

| Situation | Voie | Ce que l'on obtient |
|---|---|---|
| On possède un jugement ou un autre titre exécutoire | Commissaire de justice, article L. 152-1 du code des procédures civiles d'exécution | L'adresse, l'employeur, les immeubles ; les administrations doivent répondre |
| On n'a pas encore de titre | Commissaire de justice pour délivrer un acte | Des recherches de sa part ; l'accès aux administrations à ce stade est discuté par les cours d'appel |
| La personne reste introuvable | Procès-verbal de recherches | Le procès peut continuer malgré l'absence d'adresse |
| La personne dirige une société | Registre des entreprises | L'adresse de l'entreprise ; depuis août 2025, l'adresse personnelle peut être masquée à la demande du dirigeant |
| On veut savoir si la personne est en vie | Mairie de naissance | Un extrait d'acte de naissance sans filiation, ouvert à tous, qui mentionne un éventuel décès |
| Famille séparée par une guerre, une catastrophe, une migration | Croix-Rouge, rétablissement des liens familiaux | Une recherche gratuite et confidentielle |
| Héritier | Notaire, puis généalogiste | Une recherche avec mise en relation |

La première ligne est la plus puissante. La loi oblige les administrations et les organismes publics à communiquer trois informations au commissaire de justice chargé de l'exécution, **à l'exclusion de toute autre**.[^t4-cpce] Il peut aussi interroger le fichier des comptes bancaires. Un créancier qui passe des semaines à fouiller Internet ferait mieux d'obtenir son titre.

La cinquième ligne est la plus utile aux familles.[^t4-vivant] L'Insee publie en outre les fichiers des décès depuis 1970, utiles pour s'orienter, mais sans valeur de preuve.

## 91.4 Vérifier une adresse

Une adresse trouvée n'est pas une adresse vérifiée. On la range sur une échelle.

| Niveau | Ce que l'on a | Ce que l'on écrit |
|---|---|---|
| 0 | Une base commerciale, un vieil annuaire | « Adresse possible » |
| 1 | Deux sources indépendantes et datées | « Adresse probable au … » |
| 2 | Un courrier recommandé signé, un acte remis | « Adresse vérifiée le … » |
| 3 | La personne la confirme elle-même | « Adresse confirmée par l'intéressé le … » |

Le niveau 1 cache un piège : deux bases qui achètent leurs données au même fournisseur ne forment qu'une source. Le chapitre 19 l'appelle la fausse confirmation.

## 91.5 Un cas complet

L'histoire est fictive. **Hélio Pompes**, une PME, doit 1 840 euros à un ancien salarié, **Yannick Prigent**, à la suite d'une erreur de paie. Le chèque est revenu : « destinataire inconnu à l'adresse ».

*Lundi.* L'assistante réunit ce que l'entreprise possède légitimement : dernière adresse, téléphone, adresse électronique, date de naissance. Elle note le motif : **payer une somme due**.

*Lundi après-midi.* Elle écrit à l'adresse électronique et appelle le numéro. Le numéro n'est plus attribué. Le message ne revient pas en erreur.

*Mercredi.* Elle envoie un courrier simple à l'ancienne adresse, avec la mention « faire suivre ». Un contrat de réexpédition est parfois en cours : la lettre arrivera sans que la poste révèle quoi que ce soit.

*La semaine suivante.* Pas de réponse. Elle demande à deux anciens collègues : « Pourriez-vous lui transmettre ce message ? Nous lui devons de l'argent. » Elle ne demande **pas** l'adresse. Un collègue transmet.

*Deux jours plus tard.* Yannick appelle. L'assistante ne donne aucun détail avant d'avoir vérifié son identité : date d'embauche, dernier service. Il envoie un relevé bancaire à son nom par le canal habituel. Le virement part, avec un bulletin rectifié.

Personne n'a jamais cherché le domicile de Yannick. L'objectif n'était pas de le localiser. Il était de **le joindre**. Dans la moitié des demandes d'adresse, ces deux verbes ont été confondus.

## 91.6 Les raccourcis interdits

| Raccourci | Pourquoi on ne le prend pas |
|---|---|
| Appeler un organisme en se faisant passer pour la personne | Usurpation d'identité, collecte déloyale |
| Demander un service à un ami policier, postier ou employé de banque | Violation du secret, délit pour les deux |
| Acheter une fiche issue d'une fuite de données | Recel et traitement illicite |
| Créer un faux profil pour entrer en contact | Collecte déloyale |
| Envoyer un lien qui enregistre la position ou l'adresse IP | Collecte déloyale, et résultat très imprécis |
| Poser une balise, demander un « bornage » privé | Délit, voir le chapitre 93 |

Aucun professionnel sérieux ne les propose. Celui qui promet « l'adresse sous vingt-quatre heures, sans question » vend l'un d'eux.

## 91.7 Exercice

**Mission.** Une crèche associative fictive doit rembourser une caution de 300 euros à une famille partie sans laisser d'adresse. Une bénévole propose de chercher les enfants sur les réseaux sociaux. Rédigez une procédure en quatre étapes et répondez à la bénévole.

**Corrigé.** (1) Message aux coordonnées connues. (2) Courrier simple « faire suivre » à l'ancienne adresse. (3) Message transmis par une personne qui les connaît, sans demander l'adresse. (4) À défaut, conservation de la somme et de la trace des recherches pendant la durée prévue par la loi. À la bénévole : on ne recherche pas des enfants pour 300 euros. Le procédé révélerait leur école et leurs habitudes, sans rapport avec l'objectif. **Grille :** objectif « joindre », 40 % ; refus motivé, 30 % ; trace des recherches, 30 %.

[^t4-irm2]: *Internal Revenue Manual*, [5.1.18](https://www.irs.gov/irm/part5/irm_05-001-018r) et [5.16.1.2.1, « Unable to Locate and Unable to Contact »](https://www.irs.gov/irm/part5/irm_05-016-001r), mars 2025.
[^t4-cpce]: Texte de l'[article L. 152-1 du code des procédures civiles d'exécution](https://kohenavocats.fr/2024/12/22/article-l152-1-du-code-des-procedures-civiles-dexecution/), reproduit par un cabinet d'avocats, avec un lien vers la version officielle. Sur l'adresse des dirigeants : décret n° 2025-840 du 22 août 2025.
[^t4-vivant]: Service public et ministère de la Justice, [*Comment savoir si une personne perdue de vue est encore en vie ?*](https://www.justice.fr/fiche/savoir-personne-perdue-vue-encore-vie) ; Croix-Rouge française, [*Rétablissement des liens familiaux*](https://www.croix-rouge.fr/retablissement-des-liens-familiaux) ; Insee, [*Fichiers des personnes décédées depuis 1970*](https://www.insee.fr/fr/information/4190491).
