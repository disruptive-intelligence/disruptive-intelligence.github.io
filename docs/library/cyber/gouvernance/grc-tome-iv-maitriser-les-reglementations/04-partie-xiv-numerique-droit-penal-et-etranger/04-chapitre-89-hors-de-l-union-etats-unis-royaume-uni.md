---
title: 'Chapitre 89 — Hors de l''Union : États-Unis, Royaume-Uni, Suisse, Asie'
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome IV, Maîtriser les réglementations.md
note: GRC — Tome IV, Maîtriser les réglementations
up:
- - GRC — Tome IV, Maîtriser les réglementations
  - ../index.md
- - Partie XIV — Numérique, droit pénal et étranger
  - index.md
---

Une éditrice de Nantes ouvre un bureau à New York, signe un distributeur à Genève et un client à Singapour. Elle demande à son RSSI « la liste des lois ». Il ne peut pas la donner, et personne ne le peut. Il peut donner mieux : les questions à poser dans chaque pays, et le nom des textes que l'on rencontre d'abord.

## 89.1 Les cinq questions à poser partout

1. Avons-nous là-bas des salariés, des clients, des données ou un établissement ?
2. Qui doit être prévenu en cas d'incident, et en combien de temps ?
3. Les données peuvent-elles sortir du pays ?
4. Une autorité peut-elle les demander, même si elles se trouvent en Europe ?
5. Certaines technologies, dont le chiffrement, sont-elles contrôlées ?

Un avocat local répond. Cinq questions précises lui coûtent une demi-journée. « Que faut-il faire ? » lui prendrait un mois.

## 89.2 Les États-Unis, un assemblage

Il n'existe pas de loi fédérale générale sur les données personnelles. On trouve des lois **sectorielles**, comme **HIPAA** pour la santé ou **GLBA** pour la finance, et des lois d'**États**. Fin 2026, entre 23 et 24 États en avaient une, selon la façon de compter. La Californie est la plus connue. Tous les États ont en outre leur règle de notification des fuites.

Les sociétés cotées déclarent un incident **significatif** dans un document public, sous quatre jours ouvrés après avoir conclu qu'il l'est. Des organisations professionnelles demandent la suppression de cette obligation. Aucune décision en ce sens n'était connue fin 2026[^c89-sec]. Pour les infrastructures critiques, une règle fédérale prévoyant un signalement sous 72 heures, et sous 24 heures en cas de paiement d'une rançon, était en dernière phase d'examen depuis octobre 2026, sans publication connue[^c89-circia].

Un texte souvent cité, le **CLOUD Act**, permet à la justice américaine de demander des données à un prestataire relevant de sa juridiction, où qu'elles soient stockées. Il ne donne pas un accès libre et permanent. Il crée un risque juridique, que l'on traite par le choix du prestataire, le chiffrement et le contrat (chapitre 101).

## 89.3 Le Royaume-Uni, proche et distinct

Le pays a gardé un RGPD britannique, retouché depuis. Il bénéficie d'une décision d'adéquation de l'Union. Côté cybersécurité, un texte étend les règles issues de la première directive NIS, notamment aux prestataires de services gérés. Les deux chambres l'ont approuvé en décembre 2026. La sanction royale était attendue, et beaucoup de mesures dépendront de règlements ultérieurs[^c89-uk].

Dans les marchés publics et chez beaucoup de clients, le label **Cyber Essentials** est demandé. Il porte sur cinq protections simples. C'est un bon point d'entrée pour un fournisseur étranger.

## 89.4 La Suisse, 24 heures

La nouvelle loi sur la protection des données s'applique depuis septembre 2023. Sa logique est proche du RGPD, avec une particularité : les sanctions pénales visent d'abord des **personnes**, pas l'entreprise.

Depuis le 1er avril 2025, les exploitants d'infrastructures critiques signalent une cyberattaque à l'office fédéral compétent dans les **24 heures**, et complètent sous quatorze jours. Au premier semestre 2026, l'office a reçu 200 annonces à ce titre[^c89-ch].

## 89.5 L'Asie, des délais parfois très courts

**En Chine**, trois grands textes se combinent : cybersécurité, sécurité des données, informations personnelles. L'export de certaines données suppose une procédure. Depuis le 1er novembre 2025, un incident relativement grave se signale en une heure pour une infrastructure critique, et en quatre heures pour les autres exploitants de réseau[^c89-cn].

**À Hong Kong**, une ordonnance sur les systèmes des infrastructures critiques s'applique depuis le 1er janvier 2026. **En Inde**, les règles de la loi sur les données personnelles ont été publiées en novembre 2025 ; l'essentiel s'applique en mai 2027, avec un rapport détaillé à l'autorité sous 72 heures après une violation[^c89-in]. **Singapour** et le **Japon** ont des cadres établis de longue date, tous deux dotés d'une autorité spécialisée.

## 89.6 Un tableau par pays, et un réflexe

| Pays | Notre présence | Autorité ou client à prévenir | Délai | Sortie des données | Contact local | Vérifié le |
|---|---|---|---|---|---|---|
| Suisse | Distributeur | Client, par contrat | 24 h | Libre vers l'Union | Me X | 12/01 |
| États-Unis | 6 salariés, 40 clients | Selon l'État et le contrat | Variable | Cadre à vérifier | Me Y | 15/01 |

On garde la colonne « vérifié le ». Ces règles bougent vite, et une certitude de l'an dernier est une hypothèse.

Le réflexe enfin, le jour d'une crise internationale : on prend comme horloge commune le délai **le plus court**, et l'on prépare une fiche de faits unique en anglais. Le reste s'ajuste.

[^c89-sec]: Davis Polk, [Your 2026 Form 10-K Roadmap](https://www.davispolk.com/insights/client-update/your-2026-form-10-k-roadmap) ; SEC, formulaire 8-K, rubrique 1.05. Sur les lois des États : FPF, [Third Annual Report on the State Comprehensive Privacy Law Landscape](https://fpf.org/blog/fpf-releases-third-annual-report-on-the-state-comprehensive-privacy-law-landscape/).
[^c89-circia]: Covington, [CISA Submits Final CIRCIA Rule for OMB Review](https://www.insideprivacy.com/critical-infrastructure/cisa-submits-final-circia-rule-for-omb-review/), octobre 2026.
[^c89-uk]: Pinsent Masons, [UK NIS updated: new cyber law finalised](https://www.pinsentmasons.com/out-law/news/uk-nis-updated-new-cyber-law-finalised), décembre 2026 ; [fiche du Parlement britannique](https://bills.parliament.uk/Bills/4035).
[^c89-ch]: OFCS, [fiche sur l'obligation de signaler](https://www.ncsc.admin.ch/dam/ncsc/de/dokumente/meldepflicht/Merkblatt-BACS-Meldepflicht-fr.pdf.download.pdf/Merkblatt-BACS-Meldepflicht-fr.pdf) ; Confédération suisse, [communiqués](https://www.admin.ch/fr/newnsb/vzO9wG1V7K0D-m73EJw8W).
[^c89-cn]: DLA Piper, [China: new, stricter and 4-hour data breach reporting requirements](https://privacymatters.dlapiper.com/2025/09/china-new-stricter-and-4-hour-data-breach-reporting-requirements-for-certain-incidents/), septembre 2025.
[^c89-in]: Hogan Lovells, [India's Digital Personal Data Protection Act 2023 brought into force](https://www.hoganlovells.com/en/publications/indias-digital-personal-data-protection-act-2023-brought-into-force-), novembre 2025.
