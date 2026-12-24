---
title: Chapitre 7 — Cadre européen et international 2024-2026
source: Cyber/02 OSINT/Méthode & enquête/OSINT — cours complet.md
note: OSINT — cours complet
up:
- - OSINT — cours complet
  - ../index.md
- - PARTIE II — Cadre juridique, éthique et OPSEC
  - index.md
---

## 7.1 Vue d'ensemble

Le cadre juridique européen et international de l'OSINT a évolué de manière substantielle entre 2024 et 2026. Quatre textes structurent désormais la pratique : le **Digital Services Act** (DSA), l'**AI Act**, la **Corporate Sustainability Due Diligence Directive** (CSDDD), et le renforcement des **sanctions internationales**. Côté UK, la **Failure to Prevent Fraud Offence** entre en vigueur en septembre 2025 et change la donne pour la diligence corporate.

## 7.2 Digital Services Act (DSA)

Le **DSA** (règlement UE 2022/2065, applicable depuis fin août 2023 pour les premières très grandes plateformes désignées, depuis le 17 février 2024 pour toutes) encadre les plateformes en ligne dans l'UE.

**Apports pour l'OSINT.**

- Obligations de transparence des plateformes (rapports de modération, registres publicitaires).
- Archives publiques : base de transparence des décisions de modération (DSA Transparency Database) et registres publicitaires des très grandes plateformes.
- Désignation des **VLOPs** (Very Large Online Platforms) : Meta, X, TikTok, YouTube, etc., soumises aux obligations les plus strictes.
- Encadrement de la publicité ciblée, traçabilité.
- Interdiction des interfaces trompeuses (**dark patterns**).
- **Accès chercheurs** (art. 40), à deux étages : les données **publiques** (art. 40-12), ouvertes aussi à des organismes à but non lucratif, et les données **non publiques**, réservées aux chercheurs agréés, via un portail opérationnel depuis le 29 octobre 2025.[^dsa40]
- **Première sanction** : X a été condamné à 120 M€ le 5 décembre 2025, dont 40 M€ pour avoir entravé l'accès des chercheurs aux données publiques et 35 M€ pour un registre publicitaire inexploitable.[^xdsa]

**Implication OSINT.** Les archives DSA fournissent une source nouvelle pour l'investigation des opérations d'influence (publicités politiques notamment) et de la modération. L'accès chercheur peut être mobilisé pour des projets académiques agréés.

## 7.3 AI Act (Règlement UE 2024/1689)

Entré en vigueur le **1er août 2024**, applicable par étapes. L'omnibus numérique (règlement 2026/1744) a repoussé les obligations des systèmes à haut risque au 2 décembre 2027[^omnibusia]. C'est le premier cadre réglementaire complet sur l'IA au monde.

**Architecture par risques.**

- **Risque inacceptable** (interdits) : social scoring, manipulation comportementale subliminale, identification biométrique en temps réel dans l'espace public (avec exceptions très encadrées), et **constitution de bases de visages par moissonnage non ciblé** d'images du web ou de vidéosurveillance (art. 5-1-e, applicable depuis le 2 février 2025).
- **Risque élevé** : usages en justice, RH, éducation, infrastructures critiques, biométrie. Obligations strictes (conformité, documentation, supervision humaine, robustesse).
- **Risque limité** : transparence (deepfakes étiquetés, chatbots identifiés).
- **Risque minimal** : libre.

**Apports pour l'OSINT.**

- **Identification de contenus IA** (art. 50, applicable depuis le 2 août 2026) : les fournisseurs doivent rendre les contenus générés détectables par machine (les systèmes déjà sur le marché avaient jusqu'au 2 décembre 2026), et ceux qui diffusent un hypertrucage doivent le signaler. Le texte n'impose aucun standard ; **C2PA** et les filigranes comme SynthID sont les moyens les plus répandus.
- **Reconnaissance faciale** : PimEyes et Clearview reposent précisément sur des bases constituées par moissonnage. Leur activité est contestée au titre de l'AI Act et du RGPD (Ch.31).
- **Modèles à usage général** (GPAI) : transparence sur l'entraînement, droit d'auteur, sécurité.
- **Sanctions** : jusqu'à 7 % du chiffre d'affaires mondial pour les violations majeures.

**Implication OSINT.** L'AI Act renforce les obligations de transparence des contenus IA et donne un cadre aux outils de détection. Il restreint les usages les plus invasifs de la reconnaissance faciale par les acteurs privés. L'OSINT doit s'adapter : si vous utilisez des outils de reconnaissance faciale, vérifiez leur conformité AI Act.

## 7.4 Corporate Sustainability Due Diligence Directive (CSDDD)

La **CSDDD** (directive UE 2024/1760, fortement réduite par la directive « Omnibus I » 2026/470 du 26 février 2026) impose un **devoir de vigilance** aux grandes entreprises sur leur chaîne d'approvisionnement, en matière de droits humains et d'environnement.

**Périmètre.**

- Entreprises ou groupes de l'UE : plus de 5 000 salariés **et** plus de 1,5 Md€ de chiffre d'affaires mondial.
- Entreprises hors UE : plus de 1,5 Md€ de chiffre d'affaires **dans l'UE**.
- Calendrier : transposition avant le 26 juillet 2028, application à partir du 26 juillet 2029.[^omnibus1]
- En France, la loi de 2017 sur le **devoir de vigilance** s'applique déjà (5 000 salariés en France ou 10 000 dans le monde).

**Obligations.**

- Identification des risques humains et environnementaux dans la chaîne d'activité.
- Prévention et atténuation.
- Reporting et communication.
- Mesures de remédiation.

**Implication OSINT.** Le périmètre s'est resserré, mais l'effet descend toute la chaîne : les groupes visés demandent des garanties à leurs fournisseurs. Cartographie des fournisseurs, vérification des sous-traitants et suivi continu restent des usages solides de l'OSINT d'entreprise.

## 7.5 Sanctions internationales (OFAC, UE, UK, ONU)

Le régime de sanctions s'est considérablement renforcé depuis 2022 (invasion russe de l'Ukraine, sanctions Iran, Corée du Nord, Belarus).

**OFAC** (Office of Foreign Assets Control, US Treasury). Liste **SDN** (Specially Designated Nationals). Extraterritorialité forte (toute transaction touchant le dollar US ou impliquant une entité US peut tomber sous coupe OFAC). Sanctions secondaires : un acteur non-US qui transige avec une entité sanctionnée peut être lui-même sanctionné.

**UE**. Sanctions UE coordonnées via le SEAE. Listes consolidées publiées par la Commission. Effet direct dans tous les États membres.

**UK** post-Brexit. **OFSI** (Office of Financial Sanctions Implementation, HM Treasury). Liste consolidée UK.

**ONU**. Sanctions ONU obligatoires pour tous les États membres. Liste publique.

**Implication OSINT.** Le screening sanctions est devenu un cas d'usage massif. Outils : **OpenSanctions** (gratuit, multi-listes), WorldCheck (payant), Dow Jones Sanctions, Sayari, **Pappers** intègre une partie. La couverture doit être multi-listes et multi-juridictions.

## 7.6 Failure to Prevent Fraud Offence (UK)

L'**Economic Crime and Corporate Transparency Act 2023** crée une nouvelle infraction au Royaume-Uni : **failure to prevent fraud**, entrée en vigueur le 1er septembre 2025.

**Principe.** Une grande organisation est pénalement responsable si une personne associée (employé, agent, prestataire) commet une fraude pour son bénéfice, sauf si elle peut démontrer qu'elle avait mis en place des **« reasonable prevention procedures »**.

**Périmètre.**

- Grande organisation remplissant **au moins deux critères sur trois** : plus de 250 salariés, plus de 36 M£ de chiffre d'affaires, plus de 18 M£ de total de bilan. L'infraction s'applique depuis le 1er septembre 2025.
- Couvre fraudes diverses : false accounting, fraud by false representation, fraud by failing to disclose, etc.

**Implication OSINT.** Les entreprises UK et leurs partenaires investissent massivement dans la due diligence préventive. L'OSINT corporate, supply chain, et adverse media devient un outil de mise en conformité.

## 7.7 Régime américain (vue d'ensemble)

**Premier amendement** : protection forte de la liberté d'expression, plus permissif pour l'OSINT que le cadre européen.

**CCPA / CPRA** (Californie). Cadre privacy comparable au RGPD pour les résidents californiens, applicable aux entreprises traitant leurs données.

**State laws diverses** : Virginie, Colorado, Connecticut, Utah, Texas — patchwork de législations état par état.

**Federal**. Pas de loi privacy fédérale équivalente RGPD. **HIPAA** pour la santé, **GLBA** pour le financier, **COPPA** pour les enfants.

**FCRA** (Fair Credit Reporting Act). Encadre les rapports d'enquête commerciaux. Applicable à certaines pratiques OSINT corporate.

**FOIA** (Freedom of Information Act). Levier OSINT majeur côté US : demandes d'accès à l'information publique des agences fédérales.

## 7.8 Régime UK post-Brexit

**UK GDPR** (Data Protection Act 2018 + UK GDPR). Très proche du RGPD européen, avec quelques divergences mineures.

**RIPA 2000 et Investigatory Powers Act 2016**. Encadrent la surveillance par les autorités. La surveillance répétée d'un profil public par un agent de l'État peut exiger une autorisation.

**ICO** (Information Commissioner's Office). Autorité de contrôle.

**Failure to Prevent Fraud** (supra).

## 7.9 Pays sensibles et juridictions à risque

Certaines juridictions présentent des risques particuliers pour l'OSINT.

**Chine, Russie, Iran, Corée du Nord.** Cadre juridique restrictif. Sanctions occidentales. Investigation depuis l'extérieur reste possible mais sur place quasiment impossible.

**Allemagne.** Forte protection vie privée, jurisprudence stricte sur la photographie de personnes, BDSG. Plus exigeant que le standard RGPD européen sur certains points.

**Suisse**. Hors UE mais cadre privacy équivalent (LPD révisée 2023). Régime spécifique pour les données financières (secret bancaire allégé mais existant).

**Émirats, Singapour, autres hubs financiers.** Régulations en construction, parfois moins strictes que l'UE.

## 7.10 MiCA et Travel Rule (cadre crypto)

Le règlement **MiCA** (applicable depuis fin 2024, période transitoire close le 1er juillet 2026) impose un agrément aux **PSCA** (prestataires de services sur crypto-actifs, *CASP* en anglais ; le GAFI dit *VASP*). Implications OSINT : registre public des prestataires agréés, contrôles d'identité durcis, traçabilité accrue.

La **Travel Rule** (recommandation 16 du GAFI) est appliquée dans l'UE par le règlement 2023/1113 depuis le 30 décembre 2024, **sans seuil** : tout transfert passant par un prestataire porte l'identité de l'émetteur et du destinataire. Implications OSINT : ces données n'apparaissent pas sur la blockchain, mais une réquisition judiciaire peut les obtenir.

*(Pour le détail, voir le cours [OSINT & cryptoactifs](../../osint-cryptoactifs/index.md).)*

## 7.11 Synthèse — boussole juridique 2026

| Texte | Juridiction | Applicable | Implication OSINT principale |
|---|---|---|---|
| RGPD | UE | 2018 | Cadre principal collecte données personnelles |
| DSA | UE | 2024 | Transparence plateformes, accès chercheurs |
| AI Act | UE | 2025-2028 | Encadrement IA, marquage contenus, restriction reconnaissance faciale |
| CSDDD | UE | 2029 | Vigilance obligatoire pour les très grands groupes |
| MiCA + règlement 2023/1113 | UE | 2024-2026 | Agrément des prestataires crypto, Travel Rule sans seuil |
| Code pénal (226-18, 226-21, 323-1, 323-3, 321-1, 223-1-1) | France | En vigueur | Limites pénales de la collecte et de la détention |
| Code de la sécurité intérieure, livre VI | France | En vigueur | Agrément et carte des agents de recherches privées |
| Décret 2026-310 | France | 26 avril 2026 | Registre des bénéficiaires effectifs sur intérêt légitime |
| CCPA/CPRA | Californie | 2020+ | Privacy résidents Californie |
| Failure to Prevent Fraud | UK | 09/2025 | Due diligence préventive obligatoire |
| Sanctions OFAC | US extraterritorial | Continu | Screening multi-juridictions |
| FOIA | US | 1966 | Levier d'accès information publique |

L'analyste OSINT travaillant à l'échelle internationale doit maîtriser ces régimes croisés. En cas de doute juridique, consultation avocat spécialisé n'est pas optionnelle.

[^dsa40]: Commission européenne, [FAQ : accès des chercheurs aux données au titre du DSA](https://algorithmic-transparency.ec.europa.eu/news/faqs-dsa-data-access-researchers-2025-07-03_en).
[^xdsa]: Commission européenne, [Commission fines X €120 million under the Digital Services Act](https://digital-strategy.ec.europa.eu/en/news/commission-fines-x-eu120-million-under-digital-services-act), 5 décembre 2025.
[^omnibusia]: Orrick, [EU AI Act Update: Digital Omnibus Finalizes 8 Compliance Changes](https://www.orrick.com/en/Insights/2026/07/EU-AI-Act-Update-Digital-Omnibus-Finalizes-8-Compliance-Changes), juillet 2026.
[^omnibus1]: Latham & Watkins, [EU Sustainability Omnibus Published in the Official Journal](https://www.lw.com/en/insights/EU-Sustainability-Omnibus-Published-in-the-Official-Journal), 2026.

-----
