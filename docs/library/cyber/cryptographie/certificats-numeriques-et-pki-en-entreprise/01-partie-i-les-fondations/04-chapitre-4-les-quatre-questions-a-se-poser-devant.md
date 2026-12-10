---
title: Chapitre 4 — Les quatre questions à se poser devant un certificat
source: Cyber/03 Cryptographie/Certificats numériques et PKI en entreprise.md
note: Certificats numériques et PKI en entreprise
up:
- - Certificats numériques et PKI en entreprise
  - ../index.md
- - Partie I — Les fondations
  - index.md
---

Un certificat décrit une identité et des usages. Le TPM, le token USB ou le HSM servent principalement à protéger la clé privée associée. Il faut donc toujours distinguer quatre questions :

| Question | Exemples de réponses | Où le voir |
|---|---|---|
| **À qui appartient-il ?** | Utilisateur, poste, serveur, application | Champs *Subject* et *SAN* |
| **À quoi sert-il ?** | Authentification, signature, chiffrement | Extensions *Key Usage* et *EKU* |
| **Où est protégée sa clé privée ?** | Logiciel, TPM, token USB, carte à puce, HSM | Fournisseur cryptographique (CSP/KSP) |
| **Qui l'a délivré ?** | Autorité interne ou externe | Champ *Issuer* et chemin de certification |

Ces quatre dimensions se combinent. Par exemple : un **certificat utilisateur d'authentification dont la clé privée est protégée par le TPM du poste, délivré par la PKI interne de l'entreprise**.

**Le réflexe à avoir au travail :** chaque fois que quelqu'un parle d'un certificat, se demander à qui il appartient, à quoi il sert, où se trouve sa clé privée et quelle autorité l'a délivré. Avec ces quatre questions, on comprend l'essentiel des discussions techniques, même quand plusieurs technologies sont combinées.

---
