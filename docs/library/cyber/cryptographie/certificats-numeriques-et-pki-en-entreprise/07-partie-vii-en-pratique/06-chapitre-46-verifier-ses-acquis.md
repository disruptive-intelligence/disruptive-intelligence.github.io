---
title: Chapitre 46 — Vérifier ses acquis
source: Cyber/03 Cryptographie/Certificats numériques et PKI en entreprise.md
note: Certificats numériques et PKI en entreprise
up:
- - Certificats numériques et PKI en entreprise
  - ../index.md
- - Partie VII — En pratique
  - index.md
---

Chaque réponse est repliée : réfléchir avant de l'ouvrir.

??? question "1. Un certificat X.509 contient-il la clé privée ?"
    **Non.** Il contient la clé publique, l'identité, les usages et la signature de l'autorité. Un fichier PFX peut en
    revanche regrouper le certificat et la clé privée.

??? question "2. Quelqu'un récupère une copie de ton certificat public. Peut-il se faire passer pour toi ?"
    **Non.** Pour s'authentifier, il faut prouver la possession de la clé privée en signant un défi aléatoire. Le
    certificat seul est public : tous ceux à qui il se présente en reçoivent une copie.

??? question "3. Quelle clé sert à signer, et laquelle à vérifier ?"
    On **signe** avec sa clé **privée** ; les autres **vérifient** avec la clé **publique** contenue dans le certificat.

??? question "4. Un document signé électroniquement est-il chiffré ?"
    **Non, pas nécessairement.** La signature garantit l'origine et l'intégrité, pas la confidentialité. Le document
    peut rester lisible par tous.

??? question "5. Quelle est la différence entre un certificat machine et un certificat utilisateur ?"
    Le certificat machine identifie un **équipement** (magasin *Local Machine*, disponible avant l'ouverture de
    session) ; le certificat utilisateur identifie une **personne** (magasin *Current User*).

??? question "6. À quoi sert le TPM vis-à-vis d'un certificat ?"
    À **protéger la clé privée** : elle est générée et utilisée dans le TPM, qui ne la remet jamais. Le certificat,
    lui, est public.

??? question "7. Supprimer un certificat de son poste suffit-il à le rendre inutilisable ?"
    **Non.** Il faut le **révoquer** auprès de l'autorité. Une copie de la clé (PFX exporté) resterait utilisable
    jusqu'à l'expiration.

??? question "8. Le VPN refuse un certificat valide, non expiré, avec sa clé privée. Que vérifier en premier ?"
    Les **usages** : l'EKU *Client Authentication* est-il présent ? Puis la chaîne (l'AC est-elle acceptée par le VPN ?)
    et la révocation.

??? question "9. Pourquoi l'autorité racine est-elle maintenue hors ligne ?"
    Pour limiter l'exposition de sa clé privée : sa compromission remettrait en cause **toute** la hiérarchie. Elle ne
    sert qu'à signer les AC intermédiaires et à publier sa CRL.

??? question "10. Une clé FIDO2 utilise-t-elle un certificat X.509 pour chaque authentification ?"
    **Non.** FIDO2 crée une paire de clés par service, sans autorité de certification. Seul un certificat
    d'attestation peut prouver le modèle du token.

??? question "11. Que se passe-t-il si la CRL de l'AC racine expire ?"
    Les systèmes ne peuvent plus vérifier la révocation des certificats de la hiérarchie : selon les applications,
    ils les refusent tous. C'est pourquoi la republication de la CRL de la racine hors ligne est planifiée.

??? question "12. Pourquoi un modèle de certificat où « le sujet est fourni dans la demande » est-il dangereux ?"
    Si ce modèle porte un EKU d'authentification et qu'un utilisateur ordinaire peut s'y inscrire sans approbation,
    il peut demander un certificat **au nom d'un administrateur** (ESC1) et s'authentifier comme lui.

??? question "13. Un certificat de signature a expiré. Les documents signés l'an dernier sont-ils invalides ?"
    **Pas automatiquement.** Si la signature est horodatée et que les éléments de validation ont été conservés
    (niveau LT), elle reste vérifiable après l'expiration du certificat.

??? question "14. Pourquoi archive-t-on les clés de chiffrement, mais jamais les clés de signature ?"
    Perdre une clé de chiffrement rend les données illisibles : l'entreprise en garde une copie. Une copie d'une clé
    de signature permettrait de signer à la place du titulaire et ruinerait la non-répudiation.

??? question "15. Le PIN Windows Hello est-il un mot de passe plus court ?"
    **Non.** Il est lié à **un** poste et ne circule pas sur le réseau : il déverrouille localement la clé dans le TPM,
    qui bloque la force brute. Volé seul, il ne sert à rien.

??? question "16. Quelle est la différence entre une AE déléguée et un mandataire de certification ?"
    L'**AED** est une composante de l'IGC : par délégation de l'AE, elle vérifie, saisit et remet sur son périmètre,
    avec un poste et un certificat opérateur. Le **mandataire** représente une entité cliente : il vérifie l'identité
    des porteurs de son entité et dépose leurs dossiers, sans accès aux outils de l'IGC ni aux clés des porteurs.

??? question "17. Pourquoi la clé de confidentialité est-elle souvent générée par l'AC, et non dans la carte ?"
    Parce que l'AC doit en garder une copie (**séquestre**) pour pouvoir la recouvrer. Les clés d'authentification et
    de signature, elles, sont générées dans la carte et n'en sortent jamais.

??? question "18. Un « certificat RGS deux étoiles » : qu'est-ce que cela dit, et que ne dit-il pas ?"
    Il dit le **niveau de garantie** : clé sur support matériel qualifié, identité vérifiée en face-à-face. Il ne dit
    ni l'**usage** (authentification, signature, confidentialité), ni le titulaire, ni l'émetteur : il faut lire l'EKU,
    le sujet et l'OID de la politique.

??? question "19. Quel est le risque propre à un poste d'autorité d'enregistrement compromis ?"
    Il permet de fabriquer des cartes **parfaitement valides** au nom de n'importe qui, puisque c'est la chaîne
    d'enregistrement qui garantit l'identité. D'où le poste dédié, la carte opérateur, le code à usage unique du
    porteur et la revue des journaux par un contrôleur.

??? question "20. Un téléphone sécurisé de type Cryptosmart est perdu. Que faire ?"
    **Révoquer** son certificat dans la console d'administration de la solution : le téléphone ne peut plus joindre
    la passerelle. La clé, dans la carte à puce du téléphone, ne peut pas être copiée.

??? question "21. Pourquoi un document signé avec la PKI interne apparaît-il « validité inconnue » chez un partenaire ?"
    Parce que la racine interne n'est approuvée que sur les postes de l'entreprise. Pour l'extérieur, il faut un
    certificat d'un prestataire reconnu (liste de confiance européenne ou AATL).

??? question "22. Une CSR demande un SAN `admin@entreprise.fr`. L'AC doit-elle le reprendre tel quel ?"
    **Non.** La CSR est une demande : une AC bien configurée reconstruit le sujet et le SAN à partir de l'annuaire, ou
    vérifie que le demandeur a droit à ces noms. Accepter le nom fourni sur un modèle d'authentification, c'est ESC1.

??? question "23. Un site a un certificat P-384 signé par une intermédiaire P-256. Que se passe-t-il le 15 mars 2027 ?"
    Chrome et Edge le **refusent** : c'est la clé de l'**autorité** qui compte. À l'inverse, un certificat P-256 signé
    par une autorité RSA reste accepté. Une PKI interne approuvée localement n'est pas concernée par ce blocage.

??? question "24. Une liaison mTLS entre deux entreprises tombe juste après un renouvellement réussi. Pourquoi ?"
    Les autorités publiques ne mettent plus l'EKU **Client Authentication** dans leurs certificats TLS. Le nouveau
    certificat est valide comme serveur, plus comme client. Solution : un certificat client de PKI privée.

??? question "25. Un certificat frauduleux au nom d'un administrateur est révoqué et la CRL publiée. Est-ce fini ?"
    **Non.** Les tickets et jetons déjà obtenus restent valables, les caches gardent l'ancienne CRL, et le modèle
    vulnérable peut servir de nouveau. Il faut aussi désactiver le compte, fermer le modèle et chercher les autres
    certificats émis.

??? question "26. Peut-on migrer une AC vers le post-quantique en la renouvelant avec une clé ML-DSA ?"
    **Non.** Une AC existante ne se convertit pas. On construit une hiérarchie **parallèle** et on déplace les usages
    un par un.

??? question "27. La clé de l'AC a été volée. Pourquoi l'audit de l'AC ne montre-t-il rien ?"
    Parce que l'attaquant signe **ailleurs**, avec sa copie. L'AC n'a reçu aucune demande : ni événement 4886 ou 4887,
    ni ligne dans sa base. On le voit seulement à l'usage, dans les 4768 des contrôleurs de domaine.

??? question "28. Pourquoi l'échange de clés hybride est-il plus urgent que les certificats post-quantiques ?"
    Un trafic enregistré **aujourd'hui** pourra être déchiffré plus tard. Une signature, elle, doit être falsifiée au
    moment de la connexion : tant que l'attaque n'existe pas, le certificat protège encore.
