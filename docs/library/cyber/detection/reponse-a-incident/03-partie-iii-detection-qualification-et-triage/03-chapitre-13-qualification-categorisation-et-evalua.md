---
title: Chapitre 13 — Qualification, catégorisation et évaluation de gravité
source: Cyber/06 Détection & réponse/Réponse à incident/Réponse à incident.md
note: Réponse à incident
up:
- - Réponse à incident
  - ../index.md
- - Partie III — Détection, qualification et triage
  - index.md
---

## 13.1 Catégorisation de l'incident

La catégorisation identifie le type d'incident pour orienter vers le playbook approprié et conditionner les obligations réglementaires. La question n'est pas « qu'est-ce qui s'est passé techniquement ? » (ça, c'est l'investigation) mais « quel type de problème avons-nous ? » (ransomware, espionnage, compromission de compte, etc.).

Chaque catégorie amène avec elle une question urgente, à poser avant même d'avoir compris la technique. Pour une fraude au virement, c'est la banque, à prévenir dans l'heure. Pour un vol de données, c'est la présence de données personnelles, qui fait courir le délai de la CNIL.

| Catégorie | Procédure à ouvrir | À vérifier tout de suite |
|---|---|---|
| Rançongiciel | Chapitre 47 | Plainte dans les 72 h si l'on veut être assuré ; données personnelles ? |
| Compte détourné, fraude au virement | Chapitre 48 | Banque à prévenir dans l'heure |
| Annuaire compromis | Chapitre 49 | Entité régulée : ANSSI ? |
| Équipement de bordure | Chapitre 50 | Secrets et données passés par l'équipement ? |
| Vol de données | Chapitre 51 | CNIL sous 72 h, personnes à informer ? |
| Serveur web | Chapitre 52 | Données des clients accessibles ? |

Dans le cas de BLACKTIDE, la catégorisation initiale est « compromission de serveur critique avec mouvement latéral ». Elle évoluera vers « ransomware avec double extorsion et exfiltration massive » au fur et à mesure de l'investigation.

## 13.2 Évaluation de la gravité

La gravité s'évalue sur une grille multicritères. La **gravité technique** mesure le nombre de systèmes touchés, le niveau de privilèges compromis, et la propagation (en cours vs achevée). La **gravité métier** mesure l'impact sur la production, la facturation, la logistique, et les clients. La **sensibilité des données** qualifie les données potentiellement exposées (données personnelles, propriété intellectuelle, secret industriel, secret défense). La **criticité des systèmes** identifie les systèmes touchés (Active Directory, systèmes de paiement, systèmes OT, serveurs de production). Le **potentiel de propagation** évalue si l'attaquant est toujours actif et si la compromission peut s'étendre. L'**impact réglementaire** identifie les notifications obligatoires et les sanctions potentielles.

Ces critères ne se moyennent pas. On retient **le plus grave** : un seul compte touché sur 12 000 reste un incident critique si ce compte administre l'annuaire. La question la plus rentable du triage est donc souvent la plus simple, « à qui est ce compte ? ».

La grille de gravité complète avec les critères détaillés pour chaque niveau (P1 à P4) est en Annexe G.

Quatre exemples montrent comment le niveau se décide :

| Situation | Ce qui décide | Niveau |
|---|---|---|
| Publicité indésirable bloquée sur un poste | Rien n'a été exécuté | P4 |
| Compte de messagerie d'une assistante utilisé depuis l'étranger, un seul e-mail lu | Compte confirmé, étendue limitée | P3 |
| Même cas, mais le compte est celui de la personne qui administre Microsoft 365 | **Privilèges** : tout le tenant est exposé | P1 |
| Serveur web compromis, relié à la base des clients | **Données** personnelles accessibles | P2, puis P1 si le vol est confirmé |

Le deuxième et le troisième cas partent exactement de la même alerte. Rien dans l'outil de détection ne les distingue ; seule la connaissance de l'organisation le permet.

## 13.3 Évaluation dynamique

La gravité n'est pas figée — elle doit être réévaluée à chaque nouvelle découverte. Un incident initialement classé P3 peut basculer P1 quand l'investigation révèle que le malware « isolé » était en fait un infostealer actif depuis des semaines, alimentant la compromission de l'AD. La réévaluation régulière est une discipline essentielle : à chaque SitRep (toutes les 4-6 heures en phase aiguë), la gravité est recalculée et les décisions ajustées.

Chaque changement de niveau se note, avec son heure et sa raison. Il faut aussi savoir **redescendre**. Une gravité maintenue trop haut par prudence épuise l'équipe, mobilise des gens qui n'ont plus rien à faire, et la fois suivante plus personne ne se presse.

## 13.4 Fil rouge — BLACKTIDE : réévaluation en cascade

> **🔍 BLACKTIDE — Épisode 13**
>
> La gravité est réévaluée 4 fois en 8 heures.
> - 22h30 : **P2** — alerte EDR sur un DC, compromission de serveur probable.
> - 01h00 : **P1** — 3 DC touchés, ransomware en cours de déploiement, compromission majeure confirmée.
> - 06h00 : **P1 / Crise** — exfiltration de 380 Go confirmée, 3 sites impactés dont un OIV, données RH de 8 000 personnes exposées.
> - 10h00 : **Crise confirmée** — publication sur le canal Telegram de PhantomCrypt avec compte à rebours de 10 jours, presse spécialisée informée par la revendication.

---
