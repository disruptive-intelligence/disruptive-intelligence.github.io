---
title: Chapitre 38 — Externaliser la sécurité sans perdre la main
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/Gouvernance, risques et conformité (GRC).md
note: Gouvernance, risques et conformité (GRC)
up:
- - Gouvernance, risques et conformité (GRC)
  - ../index.md
- - Partie VIII — Les chantiers de la deuxième année
  - index.md
---

## 38.1 Ce que l'on achète vraiment

Le chapitre 28 a comparé les modèles d'organisation, et le chapitre 26 la façon d'évaluer un fournisseur. Il reste un cas particulier : le prestataire à qui l'on confie **la sécurité elle-même**. Trois familles se rencontrent souvent.

- **L'infogérance** confie l'exploitation quotidienne des serveurs, des postes ou du réseau à un tiers. Ce n'est pas un service de sécurité, mais le prestataire détient les comptes d'administration. Sa compromission vaut celle du client.
- **La détection externalisée** existe sous deux formes. Un **MSSP** (*managed security service provider*) exploite des équipements et surveille des alertes. Un service **MDR** (*managed detection and response*) y ajoute l'enquête et la réaction, comme l'isolement d'un poste. La différence entre les deux tient au contrat, pas au sigle.
- **Le RSSI à temps partagé** apporte une expérience que l'organisation ne pourrait pas embaucher, pour quelques jours par mois.

## 38.2 Quand la surveillance ne suit pas : l'affaire Capita

Capita est un grand prestataire britannique à qui des centaines d'organisations confient des services, dont la gestion de retraites. En mars 2023, un salarié télécharge un fichier malveillant. Une alerte de priorité élevée est créée juste après. Le poste n'est isolé que 58 heures plus tard, alors que l'objectif interne était d'une heure. Entre-temps, l'attaquant a obtenu des droits d'administration. Les données de 6,6 millions de personnes sont volées, et 325 organisations clientes sont touchées[^c38-capita].

L'autorité britannique de protection des données a infligé 14 millions de livres d'amende en octobre 2025. Sa décision détaille les causes, et elles relèvent toutes de la gouvernance. Un seul analyste était en poste pour tout le groupe. Les objectifs de délai étaient manqués depuis des mois : moins de 30 % des alertes de ce niveau traitées à temps, contre 95 % attendus. Trois tests d'intrusion avaient signalé, dès août 2022, la faiblesse qui a permis de s'étendre dans le réseau.

Un client de Capita pouvait-il le savoir ? Oui, à condition d'avoir demandé les bons chiffres. La part des alertes traitées dans les délais, le nombre de personnes en poste la nuit et la suite donnée aux tests d'intrusion sont trois informations qu'un contrat peut rendre obligatoires.

## 38.3 Le contrat d'un service de détection

Quelques clauses changent tout dans ce type de contrat. Chacune répond à un malentendu classique.

| Point à fixer | Le malentendu qu'il évite |
|---|---|
| Liste des sources surveillées, avec mesure de ce qui arrive réellement | Le serveur attaqué n'envoyait rien depuis trois mois |
| Délai de **prise en charge par une personne**, distinct de l'accusé de réception automatique | Un ticket créé en une minute et lu le lendemain |
| Ce que le prestataire peut faire seul : isoler un poste, bloquer un compte | Il appelle à 3 heures du matin et personne ne répond |
| Joignabilité du client, avec une personne habilitée à décider | Le service est permanent d'un côté seulement |
| Propriété des règles de détection et des journaux | Un changement de prestataire fait repartir de zéro |
| Sécurité de ses propres accès : MFA, postes dédiés, journaux remis au client | L'outil de défense devient la porte d'entrée |
| Test annuel par une attaque simulée, non annoncée à l'équipe | On découvre la qualité du service le jour du vrai incident |

L'ANSSI qualifie des prestataires de détection (**PDIS**), de réponse (**PRIS**), d'audit (**PASSI**) et d'accompagnement (**PACS**). Recourir à un prestataire qualifié permet de s'en prévaloir lors d'un contrôle au titre de NIS 2, sur le périmètre de la prestation (Ch.11). Les qualifications se vérifient sur la liste officielle, à la date du contrat.

## 38.4 Ce qui ne s'externalise pas

Certaines fonctions doivent rester à l'intérieur, même dans une structure de quarante personnes : décider d'accepter un risque, arrêter un service, prévenir une autorité ou des clients, choisir et juger le prestataire. Il faut pour cela au moins un responsable qui comprend le sujet, avec du temps inscrit dans sa fiche de poste.

Le signe d'une perte de maîtrise est simple à reconnaître. On pose trois questions aux équipes internes : quels sont nos comptes d'administration, où sont nos sauvegardes, qui peut couper l'accès du prestataire ce soir ? Si la réponse est chaque fois « il faut lui demander », la dépendance est devenue un risque, qui a sa place au registre.

## 38.5 Réussir la reprise

Les contrats se terminent, parfois mal. Une clause de **réversibilité** précise ce qui est remis et sous quelle forme : schémas, mots de passe, règles de détection, historique des incidents, liste des accès. On la teste une fois pendant la vie du contrat, par exemple en demandant la documentation d'un serveur et en la faisant utiliser par une autre équipe. À la fin, on renouvelle tous les secrets que le prestataire a connus et l'on vérifie, dans les journaux, que ses connexions ont bien cessé.

[^c38-capita]: Information Commissioner's Office, [Capita fined £14m for data breach affecting over 6m people](https://ico.org.uk/about-the-ico/media-centre/news-and-blogs/2025/10/capita-fined-14m-for-data-breach-affecting-over-6m-people), 15 octobre 2025 ; The Register, [Capita fined £14M after 58-hour delay](https://www.theregister.com/2025/10/15/ico_fines_capita_14m/) ; Clifford Chance, [analyse de la décision](https://www.cliffordchance.com/insights/resources/blogs/talking-tech/en/articles/2025/10/ico-fines-capita-for-uk-gdpr-infringements-following-march-2023-.html).

---
