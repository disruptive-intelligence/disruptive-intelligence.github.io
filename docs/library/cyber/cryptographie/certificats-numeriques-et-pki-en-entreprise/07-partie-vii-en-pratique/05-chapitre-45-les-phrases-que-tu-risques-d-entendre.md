---
title: Chapitre 45 — Les phrases que tu risques d'entendre au travail
source: Cyber/03 Cryptographie/Certificats numériques et PKI en entreprise.md
note: Certificats numériques et PKI en entreprise
up:
- - Certificats numériques et PKI en entreprise
  - ../index.md
- - Partie VII — En pratique
  - index.md
---

| Ce que dit ton collègue | Ce que cela signifie |
|---|---|
| « On pousse le certificat par GPO. » | On automatise son déploiement ou son enrôlement via Active Directory. |
| « Le cert est dans le store machine. » | Le certificat est dans le magasin de l'ordinateur (`certlm.msc`). |
| « On provisionne le token. » | On initialise le token et on configure ses identifiants, clés et certificats. |
| « La clé est dans le TPM. » | La clé privée est protégée par les mécanismes du TPM. |
| « On fait du rekey. » | On génère une nouvelle paire de clés au renouvellement. |
| « Le cert n'a pas le bon EKU. » | Il ne possède pas l'usage applicatif attendu. |
| « La clé n'est pas exportable. » | Elle ne peut pas être extraite par les mécanismes d'exportation prévus. |
| « La CRL est expirée. » | Les informations de révocation ne sont plus à jour : les certificats deviennent invérifiables. |
| « Il manque l'intermédiaire. » | La chaîne de confiance est incomplète. |
| « On fait tourner les certificats. » | On les remplace périodiquement, éventuellement avec de nouvelles clés. |
| « Le template est publié. » | Le modèle est disponible à la délivrance sur une autorité. |
| « Il faut un PFX. » | On demande un conteneur de certificat, généralement avec sa clé privée. |
| « Le cert est autosigné. » | Le certificat est signé avec sa propre clé privée. |
| « On fait de l'auth forte. » | On utilise un mécanisme d'authentification aux garanties renforcées. |
| « Il faut du passwordless. » | On veut s'authentifier sans mot de passe traditionnel. |
| « On fait de la CBA. » | On utilise une authentification basée sur les certificats. |
| « Il faut onboarder le device. » | On enregistre et configure l'équipement dans l'infrastructure (Intune, AD). |
| « On fait de l'attestation TPM. » | On vérifie des propriétés de confiance du TPM ou d'une clé. |
| « Le cert n'est pas mappé. » | Le système ne parvient pas à associer le certificat à un compte. |
| « La racine est offline. » | L'AC racine est éteinte et hors réseau ; on ne la rallume que pour signer. |
| « Il y a un ESC1 sur le template. » | Le modèle permet de demander un certificat au nom d'un autre compte. |
| « On passe en full enforcement. » | Le contrôleur de domaine exige un mapping fort des certificats. |
| « Le serveur ne staple pas. » | Le serveur TLS ne joint pas de réponse OCSP à la connexion. |
| « C'est un certificat RGS deux étoiles. » | Le niveau de garantie : clé sur support matériel qualifié, identité vérifiée en face-à-face. |
| « Le certificat est double usage. » | Une même clé sert à l'authentification et à la signature ; la confidentialité a son propre certificat. |
| « Il faut passer par le mandataire. » | La demande doit être constituée et signée par le mandataire de certification de l'entité. |
| « Passe à l'AED pour ta carte. » | Rends-toi au guichet de l'autorité d'enregistrement déléguée de ta direction, avec une pièce d'identité. |
| « On va recouvrer ta clé. » | On réinjecte ta clé de confidentialité séquestrée dans ta nouvelle carte, pour relire tes anciens mails chiffrés. |
| « Ta carte est zéroïsée. » | La carte temporaire a été effacée pour être réutilisée. |
| « Il me faut une CSR avec tous les SAN. » | Génère la demande sur le serveur, avec tous les noms par lesquels il sera appelé. |
| « Qui est RCS sur ce certificat ? » | Qui est le responsable nommé de ce certificat serveur, celui qui reçoit les alertes d'expiration ? |
| « C'est un DV, pas un OV. » | L'autorité publique a vérifié la possession du domaine, pas l'identité de l'organisation. |
| « On est en hybride. » | À faire préciser : TLS hybride (classique + post-quantique), chiffrement hybride (symétrique + asymétrique) ou annuaire hybride (AD + Entra ID). |
| « La chaîne passe par une P-256. » | Une autorité de la chaîne a une clé P-256 : le certificat sera refusé par Chrome et Edge le 15 mars 2027. |
| « Il n'a plus le clientAuth. » | Le certificat public renouvelé ne permet plus le mTLS : il faut un certificat de PKI privée. |
| « On est crypto-agiles. » | On sait où sont nos algorithmes, et on peut en changer sans tout reconstruire. |
| « L'AC est patchée contre Certighost ? » | Le serveur AD CS a-t-il la mise à jour de juillet 2026 ? |
