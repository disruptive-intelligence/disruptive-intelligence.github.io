---
title: Chapitre 27 — Due diligence technologique, cyber, données et IA
source: Cyber/01 CTI & renseignement/Influence & intelligence économique/Due diligence.md
note: Due diligence
up:
- - Due diligence
  - ../index.md
- - Partie V — Due diligence transactionnelle et par fonction
  - index.md
---

**Objectifs.** Évaluer un système d'information (architecture, applications critiques, dette technique, dépendances, coûts) ; apprécier la posture de cybersécurité d'une cible et ses incidents passés ; utiliser l'OSINT cyber dans le respect du droit ; situer la cible au regard de NIS2, DORA, du Cyber Resilience Act, du RGPD et de l'AI Act à l'automne 2026 ; évaluer l'usage de l'IA par la cible et la propriété de ses données.

**Prérequis.** Chapitres 6, 9, 24 et 25.

> ➜ **Pour aller plus loin.** Le cours de renseignement sur les menaces cyber (CTI) approfondit l'analyse des fuites de données, des journaux de logiciels espions et des menaces visant une organisation.

> 🎯 **Livrable du chapitre.** Une **fiche de risque technologique et cyber** : cartographie simplifiée du système d'information, applications critiques et leur état, dette technique et investissements nécessaires, posture de sécurité, incidents connus, exposition observée de l'extérieur, situation réglementaire, usage de l'IA, avec les investissements et protections recommandés.

## 27.1 Le système d'information

| Domaine | Questions |
|---|---|
| **Cartographie** | Quelles applications soutiennent quels processus ? Lesquelles sont critiques (production, facturation, commandes, paie) ? |
| **Architecture et hébergement** | Serveurs sur site, hébergement externe, services cloud ; localisation des données |
| **Dette technique** | Applications obsolètes, versions plus maintenues par l'éditeur, développements spécifiques non documentés, dépendance à une personne |
| **Dépendances** | Éditeurs, prestataires d'infogérance, fournisseurs cloud ; clauses de réversibilité ; clauses de changement de contrôle dans les licences |
| **Licences** | Conformité des licences logicielles (un audit d'éditeur peut coûter cher) ; licences de logiciels libres (chapitre 25) |
| **Équipes et coûts** | Effectifs informatiques, compétences, budget rapporté au chiffre d'affaires |
| **Intégration** | Compatibilité avec les systèmes de l'acheteur ; coût et durée de la migration |

> 🚩 **Signal d'alerte.** Un progiciel de gestion intégré (ERP) dont la version n'est plus maintenue par l'éditeur, personnalisé par un développeur unique, sans documentation. Le risque est à la fois opérationnel (panne), sécuritaire (vulnérabilités non corrigées) et financier (migration coûteuse).

## 27.2 La posture de cybersécurité

**Les éléments à examiner :**

- **Gouvernance** : responsable de la sécurité, politique, budget, rattachement à la direction ;
- **Gestion des identités et des accès** : authentification multifacteur, comptes à privilèges, départs des salariés ;
- **Protection** : mises à jour, outils de détection sur les postes et serveurs, segmentation du réseau, protection de la messagerie ;
- **Sauvegardes** : fréquence, isolement (une sauvegarde accessible depuis le réseau peut être chiffrée par un rançongiciel), **tests de restauration** ;
- **Détection et réponse** : surveillance, plan de réponse aux incidents, contrat avec un prestataire d'intervention ;
- **Incidents passés** : nature, impact, déclarations aux autorités (CNIL, autorités sectorielles), mesures prises ;
- **Tests** : audits et tests d'intrusion récents, et suivi de leurs recommandations ;
- **Assurance cyber** : existence, montants, exclusions (chapitre 26).

**Les moyens de la due diligence cyber** : questionnaire, entretiens avec les équipes, revue des rapports d'audit, et, **uniquement avec l'autorisation écrite de la cible**, des tests techniques. Tester les systèmes d'une cible sans autorisation peut constituer une infraction (chapitre 6).

## 27.3 L'OSINT cyber

Une partie de l'exposition d'une entreprise est observable de l'extérieur sans action intrusive :

| Source | Ce qu'elle peut révéler | Précautions |
|---|---|---|
| Moteurs qui recensent les services exposés sur internet (données déjà collectées par ces services) | Services accessibles, versions logicielles obsolètes, interfaces d'administration exposées | Consulter les données existantes ; **ne pas** lancer soi-même de balayage actif sans autorisation |
| Registres de certificats, enregistrements de noms de domaine | Sous-domaines, services oubliés, configurations de messagerie | Données techniques publiques |
| Bases de fuites de données et journaux de logiciels espions (*infostealers*) accessibles via des fournisseurs de renseignement sur les menaces | Identifiants de salariés compromis, accès à des portails de l'entreprise | **Ne jamais utiliser** les identifiants ; se limiter à des indicateurs agrégés (nombre, services concernés, dates) ; respecter le RGPD |
| Sites de revendication des groupes de rançongiciels, presse spécialisée | Attaques passées non déclarées | Informations souvent invérifiables ; à traiter comme des pistes |

> 🔎 **En due diligence.** L'OSINT cyber ne mesure pas la sécurité d'une entreprise ; il fournit des **indices** et des **questions**. Dans une mission collaborative, les constats sont présentés à la cible, qui peut les expliquer ou les corriger.

## 27.4 Les cadres réglementaires à l'automne 2026

| Texte | Objet | Situation |
|---|---|---|
| **NIS2** (directive (UE) 2022/2555) | Obligations de cybersécurité et de notification d'incidents pour les entités « essentielles » et « importantes » de nombreux secteurs (énergie, transport, santé, industrie manufacturière de certains produits, numérique, etc.) | En France, la loi n° 2026-1234 du 23 décembre 2026, dite « Résilience », transpose la directive. L'ANSSI a publié en mars 2026 un référentiel technique (ReCyF) pour préparer les entités concernées, dont le nombre est estimé entre 15 000 et 18 000. Des décrets préciseront encore plusieurs obligations |
| **DORA** (règlement (UE) 2022/2554) | Résilience opérationnelle numérique du secteur financier et de ses prestataires informatiques critiques | Applicable depuis le 17 janvier 2025. Les autorités européennes tiennent une liste de prestataires critiques, actualisée en décembre 2026 |
| **Cyber Resilience Act** (règlement (UE) 2024/2847) | Exigences de cybersécurité pour les produits comportant des éléments numériques | Obligations de signalement des vulnérabilités activement exploitées à partir de septembre 2026 ; obligations principales à partir de décembre 2027 |
| **RGPD** | Protection des données personnelles | En vigueur ; registre des traitements, délégué à la protection des données, analyses d'impact, notification des violations à la CNIL |
| **AI Act** (règlement (UE) 2024/1689), modifié en 2026 | Encadrement des systèmes d'IA selon leur niveau de risque | Interdictions et obligations relatives aux modèles d'IA à usage général déjà applicables depuis 2025 ; application générale au 2 août 2026 ; obligations relatives aux systèmes à haut risque reportées par l'« Omnibus numérique sur l'IA » au 2 décembre 2027 (systèmes autonomes) et au 2 août 2028 (systèmes intégrés dans des produits réglementés) |

> 🗓 **Vérifié le 31/12/2026** — NIS2 en France : [loi n° 2026-1234 du 23 décembre 2026](https://blog.landot-avocats.net/wp-content/uploads/2026/12/joe_20261224_0300_0004.pdf), publiée au Journal officiel du 24 décembre ; référentiel ReCyF de l'ANSSI publié le 17/03/2026. AI Act : texte de l'Omnibus numérique adopté par le Parlement européen le 16/06/2026 et par le Conseil le 29/06/2026. Ces deux points doivent être revérifiés à la date de chaque mission.

> 🔎 **En due diligence.** Pour une cible qui entrera dans le champ de NIS2, la question n'est pas seulement de savoir si elle est conforme aujourd'hui, mais **ce que coûtera** sa mise en conformité. Ce coût doit figurer dans le plan d'affaires corrigé.

## 27.5 Les données personnelles de la cible

**Les points à vérifier** : registre des traitements ; base légale des principaux traitements (clients, salariés, prospection) ; délégué à la protection des données ; analyses d'impact pour les traitements à risque ; contrats avec les sous-traitants ; transferts de données hors de l'Union et leur encadrement ; violations de données notifiées ; contrôles et sanctions de la CNIL ou d'autres autorités.

**La valeur des données** : une partie de la valeur d'une cible repose parfois sur ses bases de données (clients, prospects, données industrielles). Il faut vérifier qu'elles ont été **collectées légalement** et qu'elles **pourront être utilisées** par l'acheteur pour les finalités envisagées.

## 27.6 L'IA utilisée ou développée par la cible

**Les questions** : quels systèmes d'IA la cible utilise-t-elle (recrutement, notation de clients, maintenance prédictive, service client) ou développe-t-elle ? Relèvent-ils d'une catégorie à haut risque au sens de l'AI Act ? Sur quelles données ont-ils été entraînés, et la cible a-t-elle les droits sur ces données ? Quelles garanties de supervision humaine, de documentation et de qualité existent ? Quels risques de dépendance à un fournisseur de modèle ?

> ⚠️ **Piège.** Valoriser une « technologie d'IA propriétaire » qui repose en réalité sur l'appel à un modèle d'un fournisseur tiers, sans différenciation technique ni droits particuliers sur les données. La due diligence technologique doit distinguer ce qui appartient à la cible de ce qu'elle loue.

## 27.7 À qui appartient le code

En France, les droits sur un logiciel écrit par un salarié dans l'exercice de ses fonctions reviennent à l'employeur. Rien de tel pour un **prestataire**, un stagiaire ou un fondateur avant la création de la société : sans cession écrite, ils restent propriétaires de ce qu'ils ont écrit. On dresse donc la liste de tous les contributeurs, à partir de l'historique du dépôt de code et non d'une déclaration, puis l'on cherche un contrat pour chacun.

Les brevets et les marques se vérifient dans les bases officielles : titulaire, pays, dates, paiement des annuités. On contrôle aussi que le nom de domaine principal appartient bien à la société, et pas au fondateur à titre personnel.

## 27.8 Les composants libres

Aucun logiciel moderne n'est écrit entièrement par ses auteurs. On demande l'inventaire des composants, appelé **SBOM**, et on le recalcule avec un outil d'analyse. On regarde deux choses. Les **licences** d'abord : certaines, dites à réciprocité, obligent sous conditions à publier le code qui les incorpore. Les **vulnérabilités** ensuite, avec le retard de mise à jour qu'elles révèlent. Le cours [Sécurité applicative (AppSec)](../../../hardening/securite-applicative-appsec/index.md) détaille cette analyse, et [Vulnerability management & intelligence](../../../vulnerabilites/vulnerability-management-intelligence/index.md) la façon de trier les failles.

## 27.9 L'état réel de la technologie

La **dette technique** se constate en regardant les gens travailler. Combien de temps pour mettre en ligne une correction ? Combien de personnes savent faire fonctionner la partie centrale ? Que se passe-t-il quand le serveur principal tombe ? Une démonstration préparée ne répond à aucune de ces questions. On demande une journée avec l'équipe, sans la direction, et l'on fait installer le produit à partir de zéro en suivant la documentation.

## Le fil rouge

> 🧵 **Fil rouge — vendredi 12 février 2027.** Le prestataire de renseignement sur les menaces auquel Altaris fait appel fournit, sous forme agrégée, les résultats de sa recherche sur les domaines de Tejo : **37 identifiants** de salariés de Tejo figurent dans des journaux de logiciels espions collectés entre 2024 et 2026, dont 6 associés au portail d'accès à distance à l'ERP. Altaris n'utilise évidemment aucun de ces identifiants.
>
> La data room indique « aucun incident de sécurité significatif ». Mais une brève de la presse économique portugaise de mars 2024 mentionnait « une perturbation informatique de plusieurs jours » chez Tejo. Interrogé, le directeur financier reconnaît une attaque par rançongiciel, résolue sans paiement grâce à des sauvegardes « en partie récentes » ; l'incident n'a pas été déclaré à l'autorité portugaise de protection des données, alors que des données de salariés ont pu être affectées.
>
> Le questionnaire cyber montre en outre que l'ERP de Tejo tourne sur une version dont la maintenance par l'éditeur s'est arrêtée en 2025, et que l'authentification multifacteur n'est pas activée pour l'accès à distance.
>
> Léa ajoute à la matrice : investissements de sécurité et migration de l'ERP chiffrés par l'expert informatique (1,2 M€) ; déclaration spécifique du vendeur sur les incidents ; indemnité spécifique sur les conséquences de l'incident de 2024 ; mesures immédiates (authentification multifacteur, réinitialisation des identifiants) dès la réalisation, voire avant si la cible l'accepte.

## Erreurs fréquentes et faux sentiments de sécurité

| Erreur | Correction |
|---|---|
| Se contenter d'un questionnaire déclaratif | Confronter aux rapports d'audit, entretiens, OSINT cyber |
| Tester les systèmes de la cible sans autorisation | Obtenir une autorisation écrite avant tout test technique |
| Utiliser des identifiants trouvés dans des fuites | Ne jamais les utiliser ; travailler sur des indicateurs agrégés |
| Croire la déclaration « aucun incident » | Rechercher les incidents dans la presse et les sources spécialisées |
| Ignorer le coût de la mise en conformité réglementaire | Le chiffrer et l'intégrer au plan |
| Valoriser une « IA propriétaire » sans vérifier ce qui appartient réellement à la cible | Distinguer technologie propre et services loués |

## Bonnes pratiques

- ✅ **P0** — Identifier les applications critiques et leur état de maintenance.
- ✅ **P0** — Vérifier l'authentification multifacteur, les sauvegardes isolées et testées, et l'historique des incidents.
- ✅ **P1** — Mener un OSINT cyber passif, dans le respect du droit.
- ✅ **P1** — Chiffrer la dette technique, la mise en conformité et les investissements de sécurité.
- ✅ **P2** — Cartographier l'usage de l'IA et la propriété des données.

## Limites

Une due diligence cyber documentaire ne prouve pas qu'une entreprise n'est pas compromise : un attaquant peut être présent sans avoir été détecté. Seule une investigation technique approfondie, autorisée par la cible, permet d'aller plus loin. Les protections contractuelles (déclarations, indemnités) et les mesures immédiates après la réalisation complètent l'analyse.

## Exercice guidé

> 📝 **Exercice.** Une société de logistique ciblée déclare : aucun incident ; sauvegardes quotidiennes sur un serveur du même réseau ; authentification multifacteur pour la messagerie seulement ; un logiciel de gestion d'entrepôt développé il y a dix ans par un prestataire disparu. Une recherche passive montre une interface d'administration de ce logiciel exposée sur internet.
>
> Listez les risques et les recommandations.

**Corrigé.**

- **Risques** : sauvegardes non isolées (vulnérables à un rançongiciel) ; accès non protégés par authentification multifacteur ; logiciel critique non maintenu, sans éditeur, probablement vulnérable ; interface d'administration exposée, cible facile ; déclaration « aucun incident » à vérifier.
- **Recommandations** : test autorisé de l'exposition ; isolement des sauvegardes et tests de restauration ; généralisation de l'authentification multifacteur ; plan de remplacement du logiciel chiffré et intégré au prix ; déclaration spécifique du vendeur sur l'absence d'incident ; mesures immédiates à la réalisation (fermeture de l'interface exposée).

## Synthèse

- Le **système d'information** s'évalue par ses applications critiques, sa dette technique, ses dépendances et son coût d'intégration.
- La **posture cyber** repose sur la gouvernance, les accès, la protection, les sauvegardes, la détection et l'historique des incidents.
- L'**OSINT cyber** est utile s'il reste passif et légal.
- **NIS2**, **DORA**, le **Cyber Resilience Act**, le **RGPD** et l'**AI Act** imposent des calendriers qu'il faut dater et chiffrer.
- Les **données** et l'**IA** de la cible doivent être réellement détenues et légalement exploitables.

## Auto-évaluation

1. Pourquoi des sauvegardes sur le même réseau ne suffisent-elles pas ?
2. Que peut-on faire, et ne pas faire, avec les journaux de logiciels espions ?
3. Où en est la transposition de NIS2 en France à l'automne 2026 ?
4. Quelles sont les nouvelles dates d'application des obligations « haut risque » de l'AI Act ?
5. Pourquoi tester les systèmes d'une cible exige-t-il une autorisation écrite ?

*Réponses : (1) parce qu'un rançongiciel peut les chiffrer en même temps que les systèmes de production ; (2) en tirer des indicateurs agrégés, jamais utiliser les identifiants ; (3) la directive est transposée par la loi du 23 décembre 2026, dont plusieurs décrets d'application restent attendus ; (4) 2 décembre 2027 pour les systèmes autonomes, 2 août 2028 pour ceux intégrés dans des produits réglementés ; (5) parce qu'un test non autorisé peut constituer une intrusion pénalement réprimée.*

---
