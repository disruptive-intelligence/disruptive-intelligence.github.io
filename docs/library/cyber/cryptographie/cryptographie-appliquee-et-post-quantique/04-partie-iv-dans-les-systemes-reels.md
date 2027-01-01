---
title: Partie IV — Dans les systèmes réels
source: Cyber/03 Cryptographie/Cryptographie appliquée et post-quantique.md
note: Cryptographie appliquée et post-quantique
up:
- - Cryptographie appliquée et post-quantique
  - index.md
---

## Chapitre 15 — TLS

### 15.1 Une connexion en trois temps

En TLS 1.3, le navigateur envoie d'emblée sa part d'échange de clé. Le serveur répond avec la sienne, son certificat et une signature qui prouve qu'il possède la clé de ce certificat. Les données peuvent partir après un seul aller-retour.

Deux mécanismes asymétriques interviennent, et il faut les distinguer : le **groupe**, qui établit le secret, et la **signature**, qui authentifie.

### 15.2 Regarder

On peut observer ces choix sur n'importe quel site. Voici deux résultats obtenus le 31 décembre 2026 avec OpenSSL 3.5.

```bash
openssl s_client -connect exemple.fr:443 -groups X25519MLKEM768:X25519 </dev/null
```


| | Un site hébergé sur GitHub Pages | cloudflare.com |
|---|---|---|
| Groupe négocié | X25519MLKEM768 | X25519MLKEM768 |
| Signature du serveur | RSA, clé de 2 048 bits | ECDSA P-256 |
| Chiffrement | AES-128-GCM | AES-256-GCM |

L'échange de clé est **déjà** post-quantique, sans que personne s'en soit aperçu. La signature reste classique. Fin octobre 2025, Cloudflare annonçait que plus de la moitié du trafic humain passant par son réseau utilisait un échange post-quantique.[^cf15] Ce contraste entre l'échange, en avance, et la signature, en retard, se retrouve partout.

### 15.3 Ses réglages

TLS 1.3 en premier, TLS 1.2 pour les clients anciens, rien en dessous. Le groupe `X25519MLKEM768` en tête. Pas de Diffie-Hellman à groupes anciens. Un renouvellement automatique des certificats, dont la durée de vie raccourcit. L'échange post-quantique n'existe qu'en TLS 1.3 : un serveur bloqué en 1.2 est donc un obstacle à la migration.

[^cf15]: Cloudflare, [*State of the post-quantum Internet in 2025*](https://blog.cloudflare.com/pq-2025/), octobre 2025.

---


## Chapitre 16 — SSH

### 16.1 Deux sortes de clés

Le serveur a une **clé d'hôte**, qui prouve son identité. L'utilisateur a la sienne, qui prouve la sienne. À cela s'ajoute l'échange de clé de la session. Trois mécanismes, trois calendriers.

### 16.2 L'échange est en avance

OpenSSH utilise par défaut un échange hybride depuis la version 9.0, en 2022, et ML-KEM depuis la version 10.0. La version 10.1 avertit l'utilisateur lorsque le serveur n'en propose pas. Mettre à jour les deux extrémités suffit.

```bash
ssh -Q kex | grep -E 'mlkem|sntrup'
ssh -v serveur 2>&1 | grep 'kex: algorithm'
```


### 16.3 Les clés changent

La version 10.7, publiée le 28 décembre 2026, a changé le type créé par défaut par `ssh-keygen`, d'Ed25519 à **ECDSA P-384**. Elle prend en charge des signatures composites, qui associent ML-DSA et une signature classique, et annonce que les prochaines versions désactiveront plus fermement les échanges non post-quantiques.[^ossh]

En attendant que tous les serveurs acceptent ces signatures composites, on crée les nouvelles clés en P-384, ou en RSA de 3 072 bits ou plus. On en profite surtout pour faire ce que l'on repoussait : retirer les clés dont personne ne connaît le propriétaire. C'est un gain immédiat, quel que soit l'algorithme.

[^ossh]: OpenSSH, [notes de la version 10.7](https://www.openssh.com/txt/release-10.7), 28 décembre 2026.

---


## Chapitre 17 — Les VPN

### 17.1 IPsec

Un tunnel IPsec négocie ses paramètres avec IKE. Les groupes d'échange y portent des numéros, et beaucoup de tunnels fonctionnent avec ceux choisis le jour de leur installation.

| Groupe | Nature | Que faire |
|---|---|---|
| 1, 2, 5 | Anciens, trop petits | Retirer |
| **22, 23, 24** | Diffie-Hellman à petits sous-groupes | Retirer **immédiatement** |
| 14 | 2 048 bits | Remplacer |
| 15, 16 | 3 072 et 4 096 bits | Acceptables en transition |
| 19 | P-256 | Remplacer |
| **20**, 21 | P-384, P-521 | Transition |
| Échange additionnel ML-KEM | Hybride | Cible |

Les groupes 22 à 24 étaient déjà déconseillés par l'IETF depuis 2017. Ils figurent parmi les mécanismes que les agences américaines demandent d'éliminer sans délai.

Une norme permet d'ajouter un échange post-quantique à un échange classique dans IKEv2. Les éditeurs la déploient. On demande à chacun une **version** et une date.

### 17.2 WireGuard

WireGuard a fait un choix radical : une seule combinaison d'algorithmes, sans négociation. C'est simple et robuste, et cela interdit d'en changer sans changer de version du protocole. Il repose sur X25519. Il accepte cependant une **clé partagée** supplémentaire par correspondant, qui protège contre un déchiffrement futur, à condition de la distribuer par un canal sûr. Pour des données durables, c'est une mesure provisoire facile.

### 17.3 En attendant

Un tunnel que l'on ne peut pas modifier tout de suite se protège par une **seconde couche** : du TLS hybride à l'intérieur, une restriction stricte des adresses, un segment isolé. C'est la recommandation même des agences pour les équipements qui ne peuvent être mis à jour aussitôt.

> **Fil rouge, épisode 2**
>
> Inès cesse d'envoyer des questionnaires et regarde le réseau. Le tunnel vers le notaire, installé en 2015, négocie le groupe 24. Il transporte des successions et des certificats médicaux.
>
> Le technicien du notaire répond qu'il ne sait pas modifier le boîtier : « C'est le stagiaire qui l'avait installé. » Elle demande où est ce stagiaire. Il dirige aujourd'hui une agence immobilière, et il se souvient du mot de passe.

---


## Chapitre 18 — Données au repos et messageries

### 18.1 Le disque

BitLocker, LUKS et FileVault emploient AES. Ils ne sont **pas** concernés par les alertes sur l'asymétrique. Leur point faible est ailleurs : un déverrouillage automatique sans code, une clé de récupération mal rangée, une machine laissée allumée.

### 18.2 La base et la sauvegarde

Le chiffrement transparent d'une base protège les fichiers volés, pas les requêtes d'un compte compromis. Pour les champs les plus sensibles, on chiffre dans l'**application**, avec le contexte en données associées.

Pour une sauvegarde, on se pose deux questions. Où est la clé, si le système central a disparu ? Et comment la clé est-elle **transportée** ? Un fichier chiffré en AES dont la clé est enveloppée par RSA dépend de RSA.

### 18.3 Les messageries

Signal a ajouté un échange post-quantique en 2023, puis l'a étendu au renouvellement continu des clés en 2025. iMessage a suivi en 2024. Le courrier chiffré, S/MIME ou OpenPGP, évolue plus lentement, alors qu'il conserve des messages pendant des décennies. C'est un cas typique de donnée à traiter tôt.

---


## Chapitre 19 — La vie d'une clé

### 19.1 De la naissance à la destruction

Une clé naît, se distribue, sert, se remplace, se révoque, s'archive et se détruit. À chaque étape, on doit pouvoir répondre à quatre questions : qui en est responsable, où elle se trouve, quand elle expire, comment on la remplace en urgence.

La plupart des accidents viennent de l'une de ces réponses manquantes. Une clé perdue équivaut à des données détruites. Une clé copiée partout équivaut à des données publiques.

### 19.2 L'enveloppe

On ne chiffre pas un million de dossiers avec une seule clé. On donne à chaque dossier sa **clé de données**, et l'on chiffre ces clés avec une **clé maîtresse**, rangée dans un service spécialisé ou un module matériel.

```mermaid
flowchart LR
    M["Clé maîtresse<br/>dans un module"] -->|enveloppe| D1["Clé du dossier 1"]
    M -->|enveloppe| D2["Clé du dossier 2"]
    D1 --> F1["Dossier 1 chiffré"]
    D2 --> F2["Dossier 2 chiffré"]
```


Pour changer la clé maîtresse, on réenveloppe les petites clés, sans toucher aux dossiers. Pour détruire un dossier de façon certaine, on détruit sa clé. Et le jour où il faut changer d'algorithme d'enveloppe, le travail est limité.

### 19.3 Le module matériel

Un HSM garde les clés et effectue les opérations, sans jamais les laisser sortir. On demande au fournisseur s'il prend en charge ML-KEM et ML-DSA, par une mise à jour ou par un changement de matériel. La réponse détermine souvent le calendrier de toute la migration.

---
