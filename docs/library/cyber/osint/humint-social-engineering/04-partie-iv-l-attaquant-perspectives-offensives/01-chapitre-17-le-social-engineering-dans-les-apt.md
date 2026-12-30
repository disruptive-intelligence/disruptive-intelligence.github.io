---
title: Chapitre 17 — Le social engineering dans les APT
source: Cyber/02 OSINT/Facteur humain/HUMINT & social engineering.md
note: HUMINT & social engineering
up:
- - HUMINT & social engineering
  - ../index.md
- - 'Partie IV — L''attaquant : perspectives offensives'
  - index.md
---

## 17.1 Les techniques APT de social engineering

Les groupes APT (Advanced Persistent Threat) utilisent le social engineering comme vecteur d'accès initial avec un niveau de sophistication et de patience sans commune mesure avec la cybercriminalité opportuniste.

**Le spear-phishing sur mesure.** APT28 (Fancy Bear / GRU russe) est connu pour ses campagnes de spear-phishing ciblant les institutions gouvernementales, les organisations militaires et les médias, avec des leurres construits à partir d'une reconnaissance approfondie du contexte politique et institutionnel de la cible. APT42 (Charming Kitten, souvent confondu avec APT35), rattaché par les chercheurs au renseignement des Gardiens de la révolution iraniens (IRGC) et non au ministère du renseignement (MOIS), cible les chercheurs, les diplomates et les journalistes spécialisés Moyen-Orient avec des approches par email se faisant passer pour des pairs académiques ou des organisateurs de conférences.[^apt42]

**Les faux profils professionnels.** Le groupe Lazarus (DPRK / Corée du Nord) a industrialisé l'utilisation de faux profils LinkedIn dans son opération « Dream Job » : des recruteurs fictifs de grandes entreprises technologiques (Google, Meta, défense) contactent des développeurs et des ingénieurs pour leur proposer des opportunités d'emploi fictives. La conversation se déplace vers WhatsApp ou email, et le candidat reçoit un « test technique » ou un « document de description de poste » qui est en réalité un malware. Cette technique est redoutablement efficace parce qu'elle exploite un comportement professionnel normal (répondre à un recruteur) et que le prétexte (offre d'emploi attractive) est un puissant levier motivationnel.

**L'impersonation de journalistes et chercheurs.** APT42 se fait régulièrement passer pour des journalistes de médias crédibles (Wall Street Journal, CNN) ou des chercheurs d'universités prestigieuses pour approcher des cibles. L'approche initiale est une demande d'interview ou une invitation à contribuer à une publication — activités normales et flatteuses pour la cible. La conversation s'étend sur des jours ou des semaines avant l'envoi du payload.

## 17.2 Le social engineering de longue durée

La patience est la signature des opérations APT de social engineering. Là où le cybercriminel opportuniste veut des résultats en heures, l'acteur APT investit des semaines ou des mois dans la construction d'une relation de confiance.

Le modèle APT42 est illustratif : le faux journaliste contacte sa cible, échange des emails polis sur plusieurs semaines, partage des articles intéressants (vrais articles, pas de malware — la phase de cultivation ne contient aucun élément malveillant), demande un premier entretien téléphonique (élicitation — collecte d'information sur les projets, les contacts, l'environnement de travail), puis finalement propose l'envoi d'un « document de travail » ou d'un « lien vers la plateforme d'interview » qui est le véritable vecteur d'attaque.

Cette approche contourne les défenses techniques (le premier email n'est pas malveillant, donc il passe les filtres) et psychologiques (la relation de confiance est établie avant la demande risquée). Elle est également très difficile à détecter par les équipes de sécurité : les emails sont légitimes dans leur contenu, la relation est construite progressivement, et la cible ne signale pas un échange professionnel qui lui semble normal.

## 17.3 Le supply chain humain dans les APT

Le ciblage des prestataires et des partenaires est une technique APT en expansion. Plutôt que d'attaquer directement une cible hautement sécurisée (entreprise de défense, agence gouvernementale), l'attaquant cible un maillon faible de la chaîne humaine : le prestataire IT (qui a accès VPN aux systèmes de la cible), le fournisseur de services cloud (qui gère les environnements de production), le cabinet de conseil (qui a accès à des documents confidentiels), ou l'assistant personnel d'un dirigeant (qui a accès à l'agenda, aux emails, aux contacts).

**Les informaticiens nord-coréens.** Des travailleurs de Corée du Nord se font embaucher à distance sous une fausse identité, avec CV fabriqué, photo retouchée ou générée, et parfois un visage truqué en entretien.

Le but premier est le salaire, reversé au régime. S'y ajoutent le vol de code et, une fois ces travailleurs démasqués, le chantage. Le montage repose sur des relais locaux : des complices reçoivent les ordinateurs d'entreprise et les gardent allumés dans des « fermes », pour que la connexion paraisse locale. Le FBI en avait repéré plus de 40 en octobre 2026.

La pression américaine les pousse désormais vers d'autres pays, dont l'Europe. L'Union européenne et onze autres pays ont pris des sanctions en octobre 2026.[^rpdc] Leur poids est loin d'être anecdotique : ils expliquent l'essentiel des dossiers de « menace interne » traités par Mandiant en 2025, soit 6 % des enquêtes.[^mtrends-3]

Les vérifications à l'embauche sont détaillées en 10.3.

## 17.4 L'insider recruitment par les services de renseignement

Le recrutement d'insiders par les services de renseignement suit le cycle HUMINT décrit au Ch.3, mais appliqué au contexte industriel et technologique.

Les phases sont identifiables : repérage (identification d'individus ayant accès à l'information recherchée — souvent via LinkedIn), assessment (évaluation de la vulnérabilité — motivation financière, ego, frustration professionnelle), developmental contact (approche sous couvert de networking professionnel, proposition de consulting, invitation à un séminaire), cultivation (renforcement de la relation, petits avantages — invitation à dîner, cadeaux, rémunération pour des « consultations » anodines), escalade (demandes progressivement plus sensibles), et éventuellement recrutement formel ou maintien dans un état d'ignorance quant à la nature réelle de l'interlocuteur.

Les signaux d'alerte pour l'employeur incluent : un employé qui développe des contacts inhabituels avec des interlocuteurs étrangers non identifiés, des changements de comportement (accès à des documents hors de son périmètre, horaires de travail inhabituels, utilisation de dispositifs de stockage personnels), et des signes de vie au-dessus de ses moyens. Les dispositifs de détection et de signalement sont traités au Ch.22 et Ch.24.

**Le recrutement criminel d'internes.** Il ne concerne plus seulement les services de renseignement. Des groupes d'extorsion cherchent ouvertement, sur Telegram ou par message direct, des salariés prêts à vendre un accès, à exécuter un fichier ou à réinitialiser un compte, contre une somme fixe ou une part de la rançon.[^internes] Opérateurs télécoms, support externalisé et banques sont les premiers visés. Rendre le signalement facile et sans risque pour le salarié approché compte autant que la surveillance technique.

## 17.5 Cas documentés

**Lazarus, « Dream Job » (depuis 2020).** Ciblage d'ingénieurs et de développeurs de la défense, de l'aérospatial et des cryptomonnaies par de faux recruteurs. Le piège a évolué : document de poste piégé au début, puis exercice de code à exécuter, et aujourd'hui faux entretien vidéo où une « panne de caméra » se règle en collant une commande (ClickFix, Ch.6).

**Informaticiens nord-coréens (depuis 2018 au moins).** Des milliers de personnes employées sous de fausses identités, d'abord aux États-Unis, de plus en plus en Europe, y compris dans des entreprises liées à la défense et au secteur public. Revenus estimés à plusieurs centaines de millions de dollars par an.

**APT42, faux journalistes et faux chercheurs (depuis 2019).** Approches par email et WhatsApp, rédigées avec l'aide de l'IA, sans lien au début. En 2025, Check Point a compté plus de 130 domaines, un ou deux par personne visée.[^apt42]

**Dirigeants et militaires sur Signal (2025-2026).** Faux support et QR codes de liaison pour lire les conversations sans casser le chiffrement (8.2).

**Repère ATT&CK.** Depuis la version 19 (avril 2026), l'ingénierie sociale a sa propre technique, T1684, avec l'usurpation d'identité (T1684.001, qui remplace T1656) et la falsification d'expéditeur (T1684.002). L'hameçonnage reste en T1566, l'appel vocal en T1566.004 et la commande copiée-collée en T1204.004.[^attack]

[^apt42]: KELA, [Iran's APTs and the US enterprise in 2026: APT42](https://www.kelacyber.com/blog/irans-apts-and-the-us-enterprise-in-2026-apt42/), juillet 2026 ; Check Point, [Educated Manticore Reemerges](https://blog.checkpoint.com/security/educated-manticore-reemerges-iranian-spear-phishing-campaign-targeting-high-profile-figures/), juin 2025.
[^rpdc]: Help Net Security, [North Korean IT workers, laptop farms and arrests](https://www.helpnetsecurity.com/2026/10/14/north-korean-it-workers-laptop-farms-arrests/), octobre 2026 ; CSIS, [Responding to the evolution and global expansion of the DPRK IT worker threat](https://www.csis.org/analysis/responding-evolution-and-global-expansion-dprk-it-worker-threat).
[^mtrends-3]: Mandiant, [M-Trends 2026](https://cloud.google.com/security/resources/m-trends), rapport sur les enquêtes de 2025.
[^internes]: NCC Group, [Monthly Threat Pulse, December 2025](https://nccgroup.com/newsroom/ncc-group-monthly-threat-pulse-review-of-december-2025/).
[^attack]: MITRE ATT&CK, [T1684, Social Engineering](https://attack.mitre.org/techniques/T1684/001) (version 19, avril 2026).

---
