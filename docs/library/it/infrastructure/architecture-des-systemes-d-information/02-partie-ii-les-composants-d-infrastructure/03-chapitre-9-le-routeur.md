---
title: Chapitre 9 — Le routeur
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - ../index.md
- - PARTIE II — Les composants d'infrastructure
  - index.md
---

## 9.1 À quoi ça sert

Le routeur fait communiquer des segments différents. Sans lui, deux segments coexistent sans se voir. Le niveau liaison ne sort pas du segment, comme l'a montré le préambule ; dès qu'on découpe un réseau, il faut donc un composant capable de faire passer un échange de l'un à l'autre.

Une formule distingue le routeur du composant suivant, et elle mérite d'être retenue :

> **Le routeur dit *où* ça va. Le pare-feu dit *si* ça a le droit.**

![Panneau de commande d'un processeur de messages d'interface, ancêtre du routeur conçu pour ARPANET](../../../../assets/architecture-des-systemes-d-information-imp-arpanet.webp)

*Le processeur de messages d'interface reliait les ordinateurs à ARPANET, à partir de 1969. Image : Erik Pitti, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:IMP_Control_Panel_%282370926497%29.jpg), [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/deed.fr).*

## 9.2 Comment il fonctionne, juste assez pour raisonner

Un paquet arrive avec une adresse de destination. Le routeur consulte sa table, qui contient des lignes du type « pour atteindre ce réseau, envoyer vers l'interface 2 ». Il ajuste quelques champs de transit et transmet. Le routeur suivant recommence.

Trois notions comptent en architecture. La **table de routage** décide du chemin ; une ligne manquante rend une zone injoignable sans qu'aucun filtre ne l'interdise. La **route par défaut** indique où envoyer ce qui n'est pas connu, généralement vers Internet. Le **chemin asymétrique**, enfin, désigne le cas où l'aller et le retour empruntent des routes différentes.

Cette dernière notion explique une famille entière d'incidents. Un pare-feu qui suit l'état des connexions doit voir l'aller *et* le retour. Si le retour passe ailleurs, il refuse un trafic pourtant légitime, et le diagnostic est difficile parce que chaque configuration, prise à part, paraît correcte.

### Exemple — une route oubliée

HELIOMED ajoute un segment pour ses nouveaux scanners de documents. Les scanners ont une adresse, les règles de pare-feu sont ouvertes, et pourtant rien n'arrive au serveur de fichiers. Le serveur, lui, répond bien aux postes. L'aller fonctionne : la demande parvient au serveur. C'est le *retour* qui se perd, parce que personne n'a dit au routeur du serveur où se trouve le nouveau segment, et qu'il renvoie les réponses vers Internet par la route par défaut. Quand un échange échoue sans qu'aucun refus n'apparaisse dans les journaux du pare-feu, pensez au chemin du retour.

### À reconnaître — BGP

**BGP** est le protocole par lequel des réseaux indépendants s'échangent des informations de joignabilité[^c9-bgp]. Chacun annonce les plages d'adresses que l'on peut atteindre par son intermédiaire, et applique ses propres politiques pour choisir parmi les chemins reçus. C'est ce qui fait tenir Internet.

À grande échelle, personne ne peut écrire à la main « pour joindre ce réseau, passer par ce routeur ». Et quand plusieurs chemins existent, il faut pouvoir choisir selon d'autres critères que la distance : un contrat, un coût, une préférence. BGP ne cherche donc pas simplement le plus court chemin ; les politiques comptent, et elles se décident de part et d'autre.

![Une organisation raccordée à deux opérateurs, avec BGP vers chacun d'eux](../../../../assets/architecture-des-systemes-d-information-ch09-bgp-deux-operateurs.svg){ width="668" }

*Deux opérateurs, et un choix de chemin de chaque côté.*

On rencontre BGP dans quatre contextes : quand une organisation a deux fournisseurs d'accès et veut choisir par où sortir et entrer ; quand elle s'interconnecte avec un opérateur ; dans les grands centres de données, pour le routage interne ; et sur les liaisons privées vers un fournisseur cloud, où les routes s'échangent souvent ainsi.

Ce que cela change est important : le chemin n'est plus déterminé par votre seule configuration. Une annonce erronée peut rendre une plage d'adresses injoignable ou détourner du trafic. Le 4 octobre 2021, une opération de maintenance a coupé le réseau interne de Facebook ; ses serveurs de noms ont alors retiré leurs annonces BGP, et le groupe entier a disparu d'Internet pendant environ six heures. Même les outils internes nécessaires à la réparation étaient touchés[^c9-fb]. BGP demande une compétence rare, et ses erreurs se voient à l'extérieur.

Quatre termes sont à reconnaître. L'**ASN** est le numéro d'un réseau autonome. Un **préfixe** est une plage d'adresses annoncée. L'**annonce de route** est le message qui la rend visible. Le **peering** est l'accord d'échange entre deux réseaux. Vous entendrez aussi parler de **RPKI**, un mécanisme qui permet de vérifier qu'un réseau a bien le droit d'annoncer un préfixe.

En réunion, « on est en BGP avec les deux opérateurs » appelle la question de la bascule : a-t-elle été testée ? « On annonce notre préfixe » invite à demander qui peut modifier cette annonce. « Ils ne nous annoncent plus la route » signifie qu'une destination est devenue injoignable sans qu'aucun équipement ne soit en panne.

## 9.3 Trois architectures de routage

![Trois façons d'organiser le routage entre le réseau interne, la sortie et les sites](../../../../assets/architecture-des-systemes-d-information-ch09-trois-architectures-de-routage.svg){ width="743" }

*Les trois modèles de routage.*

Le modèle A est simple, mais tout passe par un seul point. Le modèle B sépare le routage interne de la sortie : le premier survit à une panne de la seconde, au prix de deux équipements et de deux configurations. Dans le modèle C, chaque site sort localement et joint l'autre par le lien. Si ce lien tombe, chaque site garde son accès à Internet, mais perd les services hébergés dans l'autre.

La contrainte qui départage B et C tient en une question : *un site doit-il continuer à fonctionner si le lien vers le siège tombe ?* La réponse est souvent « en partie », et le [§26.1](../04-partie-iv-les-reseaux-et-les-zones/04-chapitre-26-le-wan-reseau-etendu-et-les-sites-dist.md#261-ce-que-la-distance-change) dira pourquoi.

## 9.4 Ce qu'il fait à la donnée

Il l'achemine. Il lit les adresses de niveau réseau et modifie quelques champs au passage, ce qui est le fonctionnement normal du transit. Il n'a pas besoin d'interpréter le contenu applicatif. C'est donc un point de contrôle sur les trajets, pas sur les contenus.

## 9.5 S'il disparaît

Les segments deviennent des îlots. Chacun fonctionne, mais aucun ne parle aux autres.

### Scénario — le routeur inter-sites tombe

Les postes de Nantes n'atteignent plus les serveurs de Lyon, mais Internet fonctionne à Nantes. On pense d'abord que les serveurs de Lyon sont en panne. En réalité, c'est le lien, et avec lui tout ce qui est centralisé à Lyon : annuaire, applications, fichiers. Le schéma aurait dû montrer ce qui est local à Nantes et ce qui ne l'est pas. Un contrôleur d'annuaire et une résolution de noms sur place auraient limité les effets.

C'est une panne qui *ressemble* à une panne applicative : les machines vont bien, mais on ne les atteint plus à travers les segments. Le diagnostic part donc souvent dans la mauvaise direction.

## 9.6 Sur un schéma

Le routeur est représenté à la jonction de deux zones ou de deux sites. Dans les petites organisations, il est souvent fusionné avec le pare-feu : un seul boîtier fait les deux, et le schéma ne le dit pas.

Cette fusion masque la question du [§3.2](../01-partie-i-lire-un-systeme-d-information/03-chapitre-3-comment-lire-un-schema.md#32-ce-quun-trait-represente) : ce flux est-il permis, ou seulement possible ? Quand routeur et pare-feu ne forment qu'une boîte, on ignore si un flux passe parce qu'il est autorisé ou parce que personne n'a écrit de règle.

### Contrainte et coût

Le routeur fait communiquer des segments séparés, choisit entre plusieurs chemins et permet une sortie locale par site. Il ajoute en échange un point de passage à sécuriser, une configuration de routage à maintenir, un diagnostic plus difficile et, si chaque site sort localement, autant de sorties à surveiller.

### Vocabulaire de réunion

| Ce que vous entendrez | Ce que la personne veut dire | À vérifier |
|---|---|---|
| « C'est routé » | Un chemin existe entre les deux | Routé ne veut pas dire autorisé. Y a-t-il un filtre sur ce chemin ? |
| « Il n'y a pas de route » | La table ne connaît pas la destination | Est-ce un oubli ou une décision ? |
| « Ça passe par le WAN » | Le trafic emprunte le lien inter-sites | Quel délai ajouté ? Que se passe-t-il si le lien tombe ? |

[^c9-bgp]: IETF, *RFC 4271 : A Border Gateway Protocol 4 (BGP-4)*, 2006. https://www.rfc-editor.org/rfc/rfc4271
[^c9-fb]: Meta, *More details about the October 4 outage*, 5 octobre 2021. https://engineering.fb.com/2021/10/05/networking-traffic/outage-details/
