---
title: Annexe F — Cadre juridique
source: Cyber/02 OSINT/Facteur humain/HUMINT & social engineering.md
note: HUMINT & social engineering
up:
- - HUMINT & social engineering
  - ../index.md
- - Annexes
  - index.md
---

## F.1 France

| Infraction | Article du Code pénal | Peine maximale | Application au SE |
|---|---|---|---|
| Escroquerie | Art. 313-1 | 5 ans + 375 000 € (10 ans + 1 M€ en bande organisée) | Fraude au président, BEC, phishing |
| Usurpation d'identité | Art. 226-4-1 | 1 an + 15 000 € | Impersonation (y compris en ligne) |
| Accès frauduleux à un STAD | Art. 323-1 | 3 ans + 100 000 € | Intrusion informatique post-phishing |
| Atteinte au secret des correspondances | Art. 226-15 | 1 an + 45 000 € | Compromission de boîte mail |
| Captation de paroles ou d'images privées | Art. 226-1 et 226-2 | 1 an + 45 000 € | Enregistrement d'un appel ou d'un entretien à l'insu de la personne |
| Diffusion d'un hypertrucage sans consentement | Art. 226-8 | 1 an + 15 000 € (2 ans + 45 000 € en ligne) | Voix ou image générée d'une personne |
| Usurpation de fonction publique | Art. 433-12 | 3 ans + 45 000 € | Faux inspecteur, faux policier |
| Fabrication/usage de faux | Art. 441-1 | 3 ans + 45 000 € | Faux documents, faux badges |
| Violation de domicile | Art. 226-4 | 3 ans + 45 000 € (depuis juillet 2023) | Domicile, et selon les cas locaux de l'entreprise non ouverts au public |
| Introduction dans un local professionnel | Art. 315-1 | 2 ans + 30 000 € | Entrée par manœuvres, menaces ou contrainte (depuis juillet 2023) |
| Collecte frauduleuse de données personnelles | Art. 226-18 | 5 ans + 300 000 € | Credential harvesting |
| Intelligence avec une puissance étrangère | Art. 411-5 | 10 ans + 150 000 € | Relation avec un service étranger portant atteinte aux intérêts fondamentaux de la nation |
| Collecte d'informations pour une puissance étrangère | Art. 411-7 | 10 ans + 150 000 € | Élicitation au profit d'un service étranger |
| Obtention illicite d'un secret des affaires | Art. L.151-1 et L.152-1 C. com. | Responsabilité civile | Élicitation chez un concurrent |

**Précisions.** Les articles 226-4 et 315-1 viennent de la loi du 27 juillet 2023.[^loi2023] L'article 226-8 a été étendu aux contenus générés par IA par la loi du 21 mai 2024.[^sren] La loi du 25 juillet 2024 a créé une circonstance aggravante pour les infractions commises pour le compte d'une puissance étrangère.[^ingerences]

**Le red team autorisé.** La lettre de mission établit l'accord de l'organisation, ce qui fait disparaître le caractère frauduleux ou non autorisé de l'accès à **ses** systèmes et à **ses** locaux. Ce n'est pas un droit de commettre des infractions :

- elle ne remplace pas le consentement d'une personne à être enregistrée ;
- elle n'engage ni le bailleur, ni l'hébergeur, ni l'opérateur, ni le prestataire dont on emprunte le nom ;
- elle ne permet jamais de jouer un agent public ;
- elle ne vaut que si le signataire avait le pouvoir de signer.

Faire relire la lettre par un avocat, et y décrire chaque technique utilisée.

**RGPD.** Les données personnelles collectées pendant un test de SE (identifiants, informations personnelles, photos) sont soumises au RGPD. Le traitement doit avoir une base légale (en général l'intérêt légitime, avec une mise en balance écrite, et une analyse d'impact si le risque est élevé), les salariés doivent en être informés, les données doivent être minimisées, sécurisées et détruites après la fin de la mission.

## F.2 Comparatif international

| Aspect | France | Union européenne | États-Unis |
|---|---|---|---|
| Usurpation d'identité en ligne | Délit spécifique (art. 226-4-1) | Variable selon les États membres | Federal : 18 USC § 1028, variable selon les États |
| Enregistrement de conversations | Interdit sans le consentement de celui qui parle (art. 226-1) | Variable (certains pays admettent le consentement d'un seul participant) | Variable selon les États (consentement d'un seul ou de tous) |
| Red team autorisé | Encadré par lettre de mission | Encadré par le droit national des États membres | Encadré par contrat, avec un risque local réel (affaire Coalfire, 19.6) |
| Pretexting dans les enquêtes privées | Limité par les moyens employés (28.2) | Variable | Plus largement toléré (sauf données financières et relevés téléphoniques) |

[^loi2023]: Ministère de la Justice, [Violation de domicile et loi du 27 juillet 2023](https://www.justice.gouv.fr/sites/default/files/2023-12/Infos_Rapides_Justice_n11_Violation_domicile_0.pdf) ; [réponse ministérielle](https://questions.assemblee-nationale.fr/dyn/16/questions/QANR5L16QE5328.pdf) sur les articles 226-4 et 315-1.
[^sren]: M.-I. Cahen, [La loi SREN du 21 mai 2024](https://consultation.avocat.fr/blog/murielle-isabelle-cahen/article-2981902-loi-sren-ou-lsren-sren--loi-n-2024-449-du-21-mai-2024-visant-a-securiser-et-reguler-l-espace-numerique.html).
[^ingerences]: Vie publique, [Loi du 25 juillet 2024 visant à prévenir les ingérences étrangères en France](https://www.vie-publique.fr/loi/293529-prevenir-les-ingerences-etrangeres-loi-du-25-juillet-2024).

---
