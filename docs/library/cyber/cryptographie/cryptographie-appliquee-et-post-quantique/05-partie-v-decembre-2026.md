---
title: Partie V — Décembre 2026
source: Cyber/03 Cryptographie/Cryptographie appliquée et post-quantique.md
note: Cryptographie appliquée et post-quantique
up:
- - Cryptographie appliquée et post-quantique
  - index.md
---

## Chapitre 20 — Ce qui a été annoncé

### 20.1 La chronologie

| Date | Événement |
|---|---|
| Juin 2026 | Un décret présidentiel américain demande une migration urgente vers le post-quantique |
| 1er décembre | La NSA publie un avis technique ; Anthropic publie des travaux sur les réseaux euclidiens |
| 2 décembre | Une déclaration officielle évoque des découvertes mathématiques touchant certains algorithmes, sans les nommer |
| 3 et 4 décembre | Google puis Microsoft annoncent la fin des autorités publiques en P-256 |
| 4 décembre | L'ANSSI juge qu'il n'y a pas de menace opérationnelle immédiate et maintient le cap de 2030 |
| 18 décembre | L'ANSSI recommande d'augmenter la taille des courbes et de RSA pendant la transition |
| **30 décembre** | Cinq agences américaines **nomment** les algorithmes ; le NIST publie un nouveau calendrier |

### 20.2 Les deux niveaux d'urgence

La déclaration du 30 décembre vise quatre familles, réparties en deux groupes.[^usg]

**À traiter immédiatement**, comme les plus vulnérables :

- DSA, l'ancien algorithme de signature ;
- les groupes Diffie-Hellman abandonnés, dont les groupes IKE 22, 23 et 24 ;
- la cryptographie à **couplages**, présente surtout dans les blockchains et certains protocoles avancés.

**À quitter rapidement** : les courbes elliptiques sur corps premier autres que P-384 et P-521. Le texte cite P-256 et Ed25519. X25519 et secp256k1 entrent dans la même description.

### 20.3 Ce que l'on ne sait pas

Le texte officiel ne décrit pas les découvertes. Il ne dit pas combien de bits de sécurité seraient perdus. Il n'annonce aucune attaque réelle, et précise que l'évaluation n'a pas changé depuis le 2 décembre. Des spécialistes ont regretté publiquement cette absence de chiffres, qui empêche de dimensionner la réaction.[^symb]

On s'interdit donc deux conclusions. « P-256 est cassé » : personne ne l'a montré publiquement. « C'est exagéré » : cinq organismes officiels, dont celui qui a normalisé P-256, demandent de les quitter.

La position raisonnable est celle d'un incident dont on connaît l'existence et pas l'ampleur. On traite sans délai ce qui est facile et très exposé, on planifie le reste avec une date, et l'on garde la possibilité d'accélérer.

[^usg]: NIST, [*USG Follow-Up Joint Statement on Post Quantum Cryptography*](https://www.nist.gov/news-events/news/2026/12/usg-follow-joint-statement-post-quantum-cryptography), 30 décembre 2026.
[^symb]: Symbolic Software, [*How to Interpret the NSA's Followup Guidance*](https://symbolic.software/blog/2026-12-31-usg-post-quantum-follow-up/), 31 décembre 2026.

---


## Chapitre 21 — Le nouveau calendrier

### 21.1 Les dates du NIST

Le NIST tient désormais une page de référence, qui remplace les échéances de ses documents antérieurs, notamment IR 8547.[^tl21] Beaucoup d'articles et de présentations citent encore 2030 et 2035. Ils sont périmés pour ce qui concerne le NIST.

| Quand | Ce qui change |
|---|---|
| **Depuis le 30 décembre 2026** | Courbes de moins de 384 bits **dépréciées**, dont P-256 et Ed25519. Anciens paramètres Diffie-Hellman **interdits** |
| **Après le 31 décembre 2027** | Ces courbes sont **interdites** pour toute nouvelle protection |
| **Après le 31 décembre 2028** | RSA (toutes tailles), Diffie-Hellman classique, P-384 et P-521 **dépréciés** |
| **Après le 31 décembre 2032** | Interdiction générale **prévue** des algorithmes vulnérables au quantique |

*Déprécié* signifie : encore permis, à ses risques. *Interdit* vise la création d'une protection. On peut toujours vérifier une signature ancienne ou relire des données déjà chiffrées.

### 21.2 Une exception utile

Un algorithme interdit seul peut rester **une composante** d'un échange hybride, si l'autre composante est approuvée. Un échange qui associe une courbe de 256 bits à ML-KEM n'est donc pas à démonter à la fin de 2027. La même logique vaut pour une double signature.

### 21.3 Et en Europe ?

Le calendrier du NIST s'impose aux administrations américaines et à leurs fournisseurs. Il influence tous les éditeurs, donc tout le monde.

L'ANSSI demande de migrer les systèmes sensibles d'ici **fin 2030**, et juge déraisonnable d'acheter après cette date un produit sans post-quantique.[^lmi] Elle recommande l'hybridation. Depuis le 18 décembre, elle conseille au moins 384 bits pour les courbes et 3 072 pour RSA pendant la transition.[^ecc21] L'Union européenne vise la fin de 2030 pour les cas à haut risque et 2035 pour le reste.[^ue]

Quand deux calendriers coexistent, on retient le plus proche pour les systèmes exposés et ceux qui interagissent avec des partenaires américains.

[^tl21]: NIST, [*Transition Timelines*](https://csrc.nist.gov/projects/crypto-transitions/timelines), consulté le 31 décembre 2026.
[^lmi]: Le Monde informatique, [*IA et cryptographie : l'ANSSI maintient le cap sur 2030*](https://www.lemondeinformatique.fr/cybersecurite-conformite/ia-et-cryptographie-l-anssi-maintient-le-cap-sur-2030), décembre 2026.
[^ecc21]: ANSSI, [*Courbes elliptiques et transition post-quantique*](https://cyber.gouv.fr/actualites/courbes-elliptiques-et-transition-post-quantique/), 18 décembre 2026.
[^ue]: Commission européenne, [*Coordinated Implementation Roadmap*](https://digital-strategy.ec.europa.eu/en/library/coordinated-implementation-roadmap-transition-post-quantum-cryptography), juin 2025.

---


## Chapitre 22 — Que faire des courbes de 256 bits ?

On distingue selon ce qu'elles protègent. La date du 15 mars 2027 vient de l'annonce de Google sur Chrome.[^chr22]

| Usage | Risque | Conduite |
|---|---|---|
| Échange de clé **seul** (X25519, P-256) | Ce qui est enregistré aujourd'hui serait lisible plus tard | Passer à un échange **hybride** dès maintenant |
| Échange **hybride** avec ML-KEM | Couvert par ML-KEM | Garder |
| Autorité de certification publique | Refusée par Chrome dès le 15 mars 2027 | Vérifier sa chaîne et changer |
| Autorité interne | Un faux certificat ouvrirait tout | Remplacer en 2027 |
| Certificat de serveur, de courte durée | Il faut casser la clé avant l'expiration | Renouveler en P-384 ou RSA 3 072 au prochain cycle |
| Clé SSH d'administrateur | Longue durée, accès puissant | Remplacer en 2027 |
| Signature de logiciel embarqué | Vérifiée pendant des années | Priorité, voir chapitre 26 |
| Clé d'accès (*passkey*) | Liée au matériel et au service | Suivre l'évolution des fournisseurs ; reste très supérieure au mot de passe |
| Portefeuille de cryptomonnaie | Clé publique visible, valeur immédiate | Suivre les annonces du réseau concerné |

Pour les clés d'accès, une mauvaise réaction serait de revenir aux mots de passe. Un risque théorique futur ne justifie pas de rouvrir la porte à l'hameçonnage d'aujourd'hui.

**P-384 est un répit.** Sa dépréciation est déjà datée. On l'adopte quand le changement est facile et que le post-quantique n'est pas disponible. On évite de lancer un grand projet pour atteindre P-384, puis un second, deux ans plus tard, pour en sortir.

> **Fil rouge, épisode 3**
>
> Le 31 décembre à 8 h, Inès lit la déclaration de la veille. Le groupe 24 est cité, noir sur blanc. Elle appelle le notaire, qui est au ski. À 15 h, l'ancien stagiaire se connecte depuis son agence, et le tunnel passe au groupe 20. La mesure est provisoire, et elle l'écrit dans le registre avec une date de fin.
>
> « Vous avez de la chance que je retienne les mots de passe, dit-il.
> — C'est justement le deuxième point que je voulais aborder. »

[^chr22]: Google, [*Keeping HTTPS connections safe in Chrome*](https://blog.google/security/keeping-https-connections-safe-in-chrome/), 3 décembre 2026, mis à jour le 11.

---
