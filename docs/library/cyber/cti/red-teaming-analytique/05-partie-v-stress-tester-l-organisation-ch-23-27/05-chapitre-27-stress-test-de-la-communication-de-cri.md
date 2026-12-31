---
title: Chapitre 27 — Stress-test de la communication de crise et du dispositif réglementaire
source: Cyber/01 CTI & renseignement/Méthodes d'analyse/Red teaming analytique.md
note: Red teaming analytique
up:
- - Red teaming analytique
  - ../index.md
- - Partie V — Stress-tester l'organisation (ch.23-27)
  - index.md
---

## Synopsis

Stress-test des dimensions souvent parents pauvres de la préparation — et pourtant les plus visibles (et les plus destructrices) en cas de défaillance.

**La communication de crise cyber :** parties prenantes (employés, clients, partenaires, régulateurs, médias, actionnaires), messages (que dit-on, que ne dit-on pas), timing (trop tôt = incomplet, trop tard = dissimulation), porte-parole (qui, avec quel mandat, avec quelle préparation).

**Les obligations réglementaires :** ANSSI (OIV, OSE, NIS 2), CNIL (RGPD — 72h), notification sectorielle (DORA pour la finance, réglementation nucléaire pour l'énergie), notification contractuelle (clients, partenaires). Stress-test : les responsables savent-ils quelles notifications sont obligatoires ? Connaissent-ils les délais ? Ont-ils les templates ? Les contacts ?

**Le scénario de stress communicationnel :** la fuite médiatique avant la communication officielle, l'instrumentalisation par l'adversaire (le groupe ransomware tweete, contacte les clients, publie sur le leak site), la crise réputationnelle qui survit à l'incident technique.

## Écrire le message avant d'en avoir besoin

Installez les participants devant une page blanche et donnez-leur vingt minutes pour rédiger le premier communiqué. L'exercice est cruel et très efficace. Le juriste supprime les verbes, le technicien ajoute des sigles, la direction veut rassurer. À la dix-neuvième minute, il reste une phrase qui ne dit rien.

Un premier message acceptable contient cinq éléments : ce qui est constaté, ce que l'on a fait, ce que l'on ignore, ce que le destinataire doit faire et l'heure de la prochaine information. Il évite trois formules. « Aucune donnée n'a été volée » est presque toujours prématuré ; « aucune preuve de vol à ce stade » est plus exact, à condition d'avoir réellement cherché. « Attaque très sophistiquée » sera contredit si un ancien mot de passe est en cause. « La sécurité est notre priorité » ne renseigne personne.

## Les horloges réglementaires

Les délais ne démarrent pas tous au même instant et ne s'adressent pas aux mêmes autorités. Le RGPD prévoit une notification dans les 72 heures après la prise de connaissance d'une violation, sauf si un risque pour les personnes est improbable. La directive NIS 2, transposée en France par la loi du 23 décembre 2026,[^c9-loi] organise pour les incidents importants une alerte précoce sous 24 heures, une notification sous 72 heures et un rapport final. Le secteur financier suit les règles de DORA. Les contrats ajoutent souvent leurs propres délais, parfois plus courts.

Construisez un tableau avec les colonnes « événement déclencheur », « délai », « destinataire », « responsable » et « suppléant ». Lors du stress-test, annoncez un incident un samedi à 22 heures et demandez l'heure exacte de chaque échéance. Les participants discutent presque toujours du moment où le délai commence. C'est précisément la discussion qu'il faut avoir maintenant, avec un juriste, et consigner.

## Quand l'adversaire parle à votre place

Les groupes criminels possèdent un site, des contacts avec la presse et des messages préparés. Ils peuvent écrire à vos clients avant vous. Ne leur répondez pas publiquement point par point. Préparez plutôt les salariés qui reçoivent les appels : une page de réponses simples, un numéro pour les questions difficiles, et l'autorisation de dire « je ne sais pas encore, je vous rappelle ».

Testez enfin une situation que l'on oublie. La réclamation publiée par les attaquants est fausse ou concerne une ancienne fuite. Comment le démontrez-vous sans paraître dans le déni ? Qui peut comparer rapidement un échantillon avec vos données ? L'absence de réponse à cette question coûte parfois aussi cher qu'un vol réel.

> **🪞 MIRRORGATE — Épisode 27 :** Stress-test du dispositif com. Aucun Q&A préparé pour scénario cyber, aucun porte-parole identifié, aucun template de communiqué, le responsable com « n'a jamais géré de crise cyber ». Diane : « Dans un incident réel, vous aurez 2 à 6 heures entre la fuite publique et le moment où vous devez parler. Si vous n'êtes pas prêts, ce sont les autres qui parleront de vous. »

[^c9-loi]: [Loi n° 2026-1234 du 23 décembre 2026](https://www.senat.fr/dossier-legislatif/pjl24-033.html) relative à la résilience des infrastructures critiques et au renforcement de la cybersécurité, JO du 24 décembre 2026 (dossier du Sénat).

---
