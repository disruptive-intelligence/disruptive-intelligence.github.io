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

Le paysage réglementaire français impose plusieurs obligations de notification en cas d'incident cyber, avec des délais et des destinataires différents.

**CNIL — Violations de données personnelles.** Une violation qui présente un risque pour les personnes se notifie sous 72 heures après la « prise de connaissance » de la violation (article 33 du RGPD). La « prise de connaissance » n'est pas le moment de la détection de l'incident, mais celui où l'organisation acquiert une certitude raisonnable que des données personnelles sont compromises. La notification décrit la nature de la violation, les catégories de données concernées, le nombre de personnes touchées, les conséquences probables et les mesures prises. Si la violation présente un risque élevé pour les personnes (données de santé, données bancaires, données permettant l'usurpation d'identité), il faut également prévenir les personnes concernées (article 34 du RGPD).

Un **sous-traitant** ne notifie pas la CNIL à la place de son client : il le prévient dans les meilleurs délais, et c'est le responsable du traitement qui notifie.

Trois malentendus reviennent sans cesse. Le premier est d'attendre d'avoir tout compris : une notification incomplète à 72 heures vaut mieux qu'une notification parfaite en retard, et la CNIL prévoit justement un envoi en deux temps[^c9-cnil]. Le deuxième est de croire qu'un chiffrement sans vol n'est pas concerné : la disponibilité des données est atteinte, c'est donc aussi une violation. Le troisième est d'oublier le registre interne : toute violation s'y inscrit, même celle que l'on décide de ne pas notifier, avec la raison de cette décision.

**NIS 2 — Entités essentielles et importantes.** La directive est transposée en France par la loi du 23 décembre 2026, dite « loi Résilience », publiée au Journal officiel le lendemain[^c9-loi]. Son périmètre est considérablement plus large que celui de NIS 1 : environ 15 000 entités, contre quelques centaines auparavant, réparties en « entités essentielles » et « entités importantes » selon leur secteur et leur taille. Pour un incident important, son article 19 prévoit trois étapes :

1. **24 heures** : notification initiale, avec l'origine malveillante ou un effet à l'étranger s'ils sont suspectés ;
2. **72 heures** : notification intermédiaire, avec une première évaluation de la gravité, de l'impact et des indicateurs de compromission ;
3. **un mois** après la précédente : rapport final, ou rapport d'avancement si l'incident n'est pas traité.

Un incident est dit **important** s'il cause, ou peut causer, une perturbation grave du service, des pertes financières significatives, ou des dommages considérables à d'autres. Les amendes peuvent atteindre 10 M€ ou 2 % du chiffre d'affaires mondial pour une entité essentielle, 7 M€ ou 1,4 % pour une entité importante ; l'État et les collectivités en sont exclus. Des décrets doivent encore préciser certaines modalités : il faut suivre le site de l'ANSSI.

**ANSSI — OIV.** Les opérateurs d'importance vitale doivent notifier l'ANSSI dans les délais prescrits par les arrêtés sectoriels, typiquement « sans délai » pour les incidents majeurs. La loi Résilience prévoit pour eux un nouveau régime, avec une notification sous 24 heures, mais ce volet n'entrera en vigueur que par décret, au plus tard un an après la promulgation. D'ici là, les règles sectorielles actuelles s'appliquent. Le CERT-FR peut déployer des équipes en appui.

**Forces de l'ordre et assurance.** Le dépôt de plainte n'est pas une obligation réglementaire, mais il est nécessaire à l'enquête, et il conditionne l'indemnisation. Une entreprise ou un professionnel assuré doit déposer plainte dans les **72 heures** après avoir eu connaissance de l'atteinte[^c9-lopmi]. Cette règle vaut pour tous les dommages assurés, pas seulement pour la rançon. Il n'est pas nécessaire d'avoir terminé l'investigation : la plainte se dépose dès que l'incident est confirmé, avec les éléments disponibles, et on la complète ensuite.

D'autres régimes s'ajoutent selon le secteur, notamment la finance et la santé. Voici le tableau à garder sous la main :

| Qui | À qui | Délai | Point de départ |
|---|---|---|---|
| **Responsable d'un traitement de données personnelles** | CNIL | 72 h, si risque pour les personnes | Prise de connaissance de la violation |
| | Personnes concernées, si risque élevé | Dans les meilleurs délais | |
| **Entité essentielle ou importante** (NIS 2) | ANSSI | 24 h, puis 72 h, puis rapport à un mois | Connaissance d'un incident important |
| | Destinataires du service, s'ils sont touchés | Sans retard injustifié | |
| **Opérateur d'importance vitale** | ANSSI | Règles sectorielles ; 24 h dans le nouveau régime | Connaissance de l'incident |
| **Entité financière** (DORA) | ACPR ou AMF | 4 h après le classement en incident majeur, 24 h au plus tard ; puis 72 h ; puis un mois | Classement, connaissance |
| **Établissement de santé** | Agence régionale de santé et CERT Santé, par le portail de signalement | Sans délai | Incident grave |
| **Assuré cyber** | Plainte | 72 h | Connaissance de l'atteinte |
| | Assureur | Selon le contrat, souvent 24 à 48 h | Connaissance |

> **Piège fréquent :** les délais de la CNIL, de l'ANSSI et de l'assureur ne partent pas du même moment. Noter dans la main courante **l'heure de chaque prise de connaissance**, et qui l'a constatée.

La préparation de ces notifications en amont (templates pré-rédigés en Annexe C, contacts identifiés, processus documenté) accélère considérablement la réponse le jour J.

## 9.2 Cadre contractuel des prestataires et assurance cyber

Le contrat avec le prestataire PRIS doit prévoir les SLA d'intervention (délai maximum entre l'appel et l'arrivée sur site ou la connexion à distance), le périmètre (quelles activités sont couvertes, et le prestataire est-il qualifié pour chacune ?), les conditions de remontée d'information (que communique le PRIS au commanditaire, quand, sous quelle forme), les clauses de confidentialité (le PRIS a accès aux données les plus sensibles de l'organisation), et la responsabilité en cas de perte de preuve.

Deux clauses sont rarement lues avant l'incident, et toujours regrettées après. La première concerne le week-end : un délai de prise en charge de quatre heures « en jours ouvrés » ne vaut rien un vendredi à 23 h. La seconde concerne la propriété et le lieu de stockage des preuves : à qui appartiennent les images de disques, où sont-elles conservées, et pendant combien de temps ? Le prix à la journée et le nombre de jours réservés méritent aussi d'être fixés à froid.

L'assurance cyber est un élément de plus en plus important de la préparation IR. Les points clés à connaître avant l'incident : les conditions d'activation (notification dans les délais — souvent 24 à 48h, préservation des preuves, non-aggravation), la couverture (frais de réponse à incident, perte d'exploitation, frais juridiques, frais de notification, communication de crise — et éventuellement la rançon, sujet controversé et variable selon les polices), les exclusions (actes de guerre, faute intentionnelle, certaines exclusions spécifiques), les plafonds et franchises, et la liste de prestataires agréés par l'assureur (vérifier la compatibilité avec le PRIS sous contrat).

Il faut y ajouter un point qui surprend beaucoup de dirigeants : les **mesures de sécurité déclarées à la souscription**. Le questionnaire demandait si la MFA était déployée sur tous les accès distants, et quelqu'un a répondu oui. Si l'enquête montre que l'attaquant est entré par le seul VPN qui n'en avait pas, l'indemnisation peut être discutée.

Enfin, les **contrats des sous-traitants** font partie de la préparation. Ils devraient prévoir l'obligation d'alerter et son délai, la MFA sur les accès distants, un droit d'audit et la remise des journaux en cas d'incident. Dans le fil rouge, c'est précisément par un sous-traitant que tout commence.

## 9.3 Conservation de preuve et recevabilité judiciaire

Les preuves collectées pendant l'IR peuvent être utilisées dans une procédure pénale (plainte pour accès frauduleux aux systèmes — art. 323-1 du Code pénal, entrave au système — art. 323-2, extraction ou modification de données — art. 323-3, extorsion — art. 312-1) ou civile (action contre un prestataire défaillant, contentieux assurance). Elles gagnent à respecter la chaîne de custody : documentation de chaque acquisition, calcul et vérification des hash SHA256, stockage sécurisé et intégrité vérifiable. Le détail de la chaîne de custody est traité au Ch.25.

En droit pénal français, la preuve est libre : un élément imparfait n'est pas écarté d'office. Sa force dépend en revanche de la façon dont il a été recueilli. Un disque dont on ne sait plus qui l'a copié, ni quand, ni si l'original a été modifié depuis, sera facilement contesté. D'où l'intérêt de noter systématiquement qui, quand, comment, même quand on est persuadé que l'affaire n'ira pas en justice.

## 9.4 Fil rouge — BLACKTIDE : les obligations d'Arvantis

> **🔍 BLACKTIDE — Épisode 9**
>
> Arvantis est OIV sur 2 sites (Fos-sur-Mer et Lyon) → notification ANSSI obligatoire, effectuée le samedi 14 mars à 08h00. Données RH de 8 000 employés potentiellement exfiltrées (noms, adresses, RIB, numéros de sécurité sociale) → notification CNIL sous 72h, préparée par le DPO dès le samedi, envoyée le lundi 16 mars, avant la limite des 72h. Contrat PRIS en place avec CyberForce (SLA : 12h le week-end, couverture des 5 activités PRIS définies à cette date). Assurance cyber souscrite auprès d'AXA XL (plafond 5 M€, franchise 200 K€, exclusion rançon dans cette police, liste de prestataires agréés incluant CyberForce).

[^c9-loi]: [Loi n° 2026-1234 du 23 décembre 2026](https://www.senat.fr/dossier-legislatif/pjl24-033.html) relative à la résilience des infrastructures critiques et au renforcement de la cybersécurité, JO du 24 décembre 2026 (dossier du Sénat).
[^c9-cnil]: CNIL, [Notifier une violation de données personnelles](https://www.cnil.fr/fr/services-en-ligne/notifier-une-violation-de-donnees-personnelles)
[^c9-lopmi]: Article L. 12-10-1 du code des assurances, expliqué par [Osborne Clarke](https://www.osborneclarke.com/fr/insights/cyber-attaque-le-depot-dune-plainte-dans-les-72-heures-devient-obligatoire-pour-etre)

---
