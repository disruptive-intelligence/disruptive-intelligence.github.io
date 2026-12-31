---
title: Chapitre 12 — Le reverse proxy (mandataire inverse)
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - ../index.md
- - PARTIE II — Les composants d'infrastructure
  - index.md
---

C'est l'un des composants les plus mal compris, et celui dont le nom trompe le plus.

## 12.1 À quoi ça sert

Le reverse proxy, ou *mandataire inverse*, reçoit les demandes venues de l'extérieur *à la place* des serveurs internes, et les relaie. L'extérieur ne parle jamais au serveur ; il parle au reverse proxy.

![Un serveur web exposé directement, puis le même serveur derrière un reverse proxy](../../../../assets/architecture-des-systemes-d-information-ch12-avec-ou-sans-reverse-proxy.svg){ width="770" }

*Sans, puis avec reverse proxy.*

Sans lui, le serveur web a une adresse publique, sa version peut être visible et une faille est directement exploitable. Avec lui, le serveur n'est joignable que par le reverse proxy, l'extérieur ne connaît que ce dernier, et le contenu des demandes peut être examiné avant d'atteindre le serveur. Attention toutefois : si le reverse proxy relaie fidèlement une demande malveillante, la faille reste exploitable à travers lui. Masquer n'est pas filtrer.

## 12.2 Les quatre fonctions qu'il assure réellement

On croit qu'il en a une. Il en a quatre, et elles s'ajoutent souvent avec le temps.

Il **masque** : le serveur n'est pas exposé directement, dès qu'un service est publié. Il **termine le chiffrement** : les certificats se gèrent en un seul point, ce qui devient précieux dès qu'il y a plusieurs serveurs. Il **authentifie** : l'utilisateur prouve son identité avant d'atteindre l'application. Il **oriente selon le contenu** : un même point d'entrée dessert plusieurs applications.

La troisième fonction est celle que l'on oublie et qui compte le plus. Placer l'authentification *devant* l'application signifie qu'une faille de l'application n'est plus atteignable par un inconnu. C'est un changement de nature, pas un raffinement.

### Exemple — une adresse, trois applications

HELIOMED n'a qu'une adresse publique pour son portail client, son interface de programmation et sa page d'état. Le reverse proxy lit le *nom* demandé et choisit : `portail` va vers la ferme web, `api` vers la passerelle applicative, `etat` vers une petite machine à part. Il peut aussi trier selon le *chemin* : tout ce qui commence par `/documents` part vers un autre serveur. De l'extérieur, un seul point d'entrée ; derrière, trois systèmes qui évoluent séparément.

La contrepartie se lit aussitôt. Une erreur de configuration à cet endroit touche les trois à la fois, y compris la page d'état, qui devait précisément rester debout pendant une panne.

## 12.3 Ce qu'il fait à la donnée

Tout dépend de l'endroit où le chiffrement se termine. Dans le modèle le plus courant, le reverse proxy déchiffre : il lit le contenu, le modifie parfois, ajoute des en-têtes, met en cache, puis transmet au serveur en clair ou en rechiffrant. C'est alors un point où le contenu est lisible, donc à la fois un point d'observation et un point de risque. Mais ce n'est pas obligatoire : un reverse proxy peut relayer un flux chiffré sans l'ouvrir, et n'en voit alors que les extrémités.

```text
A. Terminaison au serveur (« passthrough »)
   client ══ chiffré ═════════════════════════► serveur

B. Terminaison au reverse proxy, puis clair
   client ══ chiffré ══► [ reverse proxy ] ── clair ──► serveur

C. Terminaison, puis rechiffrement
   client ══ chiffré ══► [ reverse proxy ] ══ chiffré ══► serveur
```


| Mode | Voit le contenu | Trafic interne protégé | Authentification préalable | Coût |
|---|---|---|---|---|
| **A** | Non | Oui | Non | Un certificat à gérer sur chaque serveur |
| **B** | Oui | Non | Oui | Le plus simple, et très répandu |
| **C** | Oui | Oui | Oui | Deux ensembles de certificats, davantage de calcul |

La question « qui voit le contenu en clair ? » n'a donc pas la même réponse selon le mode, et les schémas ne le disent presque jamais. Il faut la poser. En mode B, le trafic entre le reverse proxy et le serveur circule en clair sur votre réseau interne. Longtemps, on l'a jugé acceptable parce que le réseau interne était supposé sûr. Cette hypothèse est de moins en moins défendue, et le mode C devient la référence pour les données sensibles.

### À reconnaître — le WAF

Un **WAF**, ou pare-feu applicatif web, analyse et filtre le contenu des requêtes web : paramètres, en-têtes, corps. Un pare-feu réseau décide si un flux passe, mais ne regarde pas ce que la requête demande. Un reverse proxy relaie, mais ne juge pas. Le WAF comble cet écart.

Les trois répondent à trois questions. Le pare-feu demande : *ce flux a-t-il le droit de passer ?* Le reverse proxy : *quel serveur doit répondre ?* Le WAF : *cette requête est-elle légitime ?* Ils peuvent être trois équipements, un seul, ou un service en ligne ; sur un schéma, une même boîte peut porter les trois sans que rien ne l'indique.

Le WAF doit voir le contenu en clair, ce qui impose le mode B ou C. Il coûte de faux blocages, un réglage long, un délai et un composant de plus sur le chemin critique. Il ne corrige pas une application vulnérable : il gagne du temps, et peut être contourné. Quand on vous dit « on a un WAF devant », demandez s'il est en mode blocage ou en simple observation. Beaucoup restent en observation très longtemps. Et quand on vous dit « c'est protégé, il y a un firewall », rappelez-vous qu'un pare-feu réseau ne juge pas le contenu d'une requête web.

### À reconnaître — le CDN

Un **CDN** est un réseau de serveurs répartis dans le monde qui servent des contenus au plus près de l'utilisateur, en s'intercalant devant votre serveur, appelé *origine*. Il réduit les délais, soulage l'origine et absorbe les pointes, y compris malveillantes.

![Des visiteurs servis par les serveurs d'un CDN, qui interrogent l'origine si nécessaire](../../../../assets/architecture-des-systemes-d-information-ch12-cdn.svg){ width="730" }

*Le CDN répond au plus près du visiteur et ne sollicite l'origine que si nécessaire.*

Il impose cinq questions. *Où le chiffrement est-il terminé ?* Le plus souvent chez le fournisseur du CDN, qui voit donc le contenu en clair. *Qu'est-ce qui est mis en cache ?* Une page personnalisée conservée par erreur sera servie à quelqu'un d'autre. *Quelle adresse voit l'origine ?* Celle du CDN, pas celle de l'utilisateur. *Que se passe-t-il si le CDN tombe ?* Soit plus rien, soit un repli vers une origine qui ne tiendra pas la charge. *Où placer le WAF ?* Souvent au même endroit, puisque c'est là que le contenu est lisible.

La deuxième question produit des incidents réels et embarrassants : un panier, un nom, une page de compte servis à un inconnu. La règle de cache est une décision de sécurité, pas un simple réglage de performance.

La quatrième n'est pas théorique non plus. Le 18 novembre 2025, une panne interne chez Cloudflare a rendu inaccessible une partie importante du web pendant plusieurs heures. Un fichier de configuration, devenu trop volumineux, avait fait échouer le logiciel qui traite le trafic[^c12-cf]. Les serveurs d'origine, eux, fonctionnaient.

Enfin, l'origine doit rester protégée. Quand on vous dit « on est derrière un CDN », demandez si l'origine est joignable directement. Si oui, le CDN se contourne. Quand on vous dit « il gère le TLS », demandez s'il rechiffre vers l'origine.

## 12.4 Reverse proxy ou load balancer ?

La confusion est fréquente. Le reverse proxy existe pour *masquer et contrôler* ; il décide selon le contenu de la demande, dessert une ou plusieurs cibles et authentifie souvent. Le load balancer existe pour *distribuer et absorber les pannes* ; il décide selon la disponibilité et la charge de ses membres, en a plusieurs par définition et authentifie rarement.

En pratique, un même équipement fait souvent les deux, et c'est pour cela que les mots s'échangent en réunion. Une question tranche : *cet équipement existe-t-il pour cacher le serveur, ou pour en avoir plusieurs ?* La réponse dit à quoi l'on renoncerait en le supprimant.

## 12.5 La confusion avec le pare-feu

C'est celle d'Amélie au [chapitre 1](../01-partie-i-lire-un-systeme-d-information/01-chapitre-1-pourquoi-un-systeme-d-information-resse.md), et elle est très répandue. Le pare-feu décide *si* le flux passe ; le reverse proxy décide *ce qui est servi*, et par quel serveur. Le premier voit surtout les extrémités ; le second voit le contenu dès qu'il termine le chiffrement. Le pare-feu classique ne termine pas la connexion ; le reverse proxy, si, dans les modes B et C. Le premier authentifie rarement des utilisateurs ; le second le fait souvent, et c'est parfois sa vraie raison d'être. Enfin, si le reverse proxy tombe, seuls les accès externes sont touchés.

## 12.6 S'il disparaît

Tout ce qui est publié devient injoignable de l'extérieur, et reste généralement joignable de l'intérieur.

### Scénario — le reverse proxy fonctionne, le service ne répond plus

Les clients externes obtiennent une erreur. Le reverse proxy répond, et sa supervision est au vert. On l'accuse pourtant, puisque c'est lui qui affiche l'erreur. En réalité, le serveur derrière lui est tombé, et le reverse proxy n'a plus personne à qui parler. Son journal le dit clairement : il enregistre l'échec de la connexion vers l'arrière.

La règle générale est la suivante : un composant intermédiaire en bonne santé ne dit rien de la santé du service. La supervision d'un reverse proxy doit porter sur ce qu'il obtient de ses cibles, pas seulement sur son propre état.

## 12.7 Sur un schéma

Il se trouve en DMZ, entre la bordure et l'intérieur. On le reconnaît à sa position : tout le trafic web venu de l'extérieur y converge.

### Contrainte et coût

Le reverse proxy évite d'exposer les serveurs, concentre le chiffrement, authentifie en amont et offre un point d'entrée unique. Il coûte un composant de plus à exploiter et à corriger, une gestion de certificats, une dépendance forte à l'annuaire et une configuration qui se complique vite. Il devient surtout un point de rupture pour tous les accès externes, et un point où le contenu est en clair.

### Trois tailles — la publication de services

Atelier Martin n'en a pas : elle ne publie aucun service, la contrainte n'existe pas. HELIOMED en a deux en redondance, parce qu'elle offre à ses clients une plateforme de suivi médical à distance. Novaris en a une ferme par région, parce que les délais et la réglementation imposent une terminaison locale.

### Vocabulaire de réunion

| Ce que vous entendrez | Ce que la personne veut dire | À vérifier |
|---|---|---|
| « C'est derrière le reverse » | Le service n'est pas exposé directement | Quel mode de terminaison ? Existe-t-il un chemin direct depuis l'intérieur ? |
| « Le frontal termine le TLS » | Mode B ou C | Rechiffre-t-il vers l'arrière, ou le trafic interne est-il en clair ? |
| « C'est une VIP » | Une adresse virtuelle portée par le reverse proxy ou le load balancer | Combien de cibles derrière ? Une seule ? |
| « Il faut publier l'appli » | La rendre joignable de l'extérieur | Par où, et avec quelle authentification en amont ? |

[^c12-cf]: Cloudflare, *Cloudflare outage on November 18, 2025*. https://blog.cloudflare.com/18-november-2025-outage/
