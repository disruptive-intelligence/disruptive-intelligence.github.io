---
title: Annexe 7 — Cadre juridique comparé (FR / UE / US / UK / CH)
source: Cyber/01 CTI & renseignement/OPSEC/OPSEC & privacy.md
note: OPSEC & privacy
up:
- - OPSEC & privacy
  - ../index.md
- - Annexes
  - index.md
---

## 7.1 Chiffrement personnel

|Pays  |Légalité usage       |Obligation déchiffrer     |Notes                                           |
|------|---------------------|--------------------------|------------------------------------------------|
|France|Oui (LCEN art. 30)   |Oui (CP 434-15-2)         |3 ans / 270 k€ ; code de téléphone inclus sous conditions|
|UE    |Oui                  |Variable par État         |Pas d’harmonisation                             |
|US    |Oui (constitutionnel)|5e amendement = protection|Biométrie vs code mémoire jurisprudence mouvante|
|UK    |Oui                  |Oui (RIPA s. 49)          |2 ans / 5 ans selon contexte                    |
|Suisse|Oui (Cst. art. 13)   |Non                       |Un prévenu n’a pas à collaborer                 |

## 7.2 Surveillance des communications

|Pays  |Cadre                                                 |Contrôle               |Spécificités                                         |
|------|------------------------------------------------------|-----------------------|-----------------------------------------------------|
|France|Loi de 2015, modifiée 2017, 2021, 2025                          |CNCTR + Conseil d’État |Algorithmes prédictifs, géolocalisation temps réel   |
|UE    |Directive ePrivacy (règlement retiré en 2025), CJUE   |Cours nationales + CJUE|Plusieurs régimes nationaux retoqués                 |
|US    |FISA section 702, NSL                                 |FISC                   |Vise les étrangers, collecte aussi des Américains    |
|UK    |IPA 2016                                              |IPCO                   |« Snooper’s Charter », interception massive autorisée|
|Suisse|LRens, en vigueur depuis 2017                         |Tribunal administratif fédéral, AS-Rens|Exploration du réseau câblé possible|

## 7.3 Protection des journalistes / sources

|Pays  |Cadre                                |Notes                                                    |
|------|-------------------------------------|---------------------------------------------------------|
|France|Loi 4 janvier 2010 + règl. 2024/1083 |Secret protégé sauf impératif prépondérant intérêt public|
|UE    |Règlement 2024/1083 (EMFA)           |Limite spyware contre journalistes                       |
|US    |Shield laws variables par État       |Pas de loi fédérale unifiée                              |
|UK    |Contempt of Court Act 1981, s. 10    |IPA 2016 : accès possible sous contrôle d’un juge        |
|Suisse|Code pénal, art. 28a                 |Protection large, liste d’exceptions                     |

## 7.4 Anti-doxxing

|Pays  |Cadre                                                                          |
|------|-------------------------------------------------------------------------------|
|France|**CP 223-1-1** (doxxing), 226-1 (vie privée), 222-33-2-2 (harcèlement), PHAROS |
|UE    |Variable national. Digital Services Act 2024 (modération)                      |
|US    |Variable par État. Pas de loi fédérale spécifique                              |
|UK    |Malicious Communications Act, Online Safety Act 2023                           |
|Suisse|Atteinte à l’honneur et à la personnalité                                      |

## 7.5 Lanceurs d’alerte

|Pays  |Cadre                                                                 |
|------|----------------------------------------------------------------------|
|France|Sapin II (2016, mod. 2022) — Maison des Lanceurs d’Alerte             |
|UE    |Directive 2019/1937                                                   |
|US    |Whistleblower Protection Act, sectorielle (Sarbanes-Oxley, Dodd-Frank)|
|UK    |PIDA 1998                                                             |
|Suisse|Pas de loi générale pour le privé : projet rejeté par le Parlement    |

## 7.6 RGPD et droits utilisables

Articles RGPD invocables comme particulier dans l’UE/EEE :

- **Art. 15** : droit d’accès (demander quelle donnée détenue).
- **Art. 16** : droit de rectification.
- **Art. 17** : droit à l’effacement (« droit à l’oubli »).
- **Art. 18** : droit à la limitation du traitement.
- **Art. 20** : droit à la portabilité.
- **Art. 21** : droit d’opposition.
- **Art. 22** : droit de ne pas faire l’objet d’une décision automatisée.

Recours : autorité de contrôle nationale (CNIL en France), avec amendes croissantes pour violation.

## 7.7 AI Act UE (2024/1689)

- **Article 5** : interdictions, depuis février 2025 (notation sociale, certaines reconnaissances biométriques en temps réel par autorités).
- **Article 6+** : régime des « systèmes à haut risque », reporté à décembre 2027.
- **Article 50** : transparence, depuis août 2026 (signaler une IA, un deepfake) ; marquage technique des systèmes déjà en service depuis décembre 2026.
- Sanctions importantes pour fournisseurs.

## 7.8 Spécificité française : loi sur le renseignement et CNCTR

Loi sur le renseignement (2015, modifiée en 2017, 2021 et 2025) :

- Cadre des techniques de renseignement (interceptions, géolocalisation, balisage, algorithmes).
- Commission nationale de contrôle (CNCTR) : avis préalable. Depuis 2021, si le Premier ministre passe outre, le Conseil d’État doit trancher avant la mise en œuvre, sauf urgence justifiée.
- Conseil d’État : juridiction de recours. Toute personne peut demander à la CNCTR de vérifier sa situation ; la réponse ne dit pas si elle a été surveillée.

Critiques persistantes : asymétrie entre capacités et contrôle effectif. Plusieurs décisions du Conseil constitutionnel et CEDH ont contraint des ajustements.

-----
