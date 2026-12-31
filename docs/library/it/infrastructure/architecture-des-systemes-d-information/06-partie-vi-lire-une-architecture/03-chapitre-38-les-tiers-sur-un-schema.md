---
title: Chapitre 38 — Les tiers sur un schéma
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - ../index.md
- - PARTIE VI — Lire une architecture
  - index.md
---

## 38.1 Ce qui n'est pas chez vous et vous concerne

Un **service en ligne** apporte une fonction sans infrastructure ; en échange, vous voyez peu de choses et ne maîtrisez pas sa disponibilité. Un **prestataire d'infogérance** apporte des compétences et une astreinte, contre des accès d'administration à votre système. Un **partenaire connecté** permet un échange automatisé, par un chemin d'entrée dont vous ne maîtrisez pas l'autre extrémité. Un **fournisseur de composants** vous livre du logiciel intégré à vos produits, avec les vulnérabilités qu'il contient. Un **fournisseur d'identité externe** simplifie l'authentification, et place une dépendance essentielle hors de vos mains.

Ces tiers sont devenus un chemin d'attaque à part entière. Fin 2020, des attaquants ont glissé un code malveillant dans une mise à jour du logiciel de supervision SolarWinds Orion, distribuée à des milliers d'organisations. En 2021, l'outil d'administration Kaseya VSA, utilisé par des prestataires, a servi à propager un rançongiciel chez leurs clients. Aucun schéma de ces victimes ne montrait ces chemins.

## 38.2 Comment on les représente

On rencontre trois représentations. Le **nuage** dit honnêtement que l'on ne détaille pas, mais n'apprend presque rien. La **boîte noire** ne prétend pas décrire l'intérieur ; elle documente l'interface, le sens du flux et la nature de l'authentification. L'**omission**, très fréquente, consiste à ne rien dessiner.

![Un prestataire représenté par une boîte noire dont seule l'interface est décrite](../../../../assets/architecture-des-systemes-d-information-ch38-boite-noire.svg){ width="742" }

*Une boîte noire bien documentée : l'interface, le sens et l'authentification.*

La boîte noire est la plus utile, car elle documente ce qui compte.

## 38.3 Les trois questions à poser à tout tiers

1. **Que peut-il atteindre chez nous ?** Un flux entrant, un accès d'administration, ou rien.
2. **Que pouvons-nous faire s'il tombe ?** Rien, fonctionner en mode dégradé, ou continuer seuls.
3. **Comment s'authentifie-t-il, et qui peut révoquer cet accès ?** Quelqu'un le pourrait-il en urgence, un dimanche ?

La troisième est celle que l'on oublie. Un accès de prestataire créé en 2018 fonctionne parfois encore en 2026, et personne ne sait qui a le pouvoir de le couper.

### Exemple — trois tiers, trois réponses

HELIOMED pose ces questions à trois de ses tiers. L'**éditeur de la paie en ligne** ne peut rien atteindre à l'intérieur ; s'il tombe en fin de mois, on sait verser un acompte ; ses comptes se coupent dans son propre portail. Le **mainteneur de la climatisation** atteint une passerelle dans le segment du bâtiment ; s'il tombe, rien ne s'arrête ; mais son accès est un boîtier 4G que personne n'avait déclaré. L'**infogérant** atteint tous les postes ; s'il tombe, le support s'arrête ; et ses quatorze comptes sont dans l'annuaire, dont trois appartiennent à des personnes qui ont quitté l'entreprise.

Le plus dangereux n'est donc pas forcément le plus gros. Le plus mal connu mérite d'être traité en premier.

## 38.4 Le cas du prestataire d'infogérance

C'est l'un des tiers les plus puissants et les moins représentés. Il possède des comptes d'administration sur vos serveurs : une compromission chez lui peut devenir une compromission chez vous. Il utilise des postes hors de votre inventaire et de votre supervision. Il dispose souvent d'un accès distant permanent. Et sa connaissance de votre architecture dépasse parfois la vôtre.

Sur un schéma, il apparaît au mieux comme un nuage à côté du pare-feu. Sa position réelle est *au cœur de la zone d'administration*. C'est l'un des écarts les plus importants entre l'architecture dessinée et l'architecture réelle.

### Contrainte et coût

L'infogérance apporte des compétences sans recrutement, une présence à toute heure et un coût prévisible. Elle crée des accès privilégiés hors de votre maîtrise, une dépendance à la sécurité d'un tiers et une surface d'attaque absente des schémas.

### Trois tailles — les tiers

Atelier Martin a un prestataire local, avec un accès permanent et aucune traçabilité : c'est son plus grand risque, après l'atelier. HELIOMED confie à un infogérant le parc bureautique et le support, avec un accès par le rebond. Novaris a plusieurs prestataires, avec des accès nominatifs et des sessions enregistrées, parce que ses propres clients exigent cette traçabilité par contrat.

### Vocabulaire de réunion

| Ce que vous entendrez | Ce que la personne veut dire | À vérifier |
|---|---|---|
| « C'est géré par le presta » | Un tiers exploite le composant | Avec quels accès ? Qui les révoque ? |
| « C'est dans le contrat » | Une clause existe | Que dit-elle des journaux, des incidents et de la fin de contrat ? |
| « Le partenaire tire les données » | Il initie la connexion | Par où entre-t-il ? Que voit-il d'autre ? |

---
