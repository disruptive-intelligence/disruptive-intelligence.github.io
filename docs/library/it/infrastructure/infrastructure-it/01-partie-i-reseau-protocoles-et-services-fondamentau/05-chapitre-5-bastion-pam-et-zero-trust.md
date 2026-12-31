---
title: Chapitre 5 — Bastion, PAM et Zero Trust
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Infrastructure IT.md
note: Infrastructure IT
up:
- - Infrastructure IT
  - ../index.md
- - Partie I — Réseau, protocoles et services fondamentaux
  - index.md
---

Le **bastion/jump host** est un serveur renforcé, placé dans la zone d'administration, qui sert de point de passage obligatoire pour accéder aux serveurs internes. Principe : l'admin se connecte au bastion, puis du bastion vers le serveur cible (SSH ProxyJump — ssh -J bastion user@serveur_interne). Les serveurs cibles n'acceptent les connexions que depuis le bastion. Le bastion enregistre toute l'activité (commandes tapées avec horodatage, vidéo de session rejouable pour l'audit, fichiers transférés loggés). Comptes nominatifs obligatoires (pas de compte « admin » partagé — traçabilité individuelle). MFA obligatoire sur le bastion.

Le **PAM** (Privileged Access Management) est la solution de gestion des accès privilégiés : coffre-fort de mots de passe (stockage chiffré des credentials des comptes à privilèges), rotation automatique (les mots de passe sont changés après chaque utilisation), enregistrement de sessions (toutes les sessions privilégiées sont enregistrées), et injection de credentials (l'admin ne connaît pas le mot de passe root — le PAM l'injecte automatiquement). Solutions : CyberArk, Wallix, BeyondTrust, Delinea, Teleport, Apache Guacamole (open source).

**Zero Trust vs périmétrique :** le modèle périmétrique traditionnel (intérieur = sûr, extérieur = dangereux — le firewall est la frontière ; problème : une fois à l'intérieur, mouvement latéral facile) cède la place au Zero Trust (ne jamais faire confiance, toujours vérifier — chaque accès est authentifié et autorisé même depuis le LAN ; MFA, micro-segmentation, vérification continue, context-aware access).

## Le poste de l'administrateur, le maillon oublié

Un bastion enregistre tout et impose une double authentification. Mais si l'administrateur s'y connecte depuis l'ordinateur qui lui sert à lire ses courriels, un programme installé sur ce poste voit son écran et ses frappes, et peut utiliser la session déjà ouverte. Le bastion enregistre alors fidèlement les actions de l'attaquant, sous le nom de l'administrateur.

![Pyramide à trois niveaux : domaine, serveurs, postes, chacun avec ses propres comptes et postes d'administration](../../../../assets/infrastructure-it-administration-en-niveaux.webp)

*L'administration en niveaux : chaque compte n'administre que son étage, depuis un poste dédié. Schéma : [ANSSI, La remédiation du tier 0 Active Directory](https://messervices.cyber.gouv.fr/documents-guides/20231218_Volet_technique_cyberattaquesetremediation_a5_v1h.pdf), [Licence ouverte 1.0](https://www.etalab.gouv.fr/licence-ouverte-open-licence/), recadré.*

C'est pour cela que l'on parle de poste d'administration dédié. Il ne reçoit pas de courrier, ne navigue pas librement et n'accepte que les logiciels prévus. Certaines équipes utilisent deux machines, d'autres une machine d'administration sur laquelle la bureautique tourne à distance. L'inverse, administrer à distance depuis le poste bureautique, ne protège pas, car c'est la machine la plus exposée qui contrôle l'autre.

## Prévoir le jour où le coffre ne répond plus

Quand tous les mots de passe d'administration sont dans un coffre, la panne du coffre devient une panne de tout. Le cas le plus gênant est circulaire : le coffre tourne sur une machine virtuelle, il faut réparer l'hyperviseur, et le mot de passe de l'hyperviseur est dans le coffre.

On prévoit donc quelques comptes de secours, avec des mots de passe longs conservés hors ligne, dans une enveloppe scellée ou un coffre physique. Leur usage déclenche une alerte, car en temps normal personne ne s'en sert. Ils sont essayés une ou deux fois par an. Une procédure de secours jamais essayée finit toujours par contenir une erreur, et on la découvre au pire moment.

## Zero Trust, une direction plutôt qu'un produit

Aucune boîte à acheter ne rend une entreprise « Zero Trust ». L'expression décrit une façon de décider : l'accès dépend de la personne, de l'état de son appareil et de ce qu'elle demande, et non de l'endroit où elle est branchée. On peut avancer par petits pas utiles, en commençant par la messagerie et l'administration.

Le modèle ne supprime pas le réseau pour autant. Un automate ne sait pas présenter une identité forte, et un vieux logiciel métier non plus. Pour eux, l'isolement reste la meilleure protection. Et tout ce système repose désormais sur le fournisseur d'identité : s'il tombe, plus personne ne travaille, et s'il est compromis, toutes les décisions deviennent fausses. La confiance n'a pas disparu, elle s'est concentrée.

---
