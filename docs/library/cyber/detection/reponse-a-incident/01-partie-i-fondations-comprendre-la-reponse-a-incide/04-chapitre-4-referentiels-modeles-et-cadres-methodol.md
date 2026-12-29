---
title: Chapitre 4 — Référentiels, modèles et cadres méthodologiques
source: Cyber/06 Détection & réponse/Réponse à incident/Réponse à incident.md
note: Réponse à incident
up:
- - Réponse à incident
  - ../index.md
- - 'Partie I — Fondations : comprendre la réponse à incident'
  - index.md
---

## 4.1 NIST SP 800-61 — le cadre de référence international

La **révision 3** (avril 2025) a remplacé la révision 2 de 2012. Le document a changé de nature[^c4-nist] :

| | Révision 2 (2012, retirée) | Révision 3 (2025, en vigueur) |
|---|---|---|
| **Forme** | Guide pratique de gestion des incidents | Profil du cadre NIST CSF 2.0 |
| **Organisation** | Cycle en quatre phases | Six fonctions |
| **Message** | Une équipe traite des incidents | La réponse fait partie de la gestion des risques, en continu |

Les six fonctions, vues depuis la réponse à incident :

- **Gouverner, Identifier, Protéger** : la préparation ;
- **Détecter, Répondre, Rétablir** : l'incident lui-même ;
- l'**amélioration** alimente toutes les autres, pendant l'incident et pas seulement après.

Les **quatre phases de 2012** restent le vocabulaire le plus répandu, y compris dans ce cours :

1. préparation ;
2. détection et analyse ;
3. confinement, éradication et rétablissement ;
4. activité après l'incident.

Limites : peu de détail technique, contexte réglementaire américain, peu de place pour la gestion de crise.

## 4.2 SANS PICERL — les 6 phases

*Preparation, Identification, Containment, Eradication, Recovery, Lessons Learned.*

- Il **sépare** confinement, éradication et rétablissement, qui demandent des compétences et des durées différentes.
- C'est le modèle des formations SANS, donc celui de nombreux praticiens.
- Limite : il se lit comme une ligne droite. En réalité, on revient sans cesse en arrière.

## 4.3 ISO 27035 — le cadre normatif

- Norme en plusieurs parties sur la gestion des incidents, à relier à un SMSI ISO 27001.
- Forte sur la gouvernance et la documentation, plus légère sur la technique.
- Utile pour justifier son organisation devant un auditeur.

## 4.4 Cadre ANSSI, CERT-FR et PRIS

**L'ANSSI et le CERT-FR.** L'ANSSI est l'autorité nationale. Son centre de réponse, le CERT-FR, reçoit les déclarations, publie avis et alertes, et appuie les victimes les plus critiques. Les autres organisations s'appuient sur les CSIRT régionaux ou sectoriels et sur [17Cyber](https://17cyber.gouv.fr/).

**Les fiches réflexes du CERT-FR**, à imprimer avant d'en avoir besoin[^c4-rfx] :

| Situation | Qualifier | Endiguer |
|---|---|---|
| Chiffrement ou effacement en cours | [RFX-001](https://cert.cyber.gouv.fr/fiche/CERTFR-2024-RFX-001/) | [RFX-002](https://cert.cyber.gouv.fr/fiche/CERTFR-2024-RFX-002/) |
| Compte de messagerie compromis | [RFX-003](https://cert.cyber.gouv.fr/fiche/CERTFR-2024-RFX-003/) | [RFX-004](https://cert.cyber.gouv.fr/fiche/CERTFR-2024-RFX-004/) |
| Système compromis | [RFX-005](https://cert.cyber.gouv.fr/fiche/CERTFR-2024-RFX-005/) | [RFX-006](https://cert.cyber.gouv.fr/fiche/CERTFR-2024-RFX-006/) |
| Site web défiguré | [RFX-007](https://cert.cyber.gouv.fr/fiche/CERTFR-2024-RFX-007/) | [RFX-008](https://cert.cyber.gouv.fr/fiche/CERTFR-2024-RFX-008/) |
| Équipement de bordure réseau | [2025-RFX-001](https://cert.cyber.gouv.fr/fiche/CERTFR-2025-RFX-001/) | [2025-RFX-002](https://cert.cyber.gouv.fr/fiche/CERTFR-2025-RFX-002/) |
| Tenant Azure (Entra ID, Microsoft 365) | [2025-RFX-003](https://cert.cyber.gouv.fr/fiche/CERTFR-2025-RFX-003/) | [2025-RFX-004](https://cert.cyber.gouv.fr/fiche/CERTFR-2025-RFX-004/) |
| Tiers compromis | [2025-RFX-005](https://cert.cyber.gouv.fr/fiche/CERTFR-2025-RFX-005/) | [2025-RFX-006](https://cert.cyber.gouv.fr/fiche/CERTFR-2025-RFX-006/) |
| Fuite de données | [2025-RFX-007](https://cert.cyber.gouv.fr/fiche/CERTFR-2025-RFX-007/) | [2025-RFX-008](https://cert.cyber.gouv.fr/fiche/CERTFR-2025-RFX-008/) |
| Infostealer | [2026-RFX-001](https://cert.cyber.gouv.fr/fiche/CERTFR-2026-RFX-001/) | [2026-RFX-002](https://cert.cyber.gouv.fr/fiche/CERTFR-2026-RFX-002/) |

**La remédiation selon l'ANSSI : E3R.** Trois temps, puis la reconstruction[^c4-e3r] :

| Phase | But | Exemple |
|---|---|---|
| **Endiguement** | Limiter la liberté de l'attaquant, gagner du temps, préserver les traces | Couper Internet, mettre les sauvegardes hors d'atteinte |
| **Éviction** | Recréer un cœur de confiance hors de portée de l'attaquant | Remplacer un annuaire compromis par un annuaire sain |
| **Éradication** | Depuis ce cœur, retirer les accès restants et surveiller les retours | Réinstaller secteur par secteur, déployer l'EDR |

L'ordre compte : **éradiquer avant d'avoir un cœur de confiance ne tient pas**. L'attaquant revient par ce qui reste compromis.

![Schéma temporel : gestion de crise, investigation et supervision en continu, puis endiguement, éviction, éradication et reconstruction](../../../../assets/reponse-a-incident-e3r-dans-le-temps.webp)

*L'enquête et la supervision durent pendant toute la remédiation, et après. Schéma : [ANSSI, Piloter la remédiation](https://messervices.cyber.gouv.fr/documents-guides/20231218_Volet_operationnel_cyberattaquesetremediation_a5_v1j.pdf), [Licence ouverte 1.0](https://www.etalab.gouv.fr/licence-ouverte-open-licence/), recadré.*

**Le référentiel PRIS** qualifie les prestataires de réponse. La version 3.3 (15 décembre 2026) compte six activités : recherche d'indicateurs de compromission, investigation numérique, analyse de code malveillant, pilotage des investigations, gestion de crise d'origine cyber et, nouveauté, **pilotage de la remédiation**[^c4-pris]. Un prestataire peut n'être qualifié que pour certaines : vérifier sa décision de qualification.

**Les obligations de notification** sont réunies au chapitre 9.

**Les services d'enquête** :

- **OFAC**, l'Office anti-cybercriminalité de la police nationale, qui a succédé à l'OCLCTIC fin 2023 (ne pas confondre avec l'OFAC américain, qui gère les sanctions financières) ;
- l'**Unité nationale cyber** de la gendarmerie, qui a pris la suite du C3N ;
- la **BL2C** de la préfecture de police de Paris ;
- la section spécialisée du **parquet de Paris**, compétente dans toute la France pour les affaires complexes.

En pratique, la plainte se dépose auprès du commissariat ou de la brigade, ou par courrier au procureur. L'orientation se fait ensuite.

## 4.5 Kill Chain, Diamond Model et ATT&CK comme outils d'investigation

| Outil | La question qu'il aide à poser |
|---|---|
| **Cyber Kill Chain** | À quelle étape l'avons-nous vu, et où sont les traces des étapes d'avant ? |
| **Diamond Model** | Qui, avec quel outil, depuis quelle infrastructure, contre quelle cible ? |
| **MITRE ATT&CK** | Comment nommer cette technique, quelle détection et quelle mesure lui répondent ? |

Depuis 2026, ATT&CK a réorganisé les techniques qui neutralisent les défenses : « désactiver ou modifier des outils » est passé de `T1562.001` à `T1685`[^c4-att]. Les rapports plus anciens gardent l'ancien identifiant.

## 4.6 Intérêt et limites des modèles

- Les phases se **chevauchent** : on contient en enquêtant, on enquête en évinçant.
- Un modèle sert d'aide-mémoire (« a-t-on pensé aux sauvegardes ? ») et de langage commun (« nous sommes en endiguement »).
- Ce n'est pas une liste à dérouler dans l'ordre.

> **Piège fréquent :** supprimer au fil de l'eau chaque porte dérobée découverte, parce que l'occasion se présente. Cela prévient l'attaquant et détruit des traces. Sauf danger immédiat, noter la persistance, la surveiller, et la retirer avec les autres au moment de l'éviction (chapitre 27).

## 4.7 Fil rouge — BLACKTIDE : le cadre opérationnel

> **🔍 BLACKTIDE — Épisode 4**
>
> L'IRP d'Arvantis, écrit deux ans plus tôt, reprend les 4 phases de l'ancienne version du NIST SP 800-61 et les décline en actions concrètes. Le vocabulaire reste compris de tous ; le passage à la révision 3 est noté pour le RETEX. Le mapping ATT&CK est utilisé comme grille de lecture des TTP observées au fil de l'investigation — chaque technique identifiée est documentée avec son ID ATT&CK dans le journal d'incident.
>
> Le prestataire PRIS sous contrat, CyberForce, utilise son propre cadre méthodologique (basé sur SANS PICERL), compatible avec le cadre interne d'Arvantis. L'articulation a été définie contractuellement : CyberForce apporte l'expertise forensic et l'expérience d'incidents similaires, l'équipe interne apporte la connaissance du SI et du contexte métier. L'IR lead reste Nadia (interne) — le consultant senior de CyberForce est en support, pas en pilotage.
>
> L'ANSSI est notifiée à 08h00 (obligation OIV — site de Fos-sur-Mer). Le CERT-FR accuse réception et propose un appui : déploiement d'une équipe spécialisée OT pour auditer le réseau SCADA de Fos, prévu pour lundi.

[^c4-nist]: NIST, [SP 800-61 Rev. 3](https://csrc.nist.gov/pubs/sp/800/61/r3/final), avril 2025.
[^c4-rfx]: CERT-FR, [Fiches réflexes](https://cert.cyber.gouv.fr/fiche/). Les fiches existent aussi en PDF, sous licence CC BY-NC-SA 4.0.
[^c4-e3r]: ANSSI, [Piloter la remédiation](https://messervices.cyber.gouv.fr/documents-guides/20231218_Volet_operationnel_cyberattaquesetremediation_a5_v1j.pdf), volet opérationnel, décembre 2023.
[^c4-pris]: ANSSI, [Mise à jour du référentiel d'exigences PRIS](https://cyber.gouv.fr/actualites/mise-a-jour-referentiel-pris/), 15 décembre 2026.
[^c4-att]: MITRE ATT&CK, [T1685 — Disable or Modify Tools](https://attack.mitre.org/techniques/T1685/)

---
