---
title: Cryptographie appliquée et post-quantique
source: Cyber/03 Cryptographie/Cryptographie appliquée et post-quantique.md
format: cours
revue: '2026-12-31'
---

*Comprendre les briques, les employer sans les casser, et conduire la migration post-quantique avec les échéances de décembre 2026.*

**Cours complet — 32 chapitres • 7 parties • 6 annexes**

*cryptographie • chiffrement • AES • RSA • courbes elliptiques • TLS • SSH • ML-KEM • ML-DSA • post-quantique • hybridation*

---

## Avant-propos

La cryptographie a la réputation d'être une affaire de mathématiciens. Pour ceux qui la conçoivent, c'est vrai. Pour ceux qui l'emploient, elle tient en quelques questions concrètes. Que veut-on empêcher ? Quelle brique répond à ce besoin ? Où sont les clés ? Que se passera-t-il le jour où cette brique cassera ?

La dernière question est longtemps restée théorique. Elle ne l'est plus. Le 30 décembre 2026, cinq agences américaines ont nommé des algorithmes à remplacer rapidement, dont P-256 et Ed25519, qui protègent une grande partie du web et des accès d'administration. Le même jour, le NIST a avancé de plusieurs années la fin de ces algorithmes, puis celle de RSA. Une migration que beaucoup prévoyaient pour 2035 devient un projet de 2027.

Ce cours part de zéro et va jusqu'à cette migration. Les premières parties expliquent les briques et leurs pièges. Les suivantes les replacent dans TLS, SSH, les VPN et le stockage. Les dernières traitent des annonces de décembre, du calcul quantique et de la façon de conduire le changement.

[Certificats numériques et PKI en entreprise](../certificats-numeriques-et-pki-en-entreprise/index.md) approfondit les certificats et leurs autorités. On y renvoie plutôt que de le répéter.

> **À savoir.** Les programmes Python de ce cours ont été exécutés, et leurs résultats sont reproduits tels quels. Ce sont des **jouets** : ils montrent une idée et ne protègent rien. Les commandes OpenSSL de l'annexe C ont été exécutées avec OpenSSL 3.5.5. En production, on utilise des bibliothèques reconnues, et l'on n'écrit jamais ses propres primitives. Les faits datés sont à jour du 31 décembre 2026.

## Fil rouge : Opération SCELLÉ

La mutuelle Grand Large assure deux cent mille familles de la côte. Soixante agences, des dossiers médicaux conservés trente ans, un notaire partenaire relié par un tunnel que personne n'a touché depuis des années.

Inès Valcourt dirige l'infrastructure. Le mercredi 2 décembre 2026, au petit-déjeuner, une alerte sur son téléphone parle de chiffrement, d'intelligence artificielle et de la NSA. À 9 h, son directeur l'attend devant la machine à café : « Est-ce que nos données sont protégées ? » Inès répond la vérité : « Je sais qu'elles sont chiffrées. Je ne sais pas avec quoi. »

---

## Sommaire

- [Partie I — Les idées](01-partie-i-les-idees.md)
    - [Chapitre 1 — Ce que la cryptographie garantit](01-partie-i-les-idees.md#chapitre-1-ce-que-la-cryptographie-garantit)
    - [Chapitre 2 — La force d'une clé](01-partie-i-les-idees.md#chapitre-2-la-force-dune-cle)
    - [Chapitre 3 — Le hasard](01-partie-i-les-idees.md#chapitre-3-le-hasard)
    - [Chapitre 4 — Deux familles, un attelage](01-partie-i-les-idees.md#chapitre-4-deux-familles-un-attelage)
- [Partie II — Le symétrique](02-partie-ii-le-symetrique.md)
    - [Chapitre 5 — Chiffrer un bloc, chiffrer un fichier](02-partie-ii-le-symetrique.md#chapitre-5-chiffrer-un-bloc-chiffrer-un-fichier)
    - [Chapitre 6 — La valeur qui ne sert qu'une fois](02-partie-ii-le-symetrique.md#chapitre-6-la-valeur-qui-ne-sert-quune-fois)
    - [Chapitre 7 — Chiffrer et sceller ensemble](02-partie-ii-le-symetrique.md#chapitre-7-chiffrer-et-sceller-ensemble)
    - [Chapitre 8 — Empreintes et codes d'authentification](02-partie-ii-le-symetrique.md#chapitre-8-empreintes-et-codes-dauthentification)
    - [Chapitre 9 — Les mots de passe](02-partie-ii-le-symetrique.md#chapitre-9-les-mots-de-passe)
- [Partie III — L'asymétrique](03-partie-iii-l-asymetrique.md)
    - [Chapitre 10 — Se mettre d'accord en public](03-partie-iii-l-asymetrique.md#chapitre-10-se-mettre-daccord-en-public)
    - [Chapitre 11 — RSA](03-partie-iii-l-asymetrique.md#chapitre-11-rsa)
    - [Chapitre 12 — Les courbes elliptiques](03-partie-iii-l-asymetrique.md#chapitre-12-les-courbes-elliptiques)
    - [Chapitre 13 — Signer](03-partie-iii-l-asymetrique.md#chapitre-13-signer)
    - [Chapitre 14 — Les fuites de la mise en œuvre](03-partie-iii-l-asymetrique.md#chapitre-14-les-fuites-de-la-mise-en-uvre)
- [Partie IV — Dans les systèmes réels](04-partie-iv-dans-les-systemes-reels.md)
    - [Chapitre 15 — TLS](04-partie-iv-dans-les-systemes-reels.md#chapitre-15-tls)
    - [Chapitre 16 — SSH](04-partie-iv-dans-les-systemes-reels.md#chapitre-16-ssh)
    - [Chapitre 17 — Les VPN](04-partie-iv-dans-les-systemes-reels.md#chapitre-17-les-vpn)
    - [Chapitre 18 — Données au repos et messageries](04-partie-iv-dans-les-systemes-reels.md#chapitre-18-donnees-au-repos-et-messageries)
    - [Chapitre 19 — La vie d'une clé](04-partie-iv-dans-les-systemes-reels.md#chapitre-19-la-vie-dune-cle)
- [Partie V — Décembre 2026](05-partie-v-decembre-2026.md)
    - [Chapitre 20 — Ce qui a été annoncé](05-partie-v-decembre-2026.md#chapitre-20-ce-qui-a-ete-annonce)
    - [Chapitre 21 — Le nouveau calendrier](05-partie-v-decembre-2026.md#chapitre-21-le-nouveau-calendrier)
    - [Chapitre 22 — Que faire des courbes de 256 bits ?](05-partie-v-decembre-2026.md#chapitre-22-que-faire-des-courbes-de-256-bits)
- [Partie VI — Le post-quantique](06-partie-vi-le-post-quantique.md)
    - [Chapitre 23 — Ce que fait un ordinateur quantique](06-partie-vi-le-post-quantique.md#chapitre-23-ce-que-fait-un-ordinateur-quantique)
    - [Chapitre 24 — Récolter aujourd'hui, lire demain](06-partie-vi-le-post-quantique.md#chapitre-24-recolter-aujourdhui-lire-demain)
    - [Chapitre 25 — Cacher un secret dans du bruit](06-partie-vi-le-post-quantique.md#chapitre-25-cacher-un-secret-dans-du-bruit)
    - [Chapitre 26 — Signer avec des empreintes](06-partie-vi-le-post-quantique.md#chapitre-26-signer-avec-des-empreintes)
    - [Chapitre 27 — Les nouveaux noms](06-partie-vi-le-post-quantique.md#chapitre-27-les-nouveaux-noms)
    - [Chapitre 28 — Porter une ceinture et des bretelles](06-partie-vi-le-post-quantique.md#chapitre-28-porter-une-ceinture-et-des-bretelles)
- [Partie VII — Conduire la migration](07-partie-vii-conduire-la-migration.md)
    - [Chapitre 29 — Savoir ce que l'on a](07-partie-vii-conduire-la-migration.md#chapitre-29-savoir-ce-que-lon-a)
    - [Chapitre 30 — Dans quel ordre](07-partie-vii-conduire-la-migration.md#chapitre-30-dans-quel-ordre)
    - [Chapitre 31 — Pouvoir changer encore](07-partie-vii-conduire-la-migration.md#chapitre-31-pouvoir-changer-encore)
    - [Chapitre 32 — Une feuille de route](07-partie-vii-conduire-la-migration.md#chapitre-32-une-feuille-de-route)
- [Annexes](08-annexes.md)
    - [Annexe A — Choisir en une page](08-annexes.md#annexe-a-choisir-en-une-page)
    - [Annexe B — Auto-évaluation](08-annexes.md#annexe-b-auto-evaluation)
    - [Annexe C — Atelier : le post-quantique avec OpenSSL](08-annexes.md#annexe-c-atelier-le-post-quantique-avec-openssl)
    - [Annexe D — Exercices et corrigés](08-annexes.md#annexe-d-exercices-et-corriges)
    - [Annexe E — Glossaire](08-annexes.md#annexe-e-glossaire)
    - [Annexe F — Pour aller plus loin](08-annexes.md#annexe-f-pour-aller-plus-loin)
