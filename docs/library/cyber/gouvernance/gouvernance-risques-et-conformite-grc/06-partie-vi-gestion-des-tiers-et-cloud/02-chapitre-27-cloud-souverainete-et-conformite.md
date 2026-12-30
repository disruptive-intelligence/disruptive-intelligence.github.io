---
title: Chapitre 27 — Cloud, souveraineté et conformité
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/Gouvernance, risques et conformité (GRC).md
note: Gouvernance, risques et conformité (GRC)
up:
- - Gouvernance, risques et conformité (GRC)
  - ../index.md
- - Partie VI — Gestion des tiers et cloud
  - index.md
---

## 27.1 La responsabilité partagée

La sécurité du cloud repose sur un partage qui dépend du type de service.

| | IaaS | PaaS | SaaS |
|---|---|---|---|
| Bâtiment, matériel, virtualisation | Fournisseur | Fournisseur | Fournisseur |
| Système d'exploitation | **Client** | Fournisseur | Fournisseur |
| Application | **Client** | **Client** | Fournisseur |
| Configuration du service | **Client** | **Client** | **Client** |
| Identités et accès | **Client** | **Client** | **Client** |
| Données | **Client** | **Client** | **Client** |

Les trois dernières lignes ne changent jamais, et c'est là que se produisent la plupart des incidents : un espace de stockage rendu public, une clé d'accès oubliée dans un code source, un administrateur sans second facteur. Le fournisseur peut être irréprochable et le client compromis. La gouvernance fait donc écrire ce partage pour chaque service, ligne par ligne, avec un nom du côté client. La sauvegarde est la question la plus souvent mal comprise : beaucoup de services SaaS garantissent la disponibilité, pas la restauration d'un fichier supprimé il y a trois mois.

## 27.2 Souveraineté : de quoi parle-t-on ?

Trois questions différentes se cachent sous ce mot. **Où sont les données ?** C'est la localisation. **Qui les administre ?** Un ingénieur de support peut y accéder depuis un autre continent. **Quel droit s'applique au fournisseur ?** Une entreprise soumise au droit d'un pays tiers peut recevoir une injonction, même si les serveurs sont à Paris.

Le **Cloud Act** américain de 2018 permet aux autorités des États-Unis, dans le cadre d'une procédure judiciaire, de demander à un fournisseur soumis à leur droit des données qu'il détient, où qu'elles soient stockées. La **section 702 de la loi FISA** autorise la surveillance de communications de personnes étrangères situées hors des États-Unis à des fins de renseignement ; le Congrès l'a prolongée le 20 décembre 2026 jusqu'en juin 2027[^c27-fisa].

Pour les données personnelles, les transferts vers les États-Unis s'appuient aujourd'hui sur le **cadre de protection des données UE–États-Unis**, une décision d'adéquation de juillet 2023. Elle a succédé au *Privacy Shield*, annulé en 2020 par l'arrêt dit Schrems II. Le Tribunal de l'Union a rejeté un recours contre elle le 3 septembre 2025, et un pourvoi a été formé devant la Cour de justice[^c27-dpf]. Le cadre reste donc valable, mais contesté. Une organisation prudente note quels services en dépendent, et ce qu'elle ferait s'il tombait, comme ses deux prédécesseurs.

## 27.3 Les réponses possibles

- **Choisir une offre qualifiée SecNumCloud.** Cette qualification de l'ANSSI combine des exigences techniques élevées et une protection contre les lois extraterritoriales. Elle s'attache à un **service** et non à une marque : un fournisseur peut proposer un service qualifié et vingt autres qui ne le sont pas. On consulte la liste officielle au moment du choix, car elle évolue vite[^c27-snc].
- **Chiffrer avec des clés que le fournisseur ne détient pas.** L'efficacité dépend de l'endroit où les données sont déchiffrées. Si l'application du fournisseur les traite en clair, il y a accès pendant ce temps.
- **Répartir selon la sensibilité.** Un site vitrine et une base de données de santé n'ont pas à suivre la même règle.
- **Négocier la localisation, le support et la transparence** sur les demandes d'autorités étrangères.
- **Garder la capacité de partir**, avec des formats ouverts et un export testé.

Il est inutile de transformer ce sujet en principe absolu. Pour une PME sans donnée sensible, le risque le plus probable est un compte volé, pas une injonction étrangère. Pour un opérateur de santé, une administration ou une entreprise qui possède un savoir-faire convoité, la question mérite une vraie analyse, avec la direction.

## 27.4 Les règles propres à l'État et à la santé

La circulaire du 5 juillet 2021, dite « cloud au centre », fait du cloud le mode d'hébergement de référence pour les nouveaux projets de l'État. Pour les données les plus sensibles, l'**article 31 de la loi du 21 mai 2024** (loi SREN) est allé plus loin. Il impose à l'administration de l'État, à ses opérateurs et à certains groupements d'intérêt public de recourir à des prestataires qui garantissent notamment la protection contre l'accès d'autorités d'États tiers. Son décret d'application est entré en vigueur le 17 avril 2026[^c27-sren]. Une dérogation temporaire est possible, encadrée et motivée. La première tâche d'un responsable est donc de déterminer si ses données sont « d'une sensibilité particulière » au sens du texte, et d'écrire la réponse.

Les données de santé suivent la certification HDS, dont les règles ont été renforcées en 2026 (Ch.12). HDS et SecNumCloud ne se confondent pas : le premier concerne l'hébergement de données de santé, le second un niveau de confiance élevé pour tout type de données sensibles.

L'usage du cloud n'exonère pas de l'homologation. Le système déployé reste celui de l'organisation, et l'ANSSI publie des recommandations pour l'hébergement des systèmes sensibles dans le cloud[^c27-anssi].

## 27.5 Le questionnaire cloud

| Thème | Questions à poser |
|---|---|
| Localisation | Dans quels pays sont stockées les données, les sauvegardes, les journaux ? |
| Accès | Qui administre et assiste, depuis où, avec quelle traçabilité ? |
| Droit applicable | De quel droit relèvent le fournisseur et sa maison mère ? Comment traite-t-il une injonction ? |
| Chiffrement | En transit, au repos, et qui détient les clés ? |
| Conformité | Quels certificats, sur quel périmètre exact, avec quelle date de fin ? |
| Journalisation | Quels journaux sont disponibles, combien de temps, à quel prix ? |
| Incidents | Sous quel délai sommes-nous prévenus, par quel canal ? |
| Continuité | Quel engagement de disponibilité, quelle sauvegarde, quel test ? |
| Réversibilité | Quel format, quel délai, quel coût, quelle preuve de destruction ? |

La question sur les journaux est celle que l'on regrette de ne pas avoir posée. Plusieurs fournisseurs réservent les journaux détaillés à leurs offres les plus chères, et l'on découvre le jour de l'incident que la preuve n'existe pas.

## 27.6 Fil rouge : Néoforma quitte Nantes

Le datacenter de Nantes, non certifié, est le risque critique SS3. Marine compare trois offres. La moins chère est certifiée HDS pour l'hébergement physique seulement, ce qui laisserait l'infogérance hors du certificat. La deuxième couvre toutes les activités, mais facture la réversibilité au prix fort. La troisième couvre les activités utiles et accepte un export de test avant la signature.

La migration dure cinq mois. Elle comprend une copie chiffrée, une vérification d'intégrité, un mois de fonctionnement en parallèle, puis la destruction des supports de Nantes, attestée par un procès-verbal. Cette dernière étape a failli être oubliée. Sans elle, SS3 serait resté ouvert, avec 3 millions de dossiers sur des disques dont plus personne ne s'occupait.

[^c27-fisa]: CyberScoop, [section 702 : prolongation temporaire jusqu'en juin 2027](https://cyberscoop.com/fisa-section-702-temporary-six-month-reauthorization-june-2027/), décembre 2026.
[^c27-dpf]: Journal officiel de l'Union européenne, [pourvoi C-703/25 P, Latombe c. Commission](https://eur-lex.europa.eu/eli/C/2025/6610/oj).
[^c27-snc]: ANSSI, [prestataires de services d'informatique en nuage qualifiés SecNumCloud](https://cyber.gouv.fr/prestataires-de-services-dinformatique-en-nuage-secnumcloud).
[^c27-sren]: Ministère de l'Économie, direction des affaires juridiques, [fiche technique sur la mise en œuvre de l'article 31 de la loi du 21 mai 2024](https://www.economie.gouv.fr/daj/nouvelle-fiche-technique-sur-la-mise-en-oeuvre-de-larticle-31-de-la-loi-du-21-mai-2024-visant-securiser-et-reguler-lespace-numerique-associee-des) ; décret n° 2026-272 du 14 avril 2026.
[^c27-anssi]: ANSSI, [Recommandations pour l'hébergement des SI sensibles dans le cloud](https://messervices.cyber.gouv.fr/guides/recommandations-pour-lhebergement-des-si-sensibles-dans-le-cloud).

---
