---
title: Chapitre 11 — Les types de liens
source: Cyber/01 CTI & renseignement/Menace cyber/Cartographie des écosystèmes cybercriminels.md
note: Cartographie des écosystèmes cybercriminels
up:
- - Cartographie des écosystèmes cybercriminels
  - ../index.md
- - Partie III — Liens, corrélations et rigueur analytique
  - index.md
---

## 11.1 Lien technique

Le lien technique est établi quand deux entités partagent un élément d'infrastructure : même adresse IP, même certificat TLS, même infrastructure C2, même malware ou builder, même serveur DNS, même registrar, ou même pattern de configuration technique.

Les liens techniques sont les plus faciles à établir automatiquement (les transforms Maltego, les requêtes Shodan, les bases de données CTI les révèlent) et les plus trompeurs. Le piège fondamental est la mutualisation : deux domaines hébergés sur la même IP partagent un lien technique, mais ce lien peut refléter une co-gestion intentionnelle (les deux domaines appartiennent au même acteur) ou une simple coïncidence d'hébergement (les deux domaines sont chez le même hébergeur bulletproof sans aucun lien entre les locataires).

Pour évaluer un lien technique, estimer la **spécificité** de l'élément partagé, c'est-à-dire le nombre d'acteurs qui pourraient l'avoir en commun par hasard.

| Élément partagé | Spécificité | Ce qui peut tromper |
|---|---|---|
| Clé d'hôte SSH, certificat auto-signé identique | Très forte | Image de serveur clonée et revendue par l'hébergeur |
| Certificat multi-domaines (SAN) demandé par l'exploitant | Forte | Certificat généré par un CDN pour plusieurs clients |
| Compte de mesure d'audience (`G-`, `GTM-`, ancien `UA-`) | Forte | Site cloné, agence web commune |
| Configuration, en-tête ou panneau personnalisé | Forte à moyenne | Kit vendu à plusieurs clients |
| Même IP | Faible à moyenne | Hébergement mutualisé, CDN |
| Même ASN, même registrar, même outil | Très faible | Des milliers de clients |

La question utile : *combien d'autres entités partagent cet élément ?* Elle se vérifie dans un moteur de scan ou de DNS passif. Trois résultats, c'est un pivot. Trente mille, c'est un hébergeur.

## 11.2 Lien financier

Le lien financier est établi quand un flux de valeur (typiquement un transfert de cryptomonnaie) connecte deux entités. Les liens financiers sont généralement plus significatifs que les liens techniques, car un transfert d'argent implique une relation intentionnelle — on transfère rarement des fonds à un inconnu par accident. Rarement, pas jamais : voir les pièges plus bas.

Les types de liens financiers incluent le paiement direct (A paie B pour un service — achat d'accès, commission RaaS, paiement de crypter), le transfert via intermédiaire (A envoie des fonds à B via un wallet de transit — le lien est indirect mais traçable), le partage de revenus (les fonds d'une rançon sont automatiquement répartis entre l'affilié et l'opérateur — la répartition révèle le modèle économique), et le blanchiment commun (deux acteurs utilisent le même service de mixing ou le même circuit de cash-out).

Les limites sont réelles : un transfert via un mixer ou un exchange centralisé rompt le lien traçable entre l'émetteur et le récepteur. Le mixer reçoit des fonds de centaines d'utilisateurs et redistribue des fonds mélangés — le fait que les fonds « ressortent » du mixer vers un wallet ne prouve pas qu'ils « proviennent » d'un wallet d'entrée spécifique (c'est un lien probabiliste, pas déterministe).

**Les transferts qui ne veulent rien dire.** Une transaction entrante ne demande aucun consentement : n'importe qui peut envoyer des fonds à n'importe quelle adresse. Trois situations courantes fabriquent ainsi de faux liens.

Le ***dusting*** consiste à envoyer des montants infimes à des milliers d'adresses, par publicité ou pour tenter de les relier entre elles.

L'**empoisonnement d'adresse** est plus retors. Le fraudeur fabrique une adresse dont le début et la fin ressemblent à celle d'un correspondant habituel, puis glisse une micro-transaction dans l'historique de la victime, en espérant un copier-coller. Une étude a compté 270 millions de tentatives visant 17 millions d'adresses, sur deux réseaux et en deux ans.[^cmu-poison]

Le **dépôt sur un exchange**, enfin, trompe même les analystes avertis. L'adresse de dépôt appartient à la plateforme, qui l'attribue à un client. Au-delà, les fonds sont fondus dans une trésorerie commune : la « suite » du parcours n'est plus celle de l'acteur.

**Conséquence :** comparer les adresses en entier, jamais sur les premiers et derniers caractères. Et ne tirer un lien que d'un flux **sortant** de l'acteur, ou d'un échange récurrent et d'un montant cohérent.

## 11.3 Lien identitaire

Le lien identitaire relie des comptes ou des profils à une même personne (ou à une entité prétendant être la même). Les indices identitaires incluent le même pseudo utilisé sur plusieurs plateformes, le même email, la même clé PGP (un identifiant fort — la possession de la clé privée prouve le contrôle), le même avatar ou photo de profil, et le même numéro de téléphone (pour les comptes Telegram notamment).

La force d'un lien identitaire dépend de la spécificité de l'identifiant. Une clé PGP est un identifiant fort si l'acteur a **signé** quelque chose avec : la clé publique, elle, se copie sur n'importe quel profil. Un pseudo courant est un identifiant faible (des milliers de personnes peuvent utiliser le même pseudo). Un email ProtonMail unique est un identifiant modéré (il est probable, mais pas certain, qu'un seul acteur l'utilise).

## 11.4 Lien linguistique et comportemental

Le lien linguistique et comportemental est établi quand deux comptes ou profils partagent des caractéristiques stylistiques ou comportementales distinctives : même vocabulaire spécifique, mêmes tics de langage, mêmes erreurs grammaticales, mêmes heures d'activité, mêmes patterns de réponse.

Ces liens sont individuellement faibles — deux personnes du même pays et de la même génération auront des styles similaires. Mais en faisceau avec d'autres indicateurs, ils deviennent significatifs. Un même creux nocturne, un même argot régional et les mêmes abréviations inhabituelles forment un faisceau convergent.

## 11.5 Lien social

Le lien social est établi quand deux acteurs interagissent directement : conversation observée sur un forum ou un canal Telegram, recommandation mutuelle (vouching), co-administration d'un canal, mention directe dans un message. Les liens sociaux révèlent les relations de confiance — un vouching sur un forum est l'équivalent d'une recommandation professionnelle.

## 11.6 Lien narratif et informationnel

Le lien narratif est établi quand deux entités relaient le même récit, utilisent les mêmes éléments de langage, ou participent à la même campagne de communication. Ce type de lien est caractéristique des écosystèmes d'influence (Ch.32) mais apparaît aussi dans les opérations ransomware quand le leak site, le canal Telegram, et un média de façade diffusent le même message.

## 11.7 Lien temporel

Le lien temporel est établi quand deux événements se produisent en séquence rapide, suggérant une relation causale. Un accès est mis en vente sur un forum le 3 mars ; un ransomware est déployé chez la même victime le 15 mars. La séquence (12 jours entre la vente et le déploiement) rend plausible un lien entre l'IAB et l'affilié. Elle ne le prouve pas : le même accès a pu être vendu plusieurs fois, ou la victime compromise par un autre chemin. Chainalysis observe d'ailleurs ce rythme à l'échelle du marché : les pics de paiements aux IAB précèdent d'environ trente jours une hausse des rançons et des publications.[^iab-30j]

Les liens temporels sont particulièrement utiles quand les autres types de liens sont absents (pas de lien technique direct, pas de lien financier traçable). La temporalité est un indice de causalité potentielle — pas une preuve de causalité, mais un signal qui justifie une investigation plus approfondie.

## 11.8 Qualifier un lien

direct/indirect, fort/faible, contextuel/structurel

Chaque lien identifié doit être qualifié selon trois axes.

**Direct vs indirect.** Un lien direct implique une relation sans intermédiaire (A paie B, A utilise le serveur de B, A et B communiquent directement). Un lien indirect passe par un intermédiaire (A et B utilisent le même mixer, A et B sont membres du même forum). Les liens directs sont plus significatifs.

**Fort vs faible.** Un lien fort est basé sur un indice hautement spécifique (message signé par la même clé PGP, même certificat multi-domaines, transfert financier direct et récurrent). Un lien faible est basé sur un indice peu spécifique (même hébergeur, même fuseau horaire, même forum). Un lien fort peut suffire à établir une connexion, une fois ses explications innocentes écartées ; un lien faible nécessite une corroboration par d'autres liens.

**Contextuel vs structurel.** Un lien contextuel est ponctuel (A et B ont interagi une fois sur un forum). Un lien structurel est durable et récurrent (A achète régulièrement des accès à B depuis 6 mois). Les liens structurels révèlent la véritable architecture de l'écosystème.

## 11.9 Fil rouge — NEXUS : tableau de synthèse des liens

> **🔍 NEXUS — Épisode 11**
>
> Samira compile un tableau de synthèse des liens identifiés à ce stade de l'investigation.
>
> | Entité A | Entité B | Type de lien | Qualification | Cotation de l'indice | Confiance dans le lien |
> |----------|----------|-------------|---------------|---|-----------|
> | Domaine C2 | Blog phantom-news | Technique (même IP, même certificat SAN, même identifiant `G-`) | Direct, fort, structurel | A1 (constaté par Samira, trois sources techniques) | Élevée |
> | Email proton.me | Pseudo kr0n0s_ops (XSS) | Identitaire (base de forum fuitée) | Direct, fort | C2 (fuite d'origine incertaine, cohérente avec le reste) | Élevée |
> | kr0n0s_ops (XSS) | kr0n0s_ops (GitHub) | Identitaire (même pseudo) et comportemental (même style) | Direct, modéré | B3 | Modérée |
> | kr0n0s_ops (Telegram) | ghost_access (Telegram) | Social (échanges publics, achat d'accès) | Direct, fort, structurel | B2 (canal observé directement, propos invérifiables) | Élevée |
> | ghost_access | Cible Énergis | Temporel (annonce 12 jours avant le déploiement) | Indirect, moyen | C3 (l'annonce ne nomme pas Énergis) | Modérée |
> | Wallets PhantomCrypt | Exchange Dubaï | Financier (flux via mixer) | Indirect, modéré | C3 | Faible à modérée |
> | Wallets PhantomCrypt | Wallet para-étatique | Financier (flux via mixer) | Indirect, faible | C3 (étiquette d'un seul éditeur, méthode non publiée) | Faible |
>
> Deux colonnes distinctes, parce qu'elles répondent à deux questions : *que vaut cette information ?* puis *que vaut ma conclusion ?* (voir Ch.13).
>
> Chaque lien est qualifié, ce qui permet de distinguer les connexions solides des pistes exploratoires.

[^cmu-poison]: Carnegie Mellon CyLab, [270 millions de tentatives d'empoisonnement d'adresse](https://cylab.cmu.edu/news/2026/01/07-blockchain-address-poisoning.html), janvier 2026 (Ethereum et BSC, juillet 2022 à juin 2024).
[^iab-30j]: Chainalysis, [rançongiciels, rapport 2026](https://www.chainalysis.com/blog/crypto-ransomware-2026/), février 2026. Corrélation statistique : tous les achats aux IAB ne servent pas à un rançongiciel.

---
