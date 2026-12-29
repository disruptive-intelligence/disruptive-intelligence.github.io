---
title: 'Chapitre 40 — Scénarios d''incident : atelier de synthèse'
source: Cyber/06 Détection & réponse/Réponse à incident/Réponse à incident.md
note: Réponse à incident
up:
- - Réponse à incident
  - ../index.md
- - Partie VIII — Post-incident, maturité et capitalisation
  - index.md
---

*Chaque scénario se lit de la même façon : la situation, les questions, les gestes, la leçon.*

---

## 40.1 Scénario 1 — Ransomware avec double extorsion (synthèse BLACKTIDE)

**La situation.** Vendredi 22 h 17, outil d'administration à distance sur un contrôleur de domaine, défenses coupées par stratégie de groupe, serveurs de fichiers qui commencent à chiffrer.

| Moment | Décision | Ce qui la rend bonne ou mauvaise |
|---|---|---|
| Première heure | Isoler ou observer ? | Un chiffrement en cours ne s'observe pas |
| Nuit | Couper 3 sites ou 15 ? | Le périmètre connu, avec une date de révision |
| Matin | Redémarrer lundi ? | Impossible tant que l'annuaire appartient à l'attaquant |
| Jour 1 | Payer ? | Sauvegardes hors ligne intactes : non |
| Jour 5 | Évincer | Porte fermée, persistances connues, contrôleur pivot prêt |
| Jour 11 | Données publiées | Personnes prévenues, secrets exposés changés |

**La leçon.** Trois alertes isolées ont été classées sans suite en cinq semaines. Le vrai gain est là : relier les petites alertes.

## 40.2 Scénario 2 — Compromission de messagerie (BEC)

**La situation.** La directrice financière reçoit du directeur général une demande de virement urgent de 2,3 M€. Le message vient de sa **vraie** boîte.

**Ce que montrent les journaux :**

- trois jours plus tôt, connexion réussie depuis un hébergeur étranger, après une page de connexion imitée ;
- pas de MFA : le directeur l'avait refusée ;
- règle qui range les réponses de la banque dans un dossier caché ;
- douze e-mails envoyés à des partenaires.

**Les gestes, dans l'ordre :**

1. **appeler la banque** pour bloquer ou rappeler le virement ;
2. désactiver le compte, révoquer les sessions ;
3. exporter puis supprimer la règle ;
4. chercher la même page de connexion chez les autres salariés ;
5. prévenir les douze destinataires, par téléphone ;
6. déposer plainte.

**La leçon.** Le virement a été arrêté par une règle simple : rappeler la personne sur un numéro déjà connu. La MFA s'applique aussi à la direction.

## 40.3 Scénario 3 — Exfiltration de données / espionnage

**La situation.** Un partenaire prévient une entreprise de biotechnologie : ses documents de recherche circulent sur un forum.

**L'enquête :**

- un poste de recherche contacte depuis huit mois un domaine rare ;
- les données partent en petits morceaux dans des requêtes DNS, quelques centaines de mégaoctets par semaine ;
- l'outil a été installé par une clé USB trouvée sur le parking ;
- aucun privilège d'administration, annuaire sain.

**Les gestes :** rester discret, collecter mémoire et disque, chercher le même domaine partout, puis couper **en une fois** le domaine, le poste et le compte. Prévenir l'ANSSI ou la DGSI si le contexte évoque une puissance étrangère.

**La leçon.** Aucun seuil de volume n'a été dépassé. Seules la **rareté** du domaine et la **longueur** des requêtes DNS trahissaient la fuite.

## 40.4 Scénario 4 — Compromission supply chain

**La situation.** L'éditeur d'un logiciel de supervision industrielle a diffusé une mise à jour piégée. L'alerte arrive trois semaines plus tard, par un CERT sectoriel.

**Quatre questions, dans l'ordre :**

1. Avons-nous ce logiciel, et où ? (l'inventaire répond en minutes, ou en jours)
2. La version piégée a-t-elle été installée ?
3. L'implant a-t-il parlé à l'extérieur ? (DNS, proxy, pare-feu)
4. Si oui, qu'a fait l'attaquant ensuite ?

**Les gestes :** isoler les serveurs concernés même sans preuve d'activité, conserver leur image, changer les secrets qu'ils détenaient, attendre une version **confirmée saine** avant de réinstaller.

**La leçon.** « Installé mais dormant » n'est pas « sans danger ». Le compte de service du logiciel avait souvent des droits partout.

## 40.5 Scénario 5 — Insider threat

**La situation.** Une personne du bureau d'études démissionne pour un concurrent. Après son départ, on découvre 50 Go copiés sur une clé USB et 15 Go envoyés vers un stockage personnel.

**Ce qui change :**

- les accès étaient **légitimes** : on cherche un usage anormal, pas une intrusion ;
- les **RH et le juridique** pilotent, la technique fournit les preuves ;
- l'enquête doit être proportionnée et respecter le règlement intérieur, la charte informatique et la vie privée ;
- le poste rendu est **mis sous scellé**, pas réattribué ;
- le nombre de personnes informées reste minimal.

**Les fondements possibles**, à valider par un avocat : secret des affaires (article L. 151-1 du Code de commerce), secret de fabrication (L. 1227-1 du Code du travail), abus de confiance (314-1 du Code pénal).

**La leçon.** Geler le poste d'une personne qui part vers un concurrent est une mesure simple, à prévoir avec les RH et à annoncer dans la charte.

---
