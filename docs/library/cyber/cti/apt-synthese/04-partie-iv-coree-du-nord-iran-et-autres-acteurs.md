---
title: Partie IV — Corée du Nord, Iran et autres acteurs
source: Cyber/01 CTI & renseignement/Menace cyber/APT — synthèse.md
note: APT — synthèse
up:
- - APT — synthèse
  - index.md
---

---


## Chapitre 11 — DPRK : contexte, groupes et modèle unique

### 11.1 Le cyber comme source de revenus

La DPRK est un cas unique : c'est le seul État qui utilise le cyber principalement comme source de revenus pour contourner les sanctions internationales. Le RGB (Reconnaissance General Bureau) est le service de renseignement militaire qui supervise les opérations cyber. Les opérateurs sont formés dans des programmes dédiés et souvent stationnés à l'étranger (Chine, Russie, Asie du Sud-Est) pour des raisons de connectivité et d'OPSEC.

**Lazarus** est un nom parapluie. **Diamond Sleet** : défense et aéronautique, fausses offres d'emploi (Dream Job), supply chain. **TraderTraitor / Jade Sleet** : les très gros vols crypto (Bybit ~$1,5 Mrd, Binance ~$6,3 Mrd). **APT38 / BlueNoroff / Sapphire Sleet** : spécialisation finance — braquages SWIFT (Bangladesh Bank 2016 — $81M), ciblage des exchanges de cryptomonnaies, et des protocoles DeFi. **Contagious Interview / Famous Chollima** : faux entretiens d'embauche qui font exécuter un projet piégé aux développeurs. **Kimsuky / APT43 / Emerald Sleet / Velvet Chollima** : espionnage diplomatique et nucléaire — credential harvesting ciblant des chercheurs, diplomates, think tanks spécialisés sur la péninsule coréenne. **Andariel / APT45 / Onyx Sleet** : défense, avec du rançongiciel pour se financer.

Les **opérateurs IT DPRK** sont un phénomène unique : des milliers de nord-coréens travaillent sous de fausses identités comme développeurs freelance dans des entreprises occidentales, générant des revenus (estimés entre 250 et 600 M$ par an par le panel d'experts de l'ONU) qui financent le régime. Ils utilisent des identités volées, des VPN, et des intermédiaires pour masquer leur nationalité.

**Reconnaître le faux salarié sans suspecter tout le monde.** Le candidat est compétent, l'entretien se passe bien, le travail est livré. Les indices apparaissent dans la logistique : une adresse de livraison différente de l'adresse déclarée, un ordinateur utilisé à distance dès le premier jour, un compte bancaire qui change souvent.[^it-fbi] Ces contrôles s'appliquent à toutes les embauches, de la même manière, et relèvent des ressources humaines. Une nationalité ou un accent ne constituent pas des indices. Dans l'affaire Chapman, une seule personne hébergeait aux États-Unis des ordinateurs destinés à tromper plus de trois cents entreprises.[^chapman]

[^it-fbi]: FBI, avis [d'octobre 2023](https://www.ic3.gov/PSA/2023/PSA231018) et [de janvier 2025](https://www.ic3.gov/PSA/2025/PSA250123).
[^chapman]: Département de la Justice, [condamnation dans l'affaire Chapman](https://www.justice.gov/opa/pr/arizona-woman-sentenced-17m-information-technology-worker-fraud-scheme-generated-revenue), 2025 : plus de 300 entreprises trompées, 17 millions de dollars.

---


## Chapitre 12 — DPRK : campagnes de référence

**WannaCry (2017)** : ransomware worm exploitant EternalBlue, propagation mondiale (200 000+ systèmes dans 150 pays), NHS britannique paralysé. Attribution à Lazarus par la NSA, le GCHQ, et le FBI. Le ransomware a généré peu de revenus ($140 000 en Bitcoin) mais causé des milliards de dégâts. Leçon : la DPRK est prête à causer des dommages collatéraux massifs.

**Bangladesh Bank (2016)** : APT38 a compromis le terminal SWIFT de la banque centrale du Bangladesh et transféré $81M vers des comptes aux Philippines. Sur $951M demandés, environ $850M ont été bloqués à New York, et un virement de $20M vers le Sri Lanka a été annulé grâce à une faute de frappe (« fandation » au lieu de « foundation »). Premier braquage bancaire majeur par un acteur étatique via le cyber.

**3CX supply chain (2023)** : Lazarus a compromis la chaîne de build du logiciel de communication VoIP 3CX (600 000+ clients) — le supply chain d'un supply chain (la compromission initiale venait d'un logiciel de trading compromis). Même logique que SolarWinds, avec un autre acteur. En mars 2026, le paquet npm **axios** est piégé quelques heures par UNC1069, lié à la DPRK.

**Vols de cryptomonnaies massifs** : Ronin Network $620M (2022), Harmony Bridge $100M (2022), Atomic Wallet $100M (2023), Bybit ~$1,5 Mrd (février 2025), puis **Binance ~$6,3 Mrd (29 octobre 2026)**, le plus gros vol crypto connu, attribué par le FBI. Cumul depuis 2017 : environ $12,8 Mrd selon TRM Labs. L'ONU et ses successeurs relient ces fonds au programme d'armement nord-coréen. Les mécanismes de blanchiment (mixeurs — Tornado Cash, sanctionné par l'OFAC de 2022 à 2025 —, ponts cross-chain, mules) évoluent en permanence.

![Carte du monde : en rouge, les pays touchés par WannaCry](../../../assets/apt-synthese-wannacry-pays.webp)

*En rouge, les pays touchés dès les premiers temps de l’attaque. Image : TheAwesomeHwyh, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Countries_initially_affected_in_WannaCry_ransomware_attack.svg), [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.fr).*

**Bybit, ou la signature aveugle.** Plusieurs personnes devaient approuver le transfert, et toutes l'ont fait. Leur écran montrait une opération normale. La page du prestataire avait été modifiée, et l'opération réellement signée était différente.[^bybit-safe] Demander trois signatures protège contre une personne malhonnête ; cela ne protège pas contre un écran menteur que les trois personnes regardent ensemble. Il faut vérifier la transaction sur un second appareil, qui n'utilise pas la même page.

**Le recrutement, porte d'entrée préférée.** Le vol attribué à la Corée du Nord contre Binance, en octobre 2026, a lui aussi commencé par un faux entretien d'embauche.[^binance-vol] Un développeur qui cherche un poste accepte volontiers d'exécuter un « test technique ». La règle à donner aux équipes est simple et ne vexe personne : un exercice de recrutement se lance dans une machine jetable, jamais sur l'ordinateur du travail.

[^bybit-safe]: BleepingComputer, [Lazarus a compromis Bybit par le poste d'un développeur de Safe{Wallet}](https://www.bleepingcomputer.com/news/security/lazarus-hacked-bybit-via-a-breached-safe-wallet-developer-machine/), mars 2025 ; NCC Group, [analyse technique](https://www.nccgroup.com/research/in-depth-technical-analysis-of-the-bybit-hack/).
[^binance-vol]: BleepingComputer, [un faux entretien d'embauche à l'origine du vol de 6,3 milliards](https://www.bleepingcomputer.com/news/security/binance-says-fake-job-interview-led-to-63-billion-crypto-heist/), novembre 2026.

---


## Chapitre 13 — Iran : contexte et groupes APT

Priorités : rivalités régionales (Golfe, Israël), surveillance des dissidents, sabotage ponctuel, influence chiite. Structure : MOIS/VAJA (renseignement civil — APT34, MuddyWater) et IRGC (Gardiens de la Révolution — APT33, APT35, APT42, et le commandement cyber CGRI-CEC pour les automates).

**APT33 / Peach Sandstorm (IRGC)** : énergie, aérospatial, pétrochimie. Password spraying massif, backdoors custom. **APT34 / OilRig / Hazel Sandstorm (MOIS)** : gouvernements Moyen-Orient, finance, énergie. DNS tunneling, webshells, credential harvesting. **APT35 / Charming Kitten / Mint Sandstorm (IRGC)** : social engineering ultra-ciblé — faux profils LinkedIn, impersonation de journalistes et d'universitaires, ciblage de chercheurs, dissidents, et opposants politiques. Le social engineering d'APT35 est parmi les plus aboutis pour usurper une personne précise. **APT42 / Calanque (IRGC-IO)** : surveillance ciblée, credential harvesting, opérations contre des cibles spécifiques de l'IRGC. **MuddyWater / Mango Sandstorm (MOIS)** : gouvernements et télécoms Moyen-Orient/Asie, PowerShell obfusqué, outils open source. **Void Manticore / Handala (MOIS)** : destruction et fuites sous une façade de pirates militants. **CyberAv3ngers / Shahid Kaveh (CGRI-CEC)** : automates exposés, eau, froid commercial.

Le cyber iranien est croissant mais moins sophistiqué que la Russie et la Chine. Sa spécificité : les opérations destructives ponctuelles (wipers) comme substitut/complément aux opérations conventionnelles en période de tension régionale.

**« Moins sophistiqué » ne veut pas dire « moins dangereux ».** Un mot de passe d'usine sur un automate suffit pour modifier une température ou arrêter une pompe. Les opérations iraniennes de 2026 ont produit des effets visibles avec des moyens modestes, parce que les équipements étaient accessibles.[^plc] La sophistication mesure l'effort de l'attaquant. Le dommage dépend surtout de ce que la victime a laissé ouvert.

[^plc]: FBI, CISA et partenaires, [automates visés par des acteurs liés à l'Iran](https://www.ic3.gov/CSA/2026/260722.pdf), AA26-097A, mis à jour le 22 juillet 2026.

---


## Chapitre 14 — Iran : campagnes de référence

**Stuxnet (2010)** est traité ici sous l'angle du catalyseur : l'attaque US/Israël contre les centrifugeuses nucléaires iraniennes a mis hors service ~1 000 centrifugeuses fin 2009 ou début 2010 (l'ampleur du retard infligé au programme reste débattue), mais elle a aussi catalysé le développement des capacités cyber iraniennes. L'Iran a répondu en investissant massivement dans son programme cyber offensif — Shamoon, deux ans après, est souvent lu comme une réponse. Stuxnet est aussi traité au Ch.18 (Israël) et au Ch.21 (OT/ICS).

**Shamoon v1/v2/v3 (2012-2018)** : wipers déployés contre Saudi Aramco (30 000 postes détruits en 2012 — l'un des incidents les plus destructeurs de l'histoire) et le secteur pétrolier. Attribution à l'Iran ; le lien avec APT33 est discuté. Message : « si vous nous attaquez (Stuxnet), nous pouvons frapper votre industrie ».

**Opérations contre l'Albanie (2022)** : wipers et ransomware déployés contre les systèmes gouvernementaux albanais après que l'Albanie a hébergé un groupe d'opposition iranien (MEK). L'Albanie a rompu les relations diplomatiques avec l'Iran — premier cas de rupture diplomatique pour cause de cyberattaque.

**CyberAv3ngers (fin 2023)** : ce groupe, présenté comme militant et rattaché par Washington aux Gardiens de la révolution, s'en prend à des automates Unitronics utilisés notamment par de petits services des eaux américains. Ils étaient visibles depuis Internet et protégés par le mot de passe d'usine. Le geste technique était élémentaire. Les opérateurs ont dû passer en conduite manuelle, ce qu'ils savaient heureusement encore faire.

**Stryker (mars 2026)** : Handala efface des dizaines de milliers d'appareils **avec Intune**, l'outil d'administration de la victime. Aucun malware : un compte administrateur suffit.[^handala] L'outil qui permet au service informatique d'effacer un téléphone perdu permet aussi à un intrus de les effacer tous. La parade n'est pas un antivirus : l'effacement en nombre doit exiger l'accord d'une seconde personne, et les comptes capables de l'ordonner doivent se compter sur les doigts d'une main.

**Supermarchés français (11-12 octobre 2026)** : régulateurs de froid modifiés à distance dans environ 700 magasins, au moins 15 départs de feu. Attribué par la France à l'unité iranienne Shahid Kaveh en novembre. Porte d'entrée : des équipements visibles depuis Internet.[^cti009] Personne n'avait considéré la vitrine réfrigérée d'un supermarché comme une infrastructure sensible. Elle réunissait pourtant trois ingrédients : un accès à distance, un effet physique et sept cents exemplaires identiques.

[^handala]: Département de la Justice, [des opérations psychologiques iraniennes perturbées](https://www.justice.gov/opa/pr/justice-department-disrupts-iranian-cyber-enabled-psychological-operations), 19 mars 2026.
[^cti009]: C4 / CERT-FR, [attaque contre des équipements frigorifiques en France](https://cert.cyber.gouv.fr/cti/CERTFR-2026-CTI-009/), CERTFR-2026-CTI-009, 9 novembre 2026 ; [déclaration du ministère](https://www.diplomatie.gouv.fr/en/presse-et-ressources/decouvrir-et-informer/actualites/declaration-d-attribution-a-l-iran-de-cyberattaques-visant-la-france).

---


## Chapitre 15 — Autres acteurs étatiques et zones grises

### 15.1 Acteurs régionaux documentés

**Vietnam — OceanLotus / APT32** : espionnage régional (ASEAN, dissidents vietnamiens, entreprises), sophistication croissante, macOS et mobile. **Pakistan — SideCopy, Transparent Tribe** : ciblage quasi exclusif de l'Inde (gouvernement, défense). **Turquie — Sea Turtle** : détournement DNS ciblant le Moyen-Orient et l'Europe (registrars compromis). **Amérique latine — Blind Eagle / APT-C-36** : ciblage régional (Colombie, Équateur).

### 15.2 Mercenaires cyber / PSO (Private Sector Offensive)

**NSO Group** (Israël — Pegasus) : spyware mobile exploitant des zero-days iOS/Android, vendu à des États pour la surveillance. Révélé par Citizen Lab et le consortium Pegasus Project (2021). Utilisé contre des journalistes, dissidents, opposants politiques, et même des chefs d'État. **Intellexa** (consortium européen — Predator) : concurrent de NSO, spyware similaire, sanctionné par le Trésor américain en 2024. **Candiru** (Israël) : spyware ciblant les navigateurs et les systèmes desktop.

Pourquoi la CTI les documente : leurs outils apparaissent dans les campagnes d'espionnage étatique — l'analyste qui identifie un spyware Pegasus sait que le commanditaire est un client étatique de NSO, pas un cybercriminel. Les régulations émergentes : Pall Mall Process, restrictions d'exportation, code de bonnes pratiques pour les États (2025), lignes directrices pour l'industrie (2026).

### 15.3 Zones grises crime-État

APT41 (double casquette espionnage/cybercrime), groupes ransomware russophones (tolérance étatique), DPRK (le vol de crypto est du cybercrime par la méthode, de l'action étatique par la finalité), et les hacktivistes instrumentalisés (NoName057(16), que la justice américaine décrit comme un projet monté par un organisme d'État russe et que l'UE a sanctionné en novembre 2026 ; IT Army of Ukraine, volontaires coordonnés par l'État).

**Une façade ne se démasque pas avec une intuition.** Un groupe se dit composé de citoyens indignés. Il choisit ses cibles le lendemain d'une annonce diplomatique et ne revendique jamais une opération gênante pour un pays donné. Ces éléments justifient une hypothèse. Ils ne remplacent pas une preuve d'organisation, de financement ou de commandement. Dans le cas de NoName057(16), il a fallu attendre un acte d'accusation américain, en décembre 2025, pour que le lien soit affirmé publiquement.[^doj-hacktivistes] Avant cette date, la formule correcte était « prorusse », pas « russe ».

[^doj-hacktivistes]: Département de la Justice, [actions contre CARR et NoName057(16)](https://www.justice.gov/opa/pr/justice-department-announces-actions-combat-two-russian-state-sponsored-cyber-criminal), 9 décembre 2025.

---
