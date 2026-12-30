---
title: 'Chapitre 36 — Cas complet : évaluation de menace sectorielle pour un board'
source: Cyber/01 CTI & renseignement/Menace cyber/CTI — les fondamentaux.md
note: CTI — les fondamentaux
up:
- - CTI — les fondamentaux
  - ../index.md
- - Partie VIII — Études de cas et synthèse
  - index.md
---

*Le groupe hospitalier, l'analyste et les montants du budget sont inventés. Les chiffres du secteur sont sourcés.*

**Contexte :** Le RSSI d'un groupe hospitalier français (3 établissements, 5 000 employés, données de santé de 2 millions de patients) demande à Sentinelle Cyber un rapport stratégique sur la menace cyber pour le secteur santé, à présenter au conseil d'administration.

**L'analyste**, **Sofia Leclerc** (CTI senior, spécialisation sectorielle santé), dispose de 3 semaines pour produire un rapport de 10 pages maximum, sans jargon technique, lisible par des administrateurs non experts en cybersécurité.

**Phase collecte (semaine 1) :** Sofia compile les rapports sectoriels, en commençant par l'observatoire du CERT Santé, puis les publications de l'ENISA et du Health-ISAC. Elle relit les attaques françaises bien documentées, comme celles du centre hospitalier de Corbeil-Essonnes en 2022 et de l'hôpital de Cannes en 2024. Elle consulte ses flux commerciaux pour repérer les ventes d'accès visant des établissements de santé européens. Elle analyse les vulnérabilités des technologies utilisées par le client (systèmes HIS, PACS, équipements biomédicaux connectés).

**Phase analyse (semaine 2) :** Le premier réflexe serait d'écrire « le rançongiciel, encore et toujours ». Les données obligent Sofia à nuancer. En 2025, 764 incidents ont été déclarés au CERT Santé, contre 749 en 2024. Ceux qui sont liés à un rançongiciel ont reculé de 30 %, à 28 attaques, tandis que les comptes compromis et les accès illégitimes prennent de l'importance.[^sante] Elle retient donc trois menaces.

*La première est l'arrêt des soins.* Le rançongiciel devient moins fréquent et reste le plus grave : des urgences détournées, des dossiers inaccessibles, des semaines de papier. Sa probabilité baisse, son impact non.

*La deuxième est le compte compromis.* C'est la plus fréquente. Un mot de passe volé ouvre la messagerie, un logiciel en ligne ou l'accès à distance d'un prestataire, et conduit à une fuite de données de santé ou à une fraude au virement. Elle fait moins de bruit et mérite probablement le premier euro dépensé.

*La troisième est l'espionnage de la recherche.* Des groupes liés à la Russie et à la Chine ont visé des laboratoires pendant la pandémie. Le risque dépend entièrement du client : a-t-il des essais cliniques ou des partenariats industriels ? S'il n'en a pas, cette menace sort de la première page.

**Phase production (semaine 3) :** Le rapport est structuré pour le board. Page 1 : résumé exécutif (« Les attaques qui bloquent un hôpital sont devenues plus rares en France, mais une seule suffirait à arrêter nos soins pendant des jours. Le risque quotidien vient des comptes volés. Trois mesures réduisent les deux à la fois »). Pages 2-4 : les 3 menaces avec leur impact business (pas technique — « arrêt des soins pendant X jours », « notification de X millions de patients au titre du RGPD », « amende CNIL potentielle de X M€ »). Pages 5-7 : l'exposition du groupe (technologies vulnérables, surface d'attaque, comparaison avec les pairs du secteur). Pages 8-9 : les recommandations priorisées (avec coût estimé et calendrier). Page 10 : glossaire minimal (5 termes essentiels définis pour le board).

Le rapport est présenté au conseil d'administration par le RSSI, avec Sofia en support pour les questions. Le board approuve un budget de sécurité supplémentaire de 800 K€ sur 18 mois.

**La question qui fait trébucher.** Un administrateur demande : « Pourquoi investir, si les rançongiciels reculent ? » Sofia l'avait préparée. « Parce que ce recul tient en partie aux protections installées ces dernières années, et que nous n'en avons installé que la moitié. Et parce que les comptes volés, eux, progressent. » Elle ajoute ce qu'elle ignore : les déclarations ne reflètent que les incidents détectés et signalés. Une donnée qui complique le message, annoncée par l'analyste, renforce sa crédibilité. La même donnée, découverte par l'auditoire, la détruit.

**Trois tentations écartées en route.** Un article affirmait qu'un dossier médical vaut des dizaines de fois le prix d'une carte bancaire. Sofia a cherché l'origine du chiffre, ne l'a pas trouvée et l'a retiré. Un éditeur proposait un « coût moyen par incident » en millions d'euros, calculé sur des entreprises américaines ; elle l'a remplacé par une estimation maison du coût d'une journée d'arrêt, établie avec le directeur financier. Enfin, elle voulait montrer une carte mondiale des attaques, très belle et sans aucun rapport avec la décision à prendre. La carte est restée dans ses dossiers.

[^sante]: Caducee.net, [cybersécurité en santé 2025](https://www.caducee.net/actualite-medicale/16900/cybersecurite-en-sante-2025-les-rancongiciels-reculent-les-comptes-compromis-progressent.html), d'après l'observatoire du CERT Santé ; [rapport complet](https://esante.gouv.fr/sites/default/files/media/document/ANS_CERTSante_Rapport_Public_Observatoire_Signalements_ISSIS_2025_VF_1.pdf).

---
