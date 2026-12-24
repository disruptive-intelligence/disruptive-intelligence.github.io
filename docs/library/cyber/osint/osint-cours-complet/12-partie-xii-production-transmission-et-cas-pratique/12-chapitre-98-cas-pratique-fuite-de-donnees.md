---
title: 'Chapitre 98 — Cas pratique : fuite de données'
source: Cyber/02 OSINT/Méthode & enquête/OSINT — cours complet.md
note: OSINT — cours complet
up:
- - OSINT — cours complet
  - ../index.md
- - PARTIE XII — Production, transmission et cas pratiques
  - index.md
---

## 98.1 Présentation du cas

Une organisation découvre via veille externe qu'une fuite de données semble la concerner : un dump apparu sur un forum cybercriminel, prétendant contenir des emails internes. Le RSSI mandate l'analyste OSINT pour :

- Confirmer ou infirmer la fuite.
- Évaluer le volume et la sensibilité.
- Identifier la source probable.
- Documenter pour action légale et notification CNIL (RGPD).

## 98.2 Étape 1 — Préservation et accès

**OPSEC stricte.** La lecture du forum est confiée à un prestataire de CTI ou à l'équipe qui a ce cadre. L'analyste ne crée pas de compte criminel, ne négocie pas et n'achète rien.

**Capture.** Hunchly du post de vente. L'extrait n'est ouvert que par l'organisation elle-même : ce sont ses données.

**Hash** systématique.

## 98.3 Étape 2 — Vérification

**Sample analysis.** Le vendeur publie un extrait de 10 e-mails. L'organisation, propriétaire des données, vérifie :

- Format cohérent avec format internes de l'organisation.
- Adresses email correspondent aux conventions internes.
- Sujets cohérents avec l'activité.
- Métadonnées cohérentes (timestamps plausibles, expéditeurs vérifiables sur LinkedIn).

**Conclusion préliminaire.** Extrait authentique, confirmé en retrouvant les mêmes messages dans la messagerie interne (identifiant `Message-ID`, date, taille). Le volume annoncé ne l'est pas.

**Attention aux vieilles données revendues.** Comparez les dates : beaucoup d'annonces recyclent une ancienne fuite, ou celle d'un partenaire.

## 98.4 Étape 3 — Estimation du volume

**Selon le post de vente.** ~50 000 emails. Période couverte : janvier-décembre 2025.

**Tarif demandé.** 25 000 $ en BTC.

**Cohérence.** Cohérent avec dump de boîte email exploitée ou avec un leak structuré (employé compromis).

## 98.5 Étape 4 — Source probable

**Hypothèses.**

| H | Source |
|---|---|
| H1 | Compte email d'un employé compromis (phishing, stealer log) |
| H2 | Accès serveur interne (intrusion réseau) |
| H3 | Insider |
| H4 | Fournisseur cloud compromis |

**Indices.**

- Vérification Hudson Rock / SpyCloud sur domaines emails de l'organisation : plusieurs employés ont machines compromises par stealer logs récents.
- Hudson Rock signale, pour le même domaine, des accès à des services cloud. Les identifiants ne sont pas affichés, et n'ont pas à l'être.

**Conclusion préliminaire.** H1 et H4 plausibles. Possiblement combinaison.

## 98.6 Étape 5 — Attribution

**Posteur.** Username `cyberseller22` sur le forum.

**Recherche cross-plateformes.** `cyberseller22` actif sur 3 forums. Historique : vente régulière de dumps. Pas de signature étatique.

**Conclusion attribution.** Acteur criminel privé (broker). Pas opération étatique apparente. Pas attribution précise possible en OSINT.

## 98.7 Étape 6 — Action

**Immédiat.**

- **CNIL** : notification dans les 72 heures après avoir **pris connaissance** de la violation (RGPD, art. 33). On notifie avec ce que l'on sait, on complète ensuite.
- **NIS 2**, si l'organisation est concernée : alerte précoce sous 24 heures, notification sous 72 heures, rapport final sous un mois.
- **Assurance** : plainte dans les 72 heures après connaissance de l'atteinte, sinon pas d'indemnisation (code des assurances, art. L.12-10-1).
- Préservation des pièces (hash + captures Hunchly).
- Communication interne (RSSI + direction).
- Audit interne (qui est compromis ? quels emails ont fuité ?).
- Réinitialisation des mots de passe **et révocation des sessions** : un infostealer vole aussi les cookies, qui survivent au changement de mot de passe.
- Notification des personnes concernées si données personnelles (RGPD art. 34).

**Court terme.**

- Plainte pénale (accès frauduleux et extraction de données, art. 323-1 et 323-3 ; recel).
- **Pas d'achat du fichier** : c'est du recel, et cela finance l'auteur. Un achat sous contrôle ne se décide que par les enquêteurs.
- Veille proactive pour d'autres apparitions.

## 98.8 Étape 7 — Production

**Rapport RSSI.**

> **BLUF.** Une fuite de données a été identifiée sur forum cybercriminel, contenant probablement ~50 000 emails internes 2025. Extrait vérifié en interne, volume non confirmé. Origine la plus probable : des comptes d'employés compromis par infostealer. Confiance : modérée. Risques : exposition de données commerciales, données personnelles, extorsion. **Recommandations : notification CNIL immédiate, réinitialisation comptes compromis, audit, communication maîtrisée.**

## 98.9 Étape 8 — Suite

**Veille post-rapport.**

- Surveillance des autres forums.
- Surveillance des canaux Telegram pour publications progressives.
- Alertes en cas de leak public.

## 98.10 Pédagogie

Ce cas illustre :

- OSINT pour CTI défensive.
- Workflow notification CNIL.
- Identification source via stealer logs (Hudson Rock).
- Cadre légal RGPD strict.
- Coordination avec RSSI / RGPD / avocats.

-----
