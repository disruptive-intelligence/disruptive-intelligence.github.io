---
title: Chapitre 14 — Données volées et marchés de la fuite
source: Cyber/01 CTI & renseignement/Menace cyber/Dark Web.md
note: Dark Web
up:
- - Dark Web
  - ../index.md
- - 'Partie III — Écosystèmes du DARK WEB : espaces, acteurs et culture'
  - index.md
---

Les données volées sont l'un des produits les plus échangés sur le dark web. Credentials, identités, dossiers médicaux, données d'entreprise — chaque type a son marché, son prix, ses acheteurs.

## 14.1 Types de données en circulation

**Credentials**. Couples email/mot de passe issus de breaches. Vendus en bulk (listes de millions d'entrées, souvent recyclées) ou au détail (comptes vérifiés sur un service précis).

**Logs d'infostealers**. Sessions complètes avec credentials, cookies, données machine — traités au Ch.15 en détail.

**Données bancaires**. Numéros de carte, CVV, accès aux comptes. Marché organisé, avec boutiques et vérificateurs de cartes. Prix selon fraîcheur et pays.

**Données personnelles (fullz)**. Identité complète : nom, adresse, SSN/NIR, date de naissance, documents d'identité scannés. Utilisées pour fraude à l'identité, ouverture de comptes frauduleux.

**Données d'entreprise**. Documents internes, propriété intellectuelle, emails, bases clients. Les volumes exfiltrés par ransomware alimentent cette catégorie.

**Données de santé**. Dossiers médicaux, très prisés pour la fraude à l'assurance (US), le chantage, et la fraude à l'identité. Prix affiché plus élevé que la moyenne, surtout aux États-Unis.

**Données gouvernementales**. Accès ou exfiltrations concernant administrations. Rareté élevée, prix variables selon sensibilité.

**Données industrielles / défense**. Spécifications techniques, plans, documents classifiés. Niche — DARKSTREAM s'inscrit dans cette catégorie. Acheteurs : concurrents industriels, services de renseignement étrangers, parfois groupes ransomware cherchant un levier de revente.

## 14.2 Grille de prix indicative 2026

Prix **affichés** relevés par SOCRadar pour 2026[^socradar-prix]. Un prix affiché n'est ni un prix payé, ni la preuve que le produit existe.

| Produit | Prix affiché |
|---|---|
| Donnée personnelle à l'unité | 1-4 USD |
| Numéro de sécurité sociale américain | 1-6 USD |
| Carte bancaire | 5-50 USD |
| Fullz (identité complète) | 20-100 USD |
| Accès à un compte bancaire | 200-500 USD, plus de 1 000 selon le solde |
| Dossier médical (États-Unis) | 250-310 USD |
| Log d'infostealer | 5-50 USD |
| Abonnement à un infostealer | 100-200 USD par mois |
| Kit d'hameçonnage AiTM | 120-350 USD |
| Attaque DDoS | à partir de 20 USD |

**Accès à une entreprise : quatre chiffres, quatre méthodes.**

| Source | Mesure | Valeur |
|---|---|---|
| DBIR 2026 | Médiane, compte utilisateur | 700 USD |
| DBIR 2026 | Médiane, compte administrateur | 1 300 USD |
| Darkweb IQ (Chainalysis) | Moyenne, début 2026 | 439 USD |
| Rapid7 | Moyenne 2025 | 113 275 USD |

L'écart ne vient pas d'une contradiction : chez Rapid7, quelques annonces à plusieurs millions tirent la moyenne. La **médiane** dit ce que coûte un accès ordinaire : quelques centaines de dollars à un peu plus de mille. Sources : DBIR[^dbir-2], Chainalysis[^iab-prix], Rapid7[^rapid7-prix].

> **⚠️ ALERTE ANALYSTE** : Dans un rapport, donner la source, la date et le type de mesure (affiché, médian, moyen). Un prix très bas peut signaler un lot recyclé ; un prix très haut, une vitrine sans acheteur.

## 14.3 Le lifecycle d'un breach

Les données volées suivent un cycle prévisible.

**Phase 1 — Exploitation privée**. Le groupe auteur du breach exploite d'abord les données pour son propre compte — ransomware, fraude, chantage de la victime. Durée : jours à mois.

**Phase 2 — Vente exclusive**. Les données sont mises en vente à prix élevé, avec clause d'exclusivité (pas de revente par le vendeur). Acheteurs : autres groupes cybercriminels cherchant un levier, concurrents industriels (rare et risqué), services de renseignement (cas politiques).

**Phase 3 — Revente large**. Si les données ne sont pas exclusivement vendues, ou si les termes d'exclusivité sont violés, revente à multiple acheteurs avec prix décroissant.

**Phase 4 — Publication publique / gratuite**. Après que la valeur commerciale a été extraite, les données sont souvent publiées gratuitement sur des canaux Telegram, pastebins, forums. Sert à construire la réputation d'un vendeur ou à publier sous couvert idéologique.

**Phase 5 — Intégration dans les bases publiques**. Have I Been Pwned (1 064 fuites, 18,1 milliards de comptes fin 2026[^hibp-offres]) indexe les adresses pour prévenir les victimes, sans donner les mots de passe associés. D'autres services, comme DeHashed, **revendent les données elles-mêmes** : ce n'est pas la même chose en droit (Ch.48). Les données deviennent **un asset défensif** — les DSI peuvent vérifier si leurs emails sont compromis.

La durée entre phase 1 et phase 5 varie considérablement — quelques semaines pour des petits breaches de moindre intérêt, plusieurs années pour des breaches majeurs gardés exclusifs longtemps.

## 14.4 Vérification de l'authenticité

Les annonces de données volées sont **massivement polluées par des scams, des recyclages, et des fabrications**. La vérification d'authenticité est un skill central de l'analyste.

**Échantillons**. Seule l'organisation concernée peut dire s'ils sont vrais : lui transmettre une description ou un condensat, pas le fichier par courriel. Ne jamais les envoyer sur un service public d'analyse (Annexe D).

**Fraîcheur**. Les données déjà vues dans des breaches publics (via HIBP, DeHashed) sont probablement recyclées. L'inverse ne prouve rien : ces bases ne contiennent pas tout.

**Spécificité**. Des données très spécifiques à une organisation (noms d'employés internes, codes produit internes, contrats signés) sont plus crédibles que des templates génériques.

**Corroboration externe**. La victime confirme-t-elle ? Un CERT ou prestataire IR est-il impliqué ? Des indices publics confirment-ils la compromission (notifications régulateurs, communiqué de presse) ?

**Cohérence interne**. Les formats, conventions, horodatages sont-ils cohérents ? Une base de données avec des inconsistances format (dates parfois US, parfois EU) signale potentiellement un assemblage factice.

**Volume et échantillon**. Dix fichiers vrais prouvent que **ces dix fichiers** sont sortis, pas que le vendeur détient les 420 Go annoncés. Le volume se vérifie côté victime, dans les journaux réseau.

**Pas de demande d'échantillon ciblé**. Réclamer « le fichier qui contient tel nom » semble efficace, mais incite le vendeur à fouiller, voire à retourner voler, et lui apprend ce qui compte pour la victime. Ce geste relève d'enquêteurs habilités (Ch.22).

Voir Annexe E pour une grille d'évaluation complète de crédibilité.

## 14.5 La dimension sectorielle

Les données volées ne sont pas distribuées uniformément. Les rapports d'éditeurs décrivent une concentration sur les secteurs à forte valeur : institutions financières (cartes, credentials bancaires, accès systèmes de trading), santé (dossiers médicaux, chantage, fraude assurance), télécommunications (SIM swapping, accès réseaux), gouvernement (données classifiées, identités fonctionnaires). Chaque secteur a son **modèle de monétisation** propre — détaillé au Ch.35.

## 14.6 Fil rouge — DARKSTREAM : premiers échantillons

> **🌐 DARKSTREAM — Épisode 8 : analyse des échantillons**
>
> Vectris, propriétaire des documents, demande à Athéna d'examiner les 5 échantillons publiés et les 3 transmis par les enquêteurs. Les originaux sont hachés et scellés ; Lucas travaille sur des copies, dans une VM jetable **sans réseau**, jamais sur la machine de production. Extraction des métadonnées avec exiftool.
>
> **Fichier 1** — « Propulsion_specs_Rev7.pdf ». 14 pages, schémas techniques. Métadonnées internes : auteur « M. Dubois », entreprise « Vectris Aerospace », créé en Nov 2025, modifié en Dec 2025. Word → PDF. Numéro de révision cohérent avec conventions Vectris.
>
> **Fichier 2** — « Supplier_list_2025.xlsx ». 340 lignes de fournisseurs. Formatage Excel, adresses cohérentes (pays UE, US, Asie). Contient un fournisseur de test interne reconnu par le RSSI de Vectris (un fournisseur fictif, inséré exprès comme **marqueur**, présent dans une seule version du fichier).
>
> **Fichier 3** — extrait email. Export de boîte mail interne d'un ingénieur R&D. Discussions techniques, jamais publiées publiquement. Content cohérent avec un vol Office 365.
>
> Les 3 échantillons additionnels : d'autres spécifications techniques, notes de réunion, extrait budgétaire.
>
> **Verdict Lucas** : les **8 fichiers** viennent de Vectris, confiance élevée : le marqueur et les condensats correspondent aux originaux. Les métadonnées, elles, se falsifient et ne comptent que comme indice. Reste **non démontré** : que le vendeur détient les 420 Go. Le chiffre concorde avec le volume estimé par le prestataire dans les journaux réseau, ce qui le rend plausible. Lucas alerte aussitôt la cellule de crise et la DGSI.
>
> Question suivante : qui est aero_source ? Est-ce l'attaquant initial, un proxy, un courtier ? Prochaine étape : élargir le profiling via les autres activités du pseudonyme et via l'analyse des flux crypto associés.

[^socradar-prix]: SOCRadar, [Dark Web Price Index 2026](https://socradar.io/blog/dark-web-price-index-2026/). Prix affichés, pas prix payés.
[^dbir-2]: Verizon, [DBIR 2026](https://www.verizon.com/business/resources/T343/reports/2026-dbir-data-breach-investigations-report.pdf).
[^iab-prix]: Chainalysis, [rançongiciels, rapport 2026](https://www.chainalysis.com/blog/crypto-ransomware-2026/), 26 février 2026, données Darkweb IQ.
[^rapid7-prix]: Stingrai, [prix du dark web 2026](https://www.stingrai.io/blog/dark-web-data-pricing-2026), qui reprend Rapid7 (31 mars 2026).
[^hibp-offres]: Have I Been Pwned, [offres](https://haveibeenpwned.com/Subscription), consulté le 24 décembre 2026.

---
