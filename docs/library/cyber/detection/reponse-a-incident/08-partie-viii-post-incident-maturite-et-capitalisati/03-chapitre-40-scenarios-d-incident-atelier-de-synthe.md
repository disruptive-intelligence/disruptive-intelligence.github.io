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

*Ce chapitre est conçu comme un atelier de synthèse — une mise en pratique transversale de toute la méthodologie IR enseignée dans le cours. Chaque scénario applique le processus complet : détection → qualification → investigation → confinement → éradication → reprise → RETEX. L'objectif n'est pas d'ajouter de la matière théorique nouvelle, mais de démontrer la polyvalence de la méthode sur des types d'incidents aux dynamiques distinctes.*

Chaque scénario se lit de la même façon : la situation, l'enquête, les gestes, et la leçon à en retenir.

---

## 40.1 Scénario 1 — Ransomware avec double extorsion (synthèse BLACKTIDE)

**La situation.** Vendredi, 22 h 17 : un outil d'administration à distance s'exécute sur un contrôleur de domaine, les défenses sont coupées par stratégie de groupe, et les serveurs de fichiers commencent à chiffrer. C'est le fil rouge du cours, repris ici comme un cas d'étude autonome, avec les décisions clés à chaque étape.

Les arbitrages propres au ransomware y sont tous réunis. Le **moment du confinement**, d'abord, qui est une course contre le chiffrement. La **double extorsion** ensuite : l'exfiltration est irréversible, et payer ne la « dé-fait » pas. La **décision sur la rançon**, qui dépend de quelques critères simples (sauvegardes disponibles ? survie de l'entreprise en jeu ? données irremplaçables ? opérateur sanctionné ?). Et enfin la **reconstruction sans paiement**, par cercles de confiance et depuis les bandes.

| Moment | Décision | Ce qui la rend bonne ou mauvaise |
|---|---|---|
| Première heure | Isoler ou observer ? | Un chiffrement en cours ne s'observe pas |
| Nuit | Couper 3 sites ou 15 ? | Le périmètre connu, avec une date de révision |
| Matin | Redémarrer lundi ? | Impossible tant que l'annuaire appartient à l'attaquant |
| Jour 1 | Payer ? | Sauvegardes hors ligne intactes : non |
| Jour 5 | Évincer | Porte fermée, persistances connues, contrôleur pivot prêt |
| Jour 11 | Données publiées | Personnes prévenues, secrets exposés changés |

**La leçon.** Trois alertes isolées ont été classées sans suite en cinq semaines. Chacune, prise seule, était défendable. Le vrai gain est là, bien plus que dans la vitesse de la dernière nuit : relier les petites alertes avant qu'elles ne deviennent une grande.

## 40.2 Scénario 2 — Compromission de messagerie (BEC)

**La situation.** La directrice financière d'une ETI française reçoit de son directeur général une demande de virement urgent de 2,3 M€ vers un compte à Hong Kong. L'e-mail provient du **vrai** compte Microsoft 365 du directeur, compromis trois jours plus tôt.

**L'enquête.** Les journaux d'audit unifiés racontent l'histoire. Trois jours avant, une connexion réussie depuis un hébergeur étranger suit la visite d'une page de connexion imitée. Il n'y avait pas de MFA : le directeur l'avait refusée pour « raisons de praticité ». Une règle de messagerie, créée juste après, range les réponses de la banque dans un dossier que personne n'ouvre. L'attaquant a ainsi pu lire les échanges, comprendre comment se font les virements et imiter le ton habituel. Douze e-mails frauduleux sont partis vers des partenaires bancaires.

**Les gestes, dans l'ordre :**

1. **appeler la banque** pour bloquer ou rappeler le virement ;
2. désactiver le compte, révoquer les sessions ;
3. exporter puis supprimer la règle ;
4. chercher la même page de connexion chez les autres salariés ;
5. prévenir les douze destinataires, par téléphone ;
6. déposer plainte.

L'ordre surprend les équipes techniques, qui commencent volontiers par le compte. Mais une session se révoque aussi bien dans une heure, alors qu'un virement international ne se rappelle plus.

**La leçon.** Le virement a été arrêté par une règle qui n'a rien d'informatique : au-delà de 500 000 €, la banque rappelle la personne sur un numéro déjà connu. Quant à la MFA, elle s'applique à tout le monde, sans exception, y compris à la direction, qui est précisément la cible.

## 40.3 Scénario 3 — Exfiltration de données / espionnage

**La situation.** Une entreprise de biotechnologie française est alertée par un partenaire : des données de R&D confidentielles circulent sur un forum underground.

**L'enquête.** Elle révèle un dwell time de 8 mois. Un implant a été installé par une clé USB trouvée sur le parking, une ruse vieille comme l'USB et toujours efficace. L'attaquant a exfiltré lentement, quelques centaines de mégaoctets par semaine, en cachant les données dans des requêtes DNS vers un domaine rare, en dessous de tous les seuils d'alerte. L'annuaire n'est pas compromis : l'attaquant est resté avec des droits d'utilisateur standard sur un poste de recherche, parce qu'il n'avait pas besoin de plus. Tout ce qu'il voulait se trouvait déjà là.

**Les gestes.** La discrétion prime. On collecte la mémoire et le disque du poste, on cherche le même domaine dans tout le parc, puis on coupe **en une fois** le domaine, le poste et le compte. Si le contexte évoque une puissance étrangère, on prévient l'ANSSI ou la DGSI avant d'agir, car elles peuvent avoir une raison de demander quelques jours.

**La leçon.** Aucun seuil de volume n'a jamais été dépassé, et c'était voulu. Seules la **rareté** du domaine et la **longueur** des requêtes DNS trahissaient la fuite, ce qu'une sonde réseau ou une simple analyse des journaux DNS aurait montré. De même, un accès massif aux fichiers de recherche depuis un seul poste pendant 8 mois aurait pu être signalé par des règles de prévention des fuites.

## 40.4 Scénario 4 — Compromission supply chain

**La situation.** L'éditeur d'un logiciel de supervision industrielle a publié une mise à jour contenant un implant malveillant, à la manière de l'affaire SolarWinds. L'implant est découvert 3 semaines plus tard, quand un CERT sectoriel publie un avis. Environ 200 clients sont potentiellement touchés.

**L'enquête.** Chaque organisation cliente doit mener la sienne, et répondre à quatre questions dans l'ordre :

1. Avons-nous ce logiciel, et où ? (l'inventaire répond en minutes, ou en jours)
2. La version piégée a-t-elle été installée ?
3. L'implant a-t-il parlé à l'extérieur ? (DNS, proxy, pare-feu)
4. Si oui, qu'a fait l'attaquant ensuite ?

La première devrait être la plus simple. C'est elle qui prend le plus de temps quand l'inventaire n'est pas tenu.

**Les gestes.** On isole les serveurs concernés, même sans preuve d'activité, on conserve leur image, on change les secrets qu'ils détenaient, et on attend une version **confirmée saine** avant de réinstaller. Le périmètre est vaste et la coordination avec l'éditeur est critique, mais il découvre souvent les faits en même temps que ses clients : il ne faut pas suspendre ses propres mesures à ses réponses.

**La leçon.** « Installé mais dormant » n'est pas « sans danger ». Le compte de service d'un tel logiciel a souvent des droits partout, et personne ne s'en souvenait avant ce jour-là.

## 40.5 Scénario 5 — Insider threat

**La situation.** Un ingénieur R&D annonce sa démission pour rejoindre un concurrent. Après son départ, un contrôle révèle 50 Go de documentation technique copiés sur une clé USB dans les 2 semaines précédentes, et l'envoi de 15 Go vers un compte Google Drive personnel depuis le réseau de l'entreprise.

**L'enquête.** L'analyse du poste, des journaux de prévention des fuites et du proxy confirme les transferts. Mais elle ne ressemble pas aux quatre précédentes. Les accès étaient **légitimes** : il n'y a ni intrusion, ni mouvement latéral, seulement un usage anormal d'un droit normal. La différence entre un dossier emporté par habitude et un vol organisé ne se lit pas dans une ligne de journal ; elle tient aux dates, à la nature des fichiers et à ce que la personne avait à faire cette semaine-là.

**Les gestes.** L'enquête est autant RH et juridique que technique. Ce sont donc les **RH et le juridique** qui pilotent, et la technique fournit les preuves. Elle doit rester proportionnée, respecter le règlement intérieur, la charte informatique et la vie privée, faute de quoi ses résultats peuvent être écartés. Le poste rendu est **mis sous scellé** au lieu d'être réattribué à la personne suivante, ce qui arrive souvent dans la semaine. Le nombre de personnes informées reste minimal : une rumeur de couloir peut détruire la réputation de quelqu'un dont on n'a encore rien prouvé.

**Les fondements possibles**, à valider par un avocat : secret des affaires (article L. 151-1 du Code de commerce), secret de fabrication (L. 1227-1 du Code du travail), abus de confiance (314-1 du Code pénal).

**La leçon.** Geler le poste d'une personne qui part vers un concurrent est une mesure simple, à prévoir avec les RH et à annoncer dans la charte.

---
