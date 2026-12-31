---
title: Chapitre 25 bis — L'interconnexion, le RIE et l'accès à Internet
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - ../index.md
- - PARTIE IV — Les réseaux et les zones
  - index.md
---

Le chapitre 25 a défini la passerelle d'interconnexion. Celui-ci la montre en situation : comment un poste atteint Internet sans y être relié, comment deux ministères échangent, comment on se raccorde à un partenaire, et ce qui change quand le système est sensible. L'exemple principal est celui de l'administration française, parce que son architecture est en partie publique. Le raisonnement vaut pour n'importe quel groupe.

## 25 bis.1 Trois interconnexions sous un même mot

En réunion, « l'interco » désigne trois choses que l'on gagne à séparer.

La première est l'**interconnexion à Internet**. Elle permet aux postes de naviguer, à la messagerie d'échanger et aux services publiés d'être joints. L'ANSSI lui consacre un guide entier[^c25b-internet].

La deuxième est l'**interconnexion avec une autre entité** : une autre administration, une filiale, un fournisseur, un client. On connaît l'interlocuteur, on signe quelque chose avec lui, et l'on sait en principe quels échanges sont attendus.

La troisième est l'**interconnexion entre deux de vos propres systèmes** qui n'ont pas la même sensibilité : la bureautique et l'industriel, le système usuel et un système qui traite des informations sensibles.

Les trois se construisent avec les mêmes briques : pare-feu, relais, détection, journaux. Mais elles n'ont pas le même adversaire en tête. Face à Internet, on suppose l'hostilité. Face à un partenaire, on suppose sa bonne foi, et l'on se demande ce qui se passera le jour où *il* sera compromis. Entre deux systèmes internes, on protège le plus sensible contre le plus exposé.

## 25 bis.2 Ce que veut dire « les postes n'ont pas accès à Internet »

On entend souvent cette phrase dans une administration ou une grande entreprise, alors que chacun y consulte des sites web toute la journée. Elle n'est pas fausse, elle est incomplète. Il faut entendre : *les postes n'ont pas d'accès **direct** à Internet*.

Est-ce parce qu'ils passent par l'interconnexion ? Oui, à condition de préciser laquelle. Ils passent par la passerelle d'interconnexion **à Internet**, et plus exactement par le proxy qui s'y trouve. Le réseau qui relie l'organisation à d'autres entités est un autre sujet : on peut être raccordé à un partenaire sans avoir Internet, et l'inverse.

Quatre niveaux d'accès se rencontrent. Le même mot, « accès », les recouvre tous les quatre.

![Quatre niveaux d'accès à Internet pour un poste : direct, par un proxy, par un poste de rebond, aucun](../../../../assets/architecture-des-systemes-d-information-ch25b-quatre-niveaux.svg){ width="822" }

*Quatre postes, quatre réponses à la question « a-t-il Internet ? ».*

Au **niveau A**, le poste joint les sites lui-même. Le pare-feu laisse sortir, avec parfois un filtrage léger. C'est la maison, et c'est Atelier Martin. Un logiciel malveillant sort aussi facilement que le navigateur.

Au **niveau B**, le poste ne peut joindre que le proxy. C'est le proxy qui ouvre la connexion vers le site, puis rapporte la réponse. Le poste et le site n'échangent jamais directement. L'ANSSI juge essentiel d'éviter tout accès direct d'un poste ou d'un serveur au web, et recommande de placer ce proxy dans la passerelle[^c25b-internet]. C'est le cas le plus courant dans les organisations de bonne taille, et c'est lui que décrit la phrase entendue.

Au **niveau C**, le navigateur ne s'exécute même plus sur le poste. L'utilisateur ouvre une session distante sur une machine réservée à la navigation, le *poste de rebond*, et n'en reçoit que l'image. Si un site piégé compromet le navigateur, c'est cette machine qui est touchée. Elle est idéalement remise à zéro à chaque session.

Au **niveau D**, il n'y a aucun accès, sous aucune forme. Le réseau est physiquement séparé, et ce qui doit y entrer passe par un dispositif à sens unique. On le réserve à des systèmes très sensibles.

### Exemple — le ping échoue, et la page s'ouvre

Voici l'observation qui déroute le plus, et elle s'explique entièrement par le niveau B. Depuis un poste, un `ping` vers une adresse publique reste sans réponse. Une demande de résolution du nom d'un site extérieur échoue parfois aussi. Et pourtant, le navigateur affiche la page.

Rien n'est en panne. Le `ping` tente une sortie directe, que le pare-feu refuse. Le navigateur, lui, ne cherche pas à joindre le site : il demande la page au proxy, et c'est souvent le proxy qui résout le nom. Le poste peut donc naviguer sans savoir traduire un nom public.

L'inverse existe aussi. Un logiciel métier « ne marche pas », alors que le navigateur fonctionne. Il ignore la configuration du proxy et tente une sortie directe. La mauvaise réponse est d'ouvrir le pare-feu pour ce poste. La bonne est de lui indiquer le proxy ou, s'il ne sait pas s'en servir, de traiter le cas comme une exception écrite et datée.

### Ce que cela change pour un attaquant

Un programme malveillant installé sur un poste doit joindre son serveur de commande. Au niveau A, il y va. Au niveau B, il doit d'abord trouver le proxy et s'y faire accepter ; beaucoup savent le faire, en se servant de la session de l'utilisateur, mais ils laissent alors une trace dans un journal nominatif, et la destination peut être refusée. Au niveau C, le poste sensible n'a aucun chemin de navigation. Au niveau D, il n'a aucun chemin du tout. Chaque niveau ajoute une difficulté, pas une garantie.

## 25 bis.3 Le trajet d'une page web, pas à pas

Suivons un agent qui ouvre un site public depuis le réseau d'une administration raccordée au réseau de l'État. Le tracé est pédagogique : chaque ministère a sa propre organisation, et le détail n'en est pas public.

![Le trajet d'une page web, du poste d'un agent au site demandé, en six étapes](../../../../assets/architecture-des-systemes-d-information-ch25b-trajet-d-une-page-web.svg){ width="821" }

*Six étapes, deux passerelles, et aucun lien direct entre le poste et le site.*

1. Le poste adresse sa demande au proxy. Le pare-feu interne n'autorise que cette destination.
2. Le proxy vérifie auprès de l'annuaire qui demande, consulte sa politique et écrit une ligne dans ses journaux.
3. Le proxy ouvre une *nouvelle* connexion vers le site, à travers le pare-feu de bord.
4. Cette connexion emprunte le réseau interministériel.
5. Elle arrive à la plateforme d'accès à Internet, mutualisée entre les administrations.
6. La plateforme la laisse sortir vers le site, qui voit une adresse de l'administration, pas celle du poste.

La réponse refait le chemin en sens inverse, sur les connexions déjà ouvertes. Aucune règle n'a eu besoin d'autoriser Internet à entrer.

Trois conséquences se lisent sur ce trajet. *Qui sait ce que l'agent consulte ?* Le proxy, avec son nom ; la plateforme, elle, voit surtout l'adresse du proxy. En cas d'alerte, il faut donc rapprocher les deux journaux, à l'heure exacte. *Que se passe-t-il si l'annuaire tombe ?* La navigation peut s'arrêter à l'étape 2, alors que le lien est intact. *Où est le contenu en clair ?* Nulle part, si la page est chiffrée et que personne ne la déchiffre en route. Le proxy ne connaît alors que le nom du site.

## 25 bis.4 Le RIE, vu par un architecte

Le **RIE**, réseau interministériel de l'État, relie les sites des ministères. Ouvert en 2013 et opéré par la direction interministérielle du numérique (DINUM), il comptait fin 2024 environ 14 000 points de raccordement pour un million d'utilisateurs[^c25b-rie].

![Vue d'ensemble : deux ministères raccordés aux deux dorsales du RIE, à la plateforme d'accès à Internet et aux clouds de l'État](../../../../assets/architecture-des-systemes-d-information-ch25b-rie-vue-d-ensemble.svg){ width="822" }

*Une vue simplifiée, dessinée à partir d'informations publiques.*

On y reconnaît des briques vues dans ce cours. La **collecte** est assurée par des opérateurs de télécommunications, qui raccordent les sites, comme dans n'importe quel WAN. Le cœur se compose de **deux dorsales** à 100 Gbit/s, construites avec les équipements de deux constructeurs différents : un défaut logiciel chez l'un n'arrête pas l'autre. C'est la question « même version, même constructeur ? » du [§10.5](../02-partie-ii-les-composants-d-infrastructure/04-chapitre-10-le-pare-feu.md#105-paire-redondee-ce-que-cela-signifie-reellement), posée à l'échelle d'un pays. Le réseau est découpé en environ **deux cents domaines cloisonnés**. La sortie, enfin, est mutualisée : la **plateforme d'accès à Internet**, ou PFAI, répartie sur quatre sites, donne accès à Internet et sépare le réseau interne de l'extérieur[^c25b-rie].

Deux idées reçues méritent d'être corrigées.

*« Être sur le RIE, c'est être sur un réseau de confiance, donc tout y est ouvert. »* Non. Le RIE apporte la connectivité. Le cloisonnement en domaines et les passerelles de chaque ministère décident de ce qui circule. Le principe du §25.5 s'applique : relier deux réseaux n'en fait pas un seul périmètre de confiance.

*« Toutes les administrations y sont. »* Non plus. Les ministères l'utilisent, mais partiellement pour les Armées et les Affaires étrangères, et l'Éducation nationale n'y figurait pas fin 2024[^c25b-rie]. Les collectivités, les hôpitaux et les opérateurs ont le plus souvent leurs propres réseaux. Avant de raisonner, demandez à quoi l'organisation est réellement raccordée.

Les clouds internes de l'État, Nubo et Pi, y sont reliés. Leur place et les règles d'hébergement sont traitées dans le cours [Cloud — briques, flux et rattachement](../../cloud-briques-flux-et-rattachement/index.md).

### À reconnaître — TESTA

**TESTA** joue un rôle comparable à l'échelle européenne. C'est un réseau privé, séparé d'Internet et géré par la Commission, qui relie les institutions, les agences et les administrations des États membres. Les échanges y sont chiffrés entre points d'accès, avec un filtrage et une détection à l'entrée[^c25b-testa]. Si vous le croisez sur un schéma, posez les mêmes questions que pour toute interconnexion : quels flux, dans quel sens, et qui filtre de notre côté ?

## 25 bis.5 Échanger entre deux ministères

Une application du ministère A doit interroger des données du ministère B. Tous deux sont raccordés au même réseau. Suffit-il d'ouvrir une route ?

![Une application du ministère A interroge une API publiée par le ministère B à travers les deux passerelles](../../../../assets/architecture-des-systemes-d-information-ch25b-echange-entre-ministeres.svg){ width="822" }

*Une application parle à une API publiée. Les postes de A, eux, n'atteignent rien chez B.*

Non. B publie une **API** dans sa DMZ, derrière un reverse proxy, exactement comme il le ferait pour Internet, mais visible du seul réseau interministériel. L'application de A l'appelle à travers les deux passerelles. Chacun filtre de son côté : A décide de ce qui sort de chez lui, B de ce qui entre chez lui. Aucun des deux n'a besoin de faire confiance au pare-feu de l'autre.

Supposons que A tienne un registre et que B veuille vérifier une situation avant d'accorder une aide. Trois conceptions sont possibles. *B ouvre à ses agents l'application de A* : il faut leur créer des comptes, et ils voient tout ce que l'écran affiche. *A envoie chaque nuit un fichier complet* : c'est simple, mais une copie intégrale vit désormais chez B, avec un jour de retard. *A publie une API qui répond par oui ou par non* : rien d'autre ne circule, chaque appel est tracé, mais B dépend de la disponibilité de A. La troisième est souvent la meilleure pour la protection des données, et la plus exigeante pour l'exploitation.

## 25 bis.6 Se relier à un partenaire

Avec une entreprise ou un organisme extérieur, il n'existe pas de réseau commun. On en construit un, le plus étroit possible.

![Deux systèmes d'information reliés par un tunnel IPsec entre deux chiffreurs, avec un relais d'échange de chaque côté](../../../../assets/architecture-des-systemes-d-information-ch25b-partenaire-par-tunnel.svg){ width="889" }

*Le tunnel protège le trajet. Les relais et les pare-feu internes protègent chaque système.*

Le **tunnel** répond à une seule question : personne ne peut lire ni modifier ce qui passe entre les deux chiffreurs. Il ne dit rien de ce qui en sort. D'où les deux autres éléments du dessin : un **relais d'échange** de chaque côté, qui reçoit et transmet sans donner accès au reste, et un **pare-feu interne**, qui filtre le trafic *après* déchiffrement. Pour les systèmes sensibles, l'ANSSI recommande que chaque entité place à la limite de son propre périmètre un filtrage de confiance[^c25b-dr]. Le tunnel s'arrête chez vous ; votre frontière aussi doit s'y trouver.

### Scénario — le partenaire est compromis

Un prestataire de maintenance est relié par un tunnel « site à site », monté en urgence il y a quatre ans. Un rançongiciel frappe son réseau. Le tunnel est toujours ouvert, le trafic est parfaitement chiffré, et l'attaquant arrive chez vous par une porte légitime.

Le schéma montrait un trait entre deux nuages, avec un cadenas. Il aurait dû montrer ce que le tunnel permettait d'atteindre. Trois serveurs sur deux ports, et l'incident reste chez le prestataire. Tout le réseau, et il devient le vôtre. Il aurait aussi dû dire *qui* peut couper le tunnel, et en combien de minutes.

### Les trois formes d'un lien avec un tiers

Le **tunnel site à site** convient à des échanges réguliers entre machines. Il est stable, et on l'oublie facilement. L'**accès nominatif**, par un portail ou un bastion, convient à des personnes qui interviennent : chacun s'authentifie, et la session peut être enregistrée. L'**échange applicatif**, par une API ou un dépôt de fichiers, convient dès que l'on n'a besoin que d'une donnée ; aucun réseau n'est relié. Commencez toujours par la dernière et ne remontez que si elle ne suffit pas. Le [chapitre 38](../06-partie-vi-lire-une-architecture/03-chapitre-38-les-tiers-sur-un-schema.md) reprend la question du côté des contrats.

## 25 bis.7 Les trois classes de systèmes sensibles

Pour les systèmes qui traitent des informations sensibles ou de niveau *Diffusion Restreinte*, l'ANSSI distingue trois classes[^c25b-dr]. Elles donnent un vocabulaire commun pour dire jusqu'où l'on s'isole.

![Les trois classes de systèmes d'information : classe 0 reliée à Internet, classe 1 derrière une passerelle, classe 2 isolée](../../../../assets/architecture-des-systemes-d-information-ch25b-classes-de-si.svg){ width="822" }

*Classe 0, classe 1, classe 2 : de l'ouvert à l'isolé.*

La **classe 0** regroupe Internet et les systèmes usuels qui y sont reliés sans les garanties demandées aux deux autres. La **classe 1** est un système sensible relié à Internet, mais à travers une passerelle complète : filtrage, rupture de flux, détection. La **classe 2** est physiquement isolée ; les données n'y entrent que par une diode agréée.

La **diode** mérite une explication. C'est un équipement qui ne laisse passer l'information que dans un sens, par construction physique et non par une règle. Une règle de pare-feu peut être modifiée, une diode non. Mais comme rien ne revient, l'émetteur ne reçoit aucun accusé de réception : il faut donc prévoir comment détecter un fichier perdu.

Une question revient alors : peut-on naviguer sur le web depuis un système de classe 1 ? L'ANSSI recommande de l'interdire. Si le besoin existe, elle préfère un poste de rebond dédié à la navigation, cloisonné du système sensible et atteint par accès distant : c'est notre niveau C. La navigation à travers des proxies maîtrisés n'est qu'une solution dégradée, puisqu'un poste compromis par une page web se trouverait alors directement dans le système sensible[^c25b-dr].

Voilà pourquoi, dans une même administration, deux collègues peuvent donner des réponses opposées. L'un travaille sur le système usuel et navigue par le proxy. L'autre travaille sur un système sensible et n'a « pas Internet », ou seulement dans une fenêtre à part.

## 25 bis.8 Faire entrer ou sortir un fichier

Un système sensible reste rarement seul au monde. Il faut y faire entrer une mise à jour, un document, une base de référence. La clé USB est la réponse spontanée, et la pire : elle traverse les murs sans pare-feu, sans journal et sans antivirus.

![Un sas d'échange : l'utilisateur dépose un fichier d'un côté, il est analysé, puis retiré depuis le système sensible](../../../../assets/architecture-des-systemes-d-information-ch25b-sas-d-echange.svg){ width="928" }

*Personne ne pousse un fichier dans le système sensible. C'est lui qui vient le chercher.*

Le **sas d'échange** la remplace. On dépose le fichier d'un côté. Il est analysé. Puis on vient le retirer *depuis* le système sensible. Regardez le sens des flèches : les deux connexions partent vers le sas, aucune n'entre dans le système sensible. C'est le même principe que la publication par un tiers du §25.4, employé ici pour se protéger.

Demandez ce que fait vraiment l'étape du milieu. Un antivirus ne reconnaît que ce qu'il connaît. Certains sas ajoutent une conversion du document, qui supprime les contenus actifs, ou une validation humaine pour les sorties. Et demandez qui lit les journaux : un sas qui trace tout et que personne ne consulte ne détecte rien.

## 25 bis.9 Et hors de l'administration ?

Les sigles changent, l'architecture non.

| Dans l'administration | Dans un groupe privé | La même question |
|---|---|---|
| RIE | WAN du groupe : MPLS, SD-WAN | Qui l'opère, et comment les entités y sont-elles cloisonnées ? |
| PFAI | Passerelle Internet du siège, ou passerelle web en ligne (SSE) | Sortie unique ou multiple ? Qui voit la navigation ? |
| Passerelle d'un ministère | Pare-feu et DMZ d'une filiale | Chacun filtre-t-il chez soi ? |
| TESTA | Réseau d'échange d'un secteur, extranet entre industriels | À quelles conditions y entre-t-on ? |
| Nubo, Pi | Cloud privé du groupe | Ce qui y est hébergé est-il joignable de partout ? |
| Système *Diffusion Restreinte* | Réseau de R&D, salle de marché, système industriel | Quel niveau d'accès à Internet, de A à D ? |

Novaris en donne un exemple. Ses quarante sites partagent un WAN, chaque filiale garde son pare-feu, et une société rachetée est restée six mois derrière une passerelle dédiée : trois flux ouverts, pas un de plus, le temps de savoir ce que contenait son réseau. HELIOMED fait le même raisonnement à petite échelle quand un hôpital demande un raccordement : un tunnel, un relais, deux ports.

## 25 bis.10 Ce qu'il faut écrire avant d'ouvrir

Une interconnexion est un engagement, pas seulement une configuration. Pour un système sensible, elle fait l'objet d'une homologation spécifique[^c25b-dr]. Pour les autres, une page suffit, à condition qu'elle réponde à ces questions :

- **Pourquoi ?** Le besoin métier, et la personne qui le porte de chaque côté.
- **Quoi ?** La liste des flux : source, destination, port, sens, données transportées.
- **Comment ?** Le lien, le chiffrement, l'authentification, les relais.
- **Qui voit quoi ?** Les journaux conservés de chaque côté, et leur durée.
- **Qui coupe ?** Le nom, le numéro et le délai, y compris la nuit.
- **Jusqu'à quand ?** Une date de fin ou de réexamen.

La dernière ligne est la plus oubliée. Les interconnexions ne meurent presque jamais d'elles-mêmes : le contrat s'arrête, le tunnel reste.

## 25 bis.11 S'il disparaît

### Scénario — Internet est coupé partout, l'intranet fonctionne

À 10 h 15, plus aucun site ne répond, sur tous les étages et dans toutes les directions. Les applications internes vont bien. On accuse l'opérateur.

Il y a quatre endroits à examiner, dans l'ordre du trajet : le proxy, l'annuaire qui l'aide à authentifier, le lien vers le réseau d'interconnexion, et la plateforme de sortie. Une question départage vite. *Les autres entités raccordées sont-elles touchées ?* Si oui, le problème est en commun, donc plus loin. Si non, il est chez vous. C'est le raisonnement du cas de synthèse B, appliqué à la sortie.

La mutualisation a donc un prix. Une sortie commune se surveille mieux et coûte moins cher, mais sa panne touche tout le monde à la fois. Le RIE a d'ailleurs subi une attaque par déni de service en mars 2024[^c25b-rie]. Répartir la plateforme sur plusieurs sites limite ce risque, sans le supprimer.

## 25 bis.12 Sur un schéma

L'interconnexion est souvent réduite à un nuage étiqueté « partenaires », « WAN » ou « RIE », au bout d'un trait. Trois questions suffisent à l'ouvrir : *qui filtre de notre côté ? dans quel sens les connexions s'établissent-elles ? que peut-on atteindre depuis l'autre bout ?* Pour les postes, ajoutez la quatrième : *A, B, C ou D ?*

### Contrainte et coût

Une passerelle commune concentre la protection, la détection et les journaux ; elle évite que chaque site improvise sa sortie. En échange, elle devient un point de rupture et un point d'attention pour les attaquants, elle demande une équipe capable de l'exploiter, et elle ajoute des délais à chaque demande d'ouverture. Si ce délai devient déraisonnable, les contournements apparaissent : partage de connexion par téléphone, service en ligne personnel, tunnel discret. Ils se trouvent alors entièrement hors du schéma.

### Trois tailles — l'accès à Internet

Atelier Martin est au niveau A, avec un filtrage par le boîtier. HELIOMED est au niveau B pour la bureautique, et au niveau D pour les automates de Saint-Étienne, sur le papier du moins : le lien de 2018 vers la gestion, que l'on verra au chapitre 28, offre un détour. Novaris est au niveau B, avec une sortie par site, et au niveau C pour les administrateurs.

### Vocabulaire de réunion

| Ce que vous entendrez | Ce que la personne veut dire | À vérifier |
|---|---|---|
| « Les postes n'ont pas Internet » | Pas d'accès direct, en général | Niveau B, C ou D ? Et les serveurs ? |
| « Ça sort par la PFAI » | Par la plateforme mutualisée de l'État | Et avant elle, par quel proxy ? |
| « C'est sur le RIE » | Le service n'est pas joignable d'Internet | Depuis quels domaines l'est-il ? |
| « On a un VPN avec eux » | Un tunnel existe | Que peut-on atteindre à travers ? Qui peut le couper ? |
| « C'est une rupture protocolaire » | Un relais reçoit, puis ouvre une autre connexion | Le contenu est-il vérifié, ou seulement relayé ? |
| « Il y a une diode » | Le flux ne va que dans un sens | Diode physique, ou règle de pare-feu à sens unique ? |

## 25 bis.13 Exercice — quel chemin pour quel besoin ?

Pour chaque besoin, choisissez l'architecture la plus étroite qui le satisfait. Comptez vingt minutes.

1. Un agent du système usuel veut lire un site d'actualité.
2. Un analyste d'un système sensible doit consulter la documentation d'un éditeur, trois fois par semaine.
3. Un prestataire doit intervenir sur un serveur, deux fois par an.
4. Un partenaire doit recevoir chaque nuit un fichier de 200 Mo.
5. Un serveur interne doit télécharger ses mises à jour.
6. Un système isolé a besoin de sa base antivirale à jour.

**Corrigé**

*Le premier* relève du niveau B : le proxy, avec authentification et journal. *Le deuxième* relève du niveau C : un poste de rebond pour naviguer, et le sas pour rapporter un document. L'erreur attendue est d'ouvrir une exception sur le poste sensible, « puisque ce n'est que pour un éditeur ».

*Le troisième* n'a pas besoin d'un tunnel permanent, mais d'un accès nominatif par le bastion, ouvert à la demande et refermé ensuite. *Le quatrième* n'a pas besoin de réseau commun : un dépôt de fichiers suffit, dans la DMZ, et le partenaire vient chercher.

*Le cinquième* est celui que l'on oublie. Un serveur n'a pas à naviguer. On lui donne un dépôt de mises à jour interne, ou une liste courte de destinations autorisées sur le proxy. *Le sixième* passe par un import à sens unique, avec un délai qu'il faut assumer et écrire : la base aura toujours un peu de retard.

[^c25b-internet]: ANSSI, *Recommandations relatives à l'interconnexion d'un système d'information à Internet*, version 3.0, 19 juin 2020. https://messervices.cyber.gouv.fr/guides/recommandations-relatives-linterconnexion-dun-si-internet
[^c25b-dr]: ANSSI, *Recommandations pour les architectures des systèmes d'information sensibles ou Diffusion Restreinte*, version 1.2, 24 septembre 2021. https://messervices.cyber.gouv.fr/guides/recommandations-pour-les-architectures-des-si-sensibles-ou-dr
[^c25b-rie]: Le Monde Informatique, « Comment la Dinum améliore performance et résilience du RIE », 20 décembre 2024. https://www.lemondeinformatique.fr/actualites/lireamp-comment-la-dinum-ameliore-performance-et-resilience-du-rie-95592.html
[^c25b-testa]: Commission européenne, DIGIT, *TESTA : overview*, juillet 2018. https://ec.europa.eu/isa2/sites/isa/files/testa_overview_-_july_2018.pdf
