---
title: Chapitre 9 — Préparation juridique, réglementaire et contractuelle
source: Cyber/06 Détection & réponse/Réponse à incident/Réponse à incident.md
note: Réponse à incident
up:
- - Réponse à incident
  - ../index.md
- - 'Partie II — Préparation : avant que l''incident n''arrive'
  - index.md
---

## 9.1 Obligations de notification

**Le tableau à garder sous la main :**

| Qui | À qui | Délai | Point de départ |
|---|---|---|---|
| **Responsable d'un traitement de données personnelles** | CNIL | 72 h | Prise de connaissance de la violation |
| | Personnes concernées, si risque élevé | Dans les meilleurs délais | |
| **Entité essentielle ou importante** (NIS 2) | ANSSI | 24 h, puis 72 h, puis rapport à un mois | Connaissance d'un incident important |
| | Destinataires du service, s'ils sont touchés | Sans retard injustifié | |
| **Opérateur d'importance vitale** | ANSSI | Règles sectorielles ; 24 h dans le nouveau régime | Connaissance de l'incident |
| **Entité financière** (DORA) | ACPR ou AMF | 4 h après le classement en incident majeur, 24 h au plus tard ; puis 72 h ; puis un mois | Classement, connaissance |
| **Établissement de santé** | Agence régionale de santé et CERT Santé, par le portail de signalement | Sans délai | Incident grave |
| **Assuré cyber** | Plainte | 72 h | Connaissance de l'atteinte |
| | Assureur | Selon le contrat, souvent 24 à 48 h | Connaissance |

**NIS 2 en France.** La loi du 23 décembre 2026, dite « loi Résilience », a été publiée le 24 décembre[^c9-loi]. Son article 19 prévoit :

1. **24 heures** : notification initiale, avec l'origine malveillante ou un effet à l'étranger s'ils sont suspectés ;
2. **72 heures** : notification intermédiaire, avec une première évaluation de la gravité, de l'impact et des indicateurs de compromission ;
3. **un mois** après la précédente : rapport final, ou rapport d'avancement si l'incident n'est pas traité.

- Un incident est **important** s'il cause ou peut causer une perturbation grave du service, des pertes financières significatives, ou des dommages considérables à d'autres.
- Amendes : jusqu'à 10 M€ ou 2 % du chiffre d'affaires mondial pour une entité essentielle, 7 M€ ou 1,4 % pour une entité importante. L'État et les collectivités en sont exclus.
- Des décrets doivent encore préciser certaines modalités. Suivre le site de l'ANSSI.
- Le volet sur les opérateurs d'importance vitale entrera en vigueur par décret, au plus tard un an après la promulgation. D'ici là, les règles sectorielles actuelles s'appliquent.

**CNIL.**

- La « prise de connaissance » correspond à une certitude **raisonnable** que des données personnelles sont touchées.
- Une notification incomplète à 72 heures vaut mieux qu'une notification complète en retard : la CNIL prévoit un envoi en deux temps[^c9-cnil].
- Un chiffrement sans vol est **aussi** une violation : la disponibilité est atteinte.
- Toute violation s'inscrit dans le registre interne, même si elle n'est pas notifiée.

**Forces de l'ordre.**

- La plainte n'est pas obligatoire, mais elle est nécessaire à l'enquête.
- Elle conditionne l'indemnisation : plainte dans les **72 heures** après avoir eu connaissance de l'atteinte[^c9-lopmi]. Cela vaut pour tous les dommages assurés, pas seulement la rançon.
- L'enquête interne n'a pas besoin d'être terminée. On complète ensuite.

> **Piège fréquent :** les délais de la CNIL, de l'ANSSI et de l'assureur ne partent pas du même moment. Noter dans la main courante **l'heure de chaque prise de connaissance**, et qui l'a constatée.

## 9.2 Cadre contractuel des prestataires et assurance cyber

**Contrat de réponse à incident, à vérifier :**

- [ ] délai de prise en charge à distance et sur site, week-end compris ;
- [ ] activités couvertes et qualifications détenues ;
- [ ] prix à la journée et nombre de jours réservés ;
- [ ] confidentialité, lieu de stockage des preuves, durée de conservation ;
- [ ] propriété des preuves et du rapport.

**Contrat d'assurance, à vérifier :**

- [ ] numéro d'appel et délai de déclaration ;
- [ ] prestataires imposés, compatibles ou non avec le vôtre ;
- [ ] frais couverts : réponse, perte d'exploitation, juridique, notification ;
- [ ] exclusions, plafond, franchise ;
- [ ] mesures de sécurité déclarées à la souscription. Une MFA annoncée mais absente peut coûter l'indemnisation.

**Contrats des sous-traitants :** obligation d'alerter, délai, MFA sur les accès distants, droit d'audit, remise des journaux.

## 9.3 Conservation de preuve et recevabilité judiciaire

Infractions les plus courantes : accès frauduleux (art. 323-1 du Code pénal), entrave au système (323-2), extraction ou modification de données (323-3), extorsion (312-1).

Au pénal, la preuve est libre : un élément imparfait n'est pas écarté d'office, mais sa force dépend de la façon dont il a été recueilli. D'où l'intérêt de noter qui, quand, comment, et de calculer les empreintes. La méthode est au chapitre 25.

## 9.4 Fil rouge — BLACKTIDE : les obligations d'Arvantis

> **🔍 BLACKTIDE — Épisode 9**
>
> Arvantis est OIV sur 2 sites (Fos-sur-Mer et Lyon) → notification ANSSI obligatoire, effectuée le samedi 14 mars à 08h00. Données RH de 8 000 employés potentiellement exfiltrées (noms, adresses, RIB, numéros de sécurité sociale) → notification CNIL sous 72h, préparée par le DPO dès le samedi, envoyée le lundi 16 mars, avant la limite des 72h. Contrat PRIS en place avec CyberForce (SLA : 12h le week-end, couverture des 5 activités PRIS définies à cette date). Assurance cyber souscrite auprès d'AXA XL (plafond 5 M€, franchise 200 K€, exclusion rançon dans cette police, liste de prestataires agréés incluant CyberForce).

[^c9-loi]: [Loi n° 2026-1234 du 23 décembre 2026](https://www.senat.fr/dossier-legislatif/pjl24-033.html) relative à la résilience des infrastructures critiques et au renforcement de la cybersécurité, JO du 24 décembre 2026 (dossier du Sénat).
[^c9-cnil]: CNIL, [Notifier une violation de données personnelles](https://www.cnil.fr/fr/services-en-ligne/notifier-une-violation-de-donnees-personnelles)
[^c9-lopmi]: Article L. 12-10-1 du code des assurances, expliqué par [Osborne Clarke](https://www.osborneclarke.com/fr/insights/cyber-attaque-le-depot-dune-plainte-dans-les-72-heures-devient-obligatoire-pour-etre)

---
