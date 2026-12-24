---
title: Chapitre 43 — Cas traque d'un Initial Access Broker
source: Cyber/01 CTI & renseignement/Menace cyber/Dark Web.md
note: Dark Web
up:
- - Dark Web
  - ../index.md
- - Partie VIII — Études de cas et synthèse
  - index.md
---

Troisième cas type : la **traque d'un IAB** spécifique qui a posté une annonce concernant un type d'organisation que le client surveille.

## 43.1 Le contexte

**Organisation cible** : grand groupe industriel énergétique français, OIV. RSSI cherche à comprendre les acteurs IAB qui pourraient cibler son secteur.

**Mandat** : investigation sur un IAB spécifique, **acidproxy**, qui a posté il y a 3 jours sur XSS Forum une annonce d'« Access French energy operator, AD admin, 4500 endpoints ». Description compatible avec plusieurs opérateurs énergétiques français. Pas nécessairement le client lui-même, mais investigation requise.

**Objectifs** :

- Identifier (au mieux possible) l'opérateur ciblé.
- Caractériser le profil acidproxy.
- Évaluer si client est concerné directement ou via prestataire.
- Produire intelligence sur ce type d'IAB pour défense préventive.

## 43.2 Étape 1 — Profilage acidproxy

**Recherche XSS** : compte créé il y a 14 mois. 47 posts. Réputation : 2 reviews positives, 0 négative. Trois transactions confirmées par le forum (escrow). Profil intermédiaire.

**Posts antérieurs** : ventes d'accès dans l'industrie britannique, la distribution allemande, la santé américaine. **Pas seulement énergie** — opportuniste large.

**Style linguistique** : anglais correct, quelques fautes typiques russophone (articles, prépositions). Tournures cohérentes.

**Pivots** :

- Exploit.in : pas de compte direct identifié.
- Archives de BreachForums : compte « acid_proxy » créé 8 mois, 12 posts. Style compatible. PGP **différente** — possible compte secondaire ou chemin distinct.
- Telegram : handle pas identifié dans posts publics.
- XMPP : `acidproxy@xmpp.is` mentionné — serveur classique.

**Adresse TRON** : mentionnée pour 2 transactions passées. Groupe d'environ 25 adresses, environ 85 000 USDT. Sorties vers une plateforme sans contrôle d'identité et vers des adresses étiquetées « Grinex ».

## 43.3 Étape 2 — Identification de la cible

**Le post acidproxy** détaille : « French energy operator, ~4500 endpoints, AD admin (DA), Citrix admin, ICS network bridged, sells with proof, PoC available ». Prix demandé : 75 000 USD.

**4 500 endpoints** dans énergie française : une dizaine de candidats (filiales de grands groupes, opérateurs régionaux, sociétés de services). Le nombre peut être arrondi ou faux : ne pas éliminer un candidat sur ce seul critère.

**Démarche** : pas de contact direct (risque que acidproxy alerte la cible). Recherche indirect.

**Cross-référencement** :

- Alertes de stealer logs du fournisseur : le client voit les siennes ; pour les autres, seulement un nombre par domaine, **jamais les mots de passe**. Trois candidats ressortent.
- Posts adjacents acidproxy mentionnent « access via Fortinet vulnerability » — piste cohérente avec des campagnes connues, trop répandue pour désigner quelqu'un.
- Recherche de communiqués publics récents — un opérateur régional (« Énergie X » anonymisé) a publié il y a 2 semaines un communiqué mentionnant « incident de sécurité maîtrisé ». Rien n'indique qu'il s'agisse du même incident.

**Hypothèse** : Énergie X est la cible **probable, confiance faible** : le faisceau tient surtout à un communiqué. Suffisant pour prévenir, pas pour l'écrire à des tiers.

## 43.4 Étape 3 — Décision et action

**Le client n'est pas Énergie X**. Mais Énergie X est un partenaire technique (interconnexions réseau électrique).

**Coordination** : alerte immédiate au **CERT-FR**, qui peut joindre tous les candidats, et appel du RSSI d'Énergie X sur un numéro connu (pas par courriel : sa messagerie est peut-être lue). TLP:RED.

**Réaction Énergie X** : confirme l'incident. Compromission identifiée 2 semaines plus tôt, en cours de remédiation. acidproxy peut effectivement avoir l'accès. Énergie X mobilise IR pour vérifier si l'accès est encore actif, déconnexion totale en cours. L'ANSSI était déjà informée.

**Pour le client** : pas de compromission directe identifiée. Mais l'interconnexion réseau avec Énergie X est mise en revue. Flux réduits au nécessaire, comptes d'accès croisés changés, surveillance renforcée.

## 43.5 Étape 4 — Suivi de acidproxy

Au-delà du cas immédiat, la veille acidproxy continue.

**Monitoring posts** : nouvelles annonces sur les forums suivis par le fournisseur.

**Monitoring wallet** : transactions reçues, flux. Un paiement en USDT ou en bitcoin sur cette adresse se verra ; en Monero ou sur une adresse neuve, non.

**Monitoring secondaires** : si Énergie X confirme déconnexion, acidproxy ne peut plus livrer son « produit » : il peut retirer l'annonce, la revendre à prix cassé, ou revenir par un autre accès.

**Apprentissage durable** : acidproxy est désormais documenté dans la base CTI interne du client. Si acidproxy poste une nouvelle annonce contre un acteur énergie EU, alerte automatique.

## 43.6 Apprentissages

**Valeur de la veille IAB**. Détecter une annonce IAB **avant** qu'elle aboutisse à une attaque permet alerte précoce — soit pour la cible directe, soit pour l'écosystème adjacent.

**Identification probabiliste**. Sans contact direct (qui alerterait l'IAB), l'identification reste probabiliste. Le seuil dépend du geste : prévenir coûte peu, donc une hypothèse fragile suffit ; accuser ou couper une liaison en demande bien plus.

**Coopération sectorielle critique**. Un annuaire de contacts de crise **hors messagerie**, tenu à jour, vaut autant qu'un outil.

**Limites**. L'IAB peut continuer ses opérations contre d'autres cibles. La veille permet alertes ponctuelles, pas neutralisation de l'acteur.

**Doctrine**. Pour un OIV, la veille des IAB sectoriels devient stratégique. Attention à la promesse : beaucoup d'accès se vendent en privé et ne seront jamais vus.

---
