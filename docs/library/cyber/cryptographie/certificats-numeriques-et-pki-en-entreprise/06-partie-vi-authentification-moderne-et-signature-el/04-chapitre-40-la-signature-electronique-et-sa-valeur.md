---
title: Chapitre 40 — La signature électronique et sa valeur juridique
source: Cyber/03 Cryptographie/Certificats numériques et PKI en entreprise.md
note: Certificats numériques et PKI en entreprise
up:
- - Certificats numériques et PKI en entreprise
  - ../index.md
- - Partie VI — AUTHENTIFICATION moderne et SIGNATURE électronique
  - index.md
---

## Le règlement eIDAS

Dans un contexte professionnel français et européen, la signature électronique est encadrée par le règlement **eIDAS** (règlement (UE) n° 910/2014, révisé en 2024 par le règlement (UE) 2024/1183, dit « eIDAS 2 », qui crée notamment le portefeuille européen d'identité numérique). Chaque État doit proposer au moins un portefeuille à la fin de 2026 ; certains acteurs privés devront l'accepter environ un an plus tard.[^eudi] Le portefeuille doit aussi permettre de signer.

Le règlement distingue plusieurs niveaux de signature :

| Niveau | Description simplifiée |
|---|---|
| Signature électronique simple (SES) | Tout mécanisme électronique de signature (case cochée, signature dessinée, code reçu par SMS) ; garanties variables |
| Signature électronique avancée (AdES) | Liée au signataire de manière univoque, permet de l'identifier, créée avec des moyens qu'il garde sous son contrôle exclusif, et détecte toute modification ultérieure |
| Signature avancée reposant sur un certificat qualifié | Signature avancée utilisant un certificat qualifié |
| Signature électronique qualifiée (QES) | Signature avancée reposant sur un certificat qualifié **et** créée avec un dispositif qualifié (QSCD) |

La signature électronique **qualifiée** a un effet juridique équivalent à celui d'une signature manuscrite dans toute l'Union européenne. Les autres signatures électroniques peuvent aussi avoir une valeur juridique : un juge ne peut pas les écarter au seul motif qu'elles sont électroniques, mais c'est alors à celui qui s'en prévaut d'en prouver la fiabilité.

Le règlement prévoit l'équivalent pour les organisations : le **cachet électronique**, qui atteste l'origine d'un document émis par une personne morale (factures, attestations générées automatiquement).

## Le certificat de signature qualifié

C'est un certificat qui répond aux exigences du règlement et qui est délivré par un **prestataire de services de confiance qualifié** (QTSP), inscrit sur la liste de confiance européenne. En France, l'ANSSI qualifie ces prestataires et publie leur liste.

Sa clé privée est protégée par un **dispositif qualifié de création de signature** (QSCD) : un token, une carte à puce, ou un **service de signature à distance** qualifié, où la clé est gardée dans le HSM du prestataire et activée par l'utilisateur (code reçu sur son téléphone, par exemple).

**Posséder un token USB et un certificat de signature ne suffit pas automatiquement à produire une signature qualifiée** : il faut un certificat qualifié, un dispositif qualifié et un format de signature conforme.

## Les termes associés à la signature

| Terme | Signification |
|---|---|
| PAdES | Format de signature adapté aux PDF (celle qu'affiche Adobe Reader) |
| XAdES | Format de signature adapté aux documents XML |
| CAdES | Format de signature basé sur CMS (fichiers quelconques, signature détachée `.p7s`) |
| JAdES | Format de signature pour JSON |
| QSCD | Dispositif qualifié de création de signature |
| QTSP | Prestataire de services de confiance qualifié |
| Timestamp | Horodatage |
| TSA | Autorité d'horodatage |
| LTV | Validation à long terme (*Long-Term Validation*) |

## Horodatage et validation à long terme

L'**horodatage** apporte une preuve qu'une donnée ou une signature existait à une date donnée : une autorité d'horodatage signe l'empreinte du document avec la date et l'heure.

C'est ce qui règle la question de l'expiration : **un document correctement signé reste vérifiable après l'expiration du certificat utilisé**, si l'on peut prouver que la signature a été faite pendant la validité du certificat (horodatage) et si l'on a conservé les éléments de validation de l'époque (chaîne, CRL ou réponses OCSP). Les niveaux des formats AdES décrivent ce que contient la signature :

| Niveau | Contenu | Durée de vérifiabilité |
|---|---|---|
| B-B | Signature seule | Tant que le certificat est valide et vérifiable ; la date indiquée est celle que le signataire a déclarée |
| B-T | + horodatage | La date est prouvée par un tiers ; la vérification exige encore de retrouver la chaîne et les CRL |
| B-LT | + éléments de validation (chaîne, CRL, OCSP) embarqués | Vérifiable après expiration du certificat et disparition des CRL |
| B-LTA | + horodatages d'archive renouvelés | Plusieurs décennies, même si les algorithmes vieillissent |

L'expiration du certificat ne rend donc pas automatiquement les anciennes signatures invalides. La **révocation** est différente : une signature faite **après** la révocation du certificat n'est pas valable ; une signature faite **avant** reste valable si l'horodatage le prouve.

**Et le post-quantique ?** Une signature RSA ou ECDSA de 2026 qui doit rester probante en 2045 ne tiendra pas seule : quand l'algorithme sera cassé, n'importe qui pourra fabriquer une signature « de 2026 ». Le niveau **B-LTA** répond à ce problème, à condition d'agir à temps : on ajoute un horodatage d'archive avec un algorithme plus solide **avant** que l'ancien ne tombe. Les documents à conserver longtemps sont donc à recenser dans l'inventaire cryptographique.

[^eudi]: Données personnelles, [Portefeuille européen d'identité numérique](https://donneespersonnelles.fr/portefeuille-europeen-identite-numerique).

---
