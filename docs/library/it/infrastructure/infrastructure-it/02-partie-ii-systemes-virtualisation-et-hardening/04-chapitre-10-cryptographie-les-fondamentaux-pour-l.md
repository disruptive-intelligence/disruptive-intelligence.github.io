---
title: 'Chapitre 10 — Cryptographie : les fondamentaux pour l''infrastructure'
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Infrastructure IT.md
note: Infrastructure IT
up:
- - Infrastructure IT
  - ../index.md
- - Partie II — Systèmes, virtualisation et hardening
  - index.md
---

**Chiffrement symétrique** (AES-256 — même clé pour chiffrer et déchiffrer, rapide, utilisé pour les données au repos et le trafic en transit ; le problème : comment transmettre la clé de manière sécurisée ?). **Chiffrement asymétrique** (RSA, ECC — paire clé publique/clé privée ; ce que la clé publique chiffre, seule la clé privée le déchiffre, et ce que la clé privée signe, tout le monde peut le vérifier avec la clé publique ; plus lent, il sert à se mettre d'accord sur une clé et à signer, ce qui en fait le fondement de TLS et de SSH). **Hachage** (SHA-256, SHA-3 — empreinte irréversible de taille fixe, utilisée pour vérifier l'intégrité des fichiers et les signatures ; bcrypt, Argon2 — fonctions de hachage adaptatives pour les mots de passe, conçues pour être lentes → résistantes au brute force ; MD5 et SHA-1 sont obsolètes — collisions démontrées, ne plus utiliser).

**PKI** (Public Key Infrastructure — l'infrastructure de confiance pour les certificats) : les autorités de certification (CA) émettent des certificats qui lient une identité à une clé publique. La chaîne de confiance (Root CA → Intermediate CA → certificat serveur). La révocation (CRL — Certificate Revocation List, OCSP — Online Certificate Status Protocol). Let's Encrypt et l'automatisation ACME (certificats gratuits, renouvelés automatiquement).

**Certificats X.509** : SAN (Subject Alternative Name — un certificat peut couvrir plusieurs domaines), wildcard (*.example.com), durée de validité (200 jours au plus pour un certificat public émis depuis le 15 mars 2026, 100 jours à partir du 15 mars 2027, puis 47 jours à partir du 15 mars 2029 ;[^cab-2] Let's Encrypt, à 90 jours par défaut, descend à 64 jours en février 2027 puis à 45 jours en février 2028[^le]). Erreurs courantes : certificats expirés en production (alerte ignorée → les utilisateurs cliquent « continuer » → perte de l'habitude de vérifier les certificats), certificats auto-signés en production (pas de chaîne de confiance vérifiable), clés privées stockées sur le serveur web sans protection.

**Chiffrement au repos** : FDE (Full Disk Encryption — BitLocker sur Windows, LUKS sur Linux), TDE (Transparent Data Encryption — chiffrement de la base de données au niveau du moteur), chiffrement de fichiers. **Chiffrement en transit** : TLS 1.2/1.3 (le handshake — les deux machines fabriquent ensemble une clé temporaire, le certificat prouve l'identité du serveur, puis le trafic est chiffré en symétrique ; cipher suites — combinaisons d'algorithmes ; PFS — Perfect Forward Secrecy — même si la clé privée est compromise plus tard, les sessions passées restent protégées), mTLS (authentification mutuelle — le client ET le serveur présentent un certificat, utilisé entre microservices et dans les architectures Zero Trust).

## Une histoire en trois besoins

Les noms d'algorithmes font oublier que la cryptographie répond à des questions simples. Personne d'autre ne peut-il lire ce message ? C'est le chiffrement. A-t-il été modifié ? C'est l'empreinte, protégée par une clé. Vient-il bien de cette personne ? C'est la signature. Beaucoup d'erreurs viennent d'une confusion entre ces trois besoins, par exemple quand on croit qu'un fichier chiffré est forcément authentique, ou qu'une empreinte publiée à côté d'un fichier prouve quelque chose si le même serveur héberge les deux.

En pratique, on combine. Pour envoyer un gros fichier, on tire au hasard une clé symétrique, on chiffre le fichier avec elle parce que c'est rapide, puis on protège cette petite clé avec la clé publique du destinataire. TLS suit la même logique, avec une clé nouvelle à chaque connexion. Même si quelqu'un vole plus tard la clé privée du serveur, il ne peut pas relire les échanges d'hier.

## La clé compte plus que l'algorithme

AES-256 n'a pas été cassé. En revanche, on trouve tous les jours une clé posée dans le même dossier que les données qu'elle protège. Le chiffrement déplace le problème : il fallait protéger mille fichiers, il faut maintenant protéger une clé, savoir qui y a accès, la remplacer et ne jamais la perdre. Une sauvegarde chiffrée dont la clé n'existait que sur le serveur détruit est une sauvegarde perdue.

Le chiffrement du disque montre bien les limites à garder en tête. Il protège l'ordinateur oublié dans un train, éteint. Il ne protège pas d'un programme malveillant qui tourne sur la machine allumée, puisque le système déchiffre pour lui comme pour vous. De même, le chiffrement transparent d'une base protège un disque volé, pas une injection SQL.

## Préparer l'après-RSA

Un ordinateur quantique assez puissant pourrait casser les algorithmes asymétriques actuels, RSA et courbes elliptiques. Personne ne sait dire quand il existera. Mais un attaquant peut enregistrer aujourd'hui des échanges chiffrés pour les lire dans quinze ans, ce qui concerne déjà les secrets à longue vie.

Le NIST a publié en août 2024 les premières normes résistantes, dont ML-KEM pour l'échange de clés.[^pqc] Les navigateurs et plusieurs grands services l'utilisent déjà, combiné avec un algorithme classique, pour qu'il suffise que l'un des deux tienne. Pour une entreprise, le premier travail n'est pas de tout remplacer. Il consiste à savoir où elle utilise la cryptographie, quelles données doivent rester secrètes longtemps, et quels équipements ne pourront jamais être mis à jour.

[^cab-2]: CA/Browser Forum, [vote SC-081v3 sur la réduction de la durée des certificats](https://cabforum.org/2025/04/11/ballot-sc081v3-introduce-schedule-of-reducing-validity-and-data-reuse-periods/), avril 2025.
[^le]: Let's Encrypt, [Decreasing Certificate Lifetimes to 45 Days](https://letsencrypt.org/2025/12/02/from-90-to-45), 2 décembre 2025.
[^pqc]: NIST, [FIPS 203, ML-KEM](https://csrc.nist.gov/pubs/fips/203/final), août 2024.

---
