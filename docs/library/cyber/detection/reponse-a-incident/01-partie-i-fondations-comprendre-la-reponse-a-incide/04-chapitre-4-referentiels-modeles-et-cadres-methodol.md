---
title: Chapitre 4 — Référentiels, modèles et cadres méthodologiques
source: Cyber/06 Détection & réponse/Réponse à incident/Réponse à incident.md
note: Réponse à incident
up:
- - Réponse à incident
  - ../index.md
- - 'Partie I — Fondations : comprendre la réponse à incident'
  - index.md
---

## 4.1 NIST SP 800-61 — le cadre de référence international

Le NIST Special Publication 800-61, publié par le National Institute of Standards and Technology américain, est le cadre de référence le plus largement adopté pour structurer la réponse à incident. Il a changé de nature récemment, et il faut connaître les deux versions : l'ancienne parce que tout le monde en parle encore, la nouvelle parce que c'est elle qui est en vigueur.

**La révision 2, de 2012**, intitulée *Computer Security Incident Handling Guide*, était un guide pratique. Elle organisait l'IR en quatre phases, qui restent le vocabulaire le plus répandu, y compris dans ce cours.

La **phase 1 — Preparation** couvre tout ce qui doit être en place avant l'incident : équipe, outils, processus, formation, exercices. Le NIST insiste sur le fait que la qualité de la réponse est directement proportionnelle à la qualité de la préparation — un constat que la Partie II de ce cours développe en 6 chapitres.

La **phase 2 — Detection & Analysis** couvre la détection de l'incident, sa confirmation, sa classification, sa notification aux parties prenantes, et l'analyse initiale. Le NIST distingue les vecteurs d'attaque (email, web, media amovible, attrition, etc.) et fournit des indicateurs de classification.

La **phase 3 — Containment, Eradication & Recovery** regroupe trois activités que d'autres cadres séparent. Le confinement stoppe la progression de l'attaquant. L'éradication supprime les mécanismes de compromission. La récupération restaure les systèmes à un état sûr. Le NIST reconnaît que ces trois activités sont souvent itératives et parallèles.

La **phase 4 — Post-Incident Activity** couvre le retour d'expérience, la capitalisation, et l'amélioration continue.

**La révision 3, d'avril 2025**, a remplacé la précédente[^c4-nist]. Ce n'est plus un guide pratique mais un *profil* du cadre NIST CSF 2.0 : la réponse à incident n'y est plus décrite comme un cycle fermé, mené par une équipe spécialisée, mais comme une partie de la gestion des risques, en continu. Les activités sont réparties entre les six fonctions du cadre. Gouverner, Identifier et Protéger correspondent à la préparation ; Détecter, Répondre et Rétablir correspondent à l'incident lui-même. L'amélioration, enfin, alimente toutes les autres fonctions, et elle se fait pendant l'incident, pas seulement après.

| | Révision 2 (2012, retirée) | Révision 3 (2025, en vigueur) |
|---|---|---|
| **Forme** | Guide pratique de gestion des incidents | Profil du cadre NIST CSF 2.0 |
| **Organisation** | Cycle en quatre phases | Six fonctions |
| **Message** | Une équipe traite des incidents | La réponse fait partie de la gestion des risques, en continu |

**Forces du NIST 800-61 :** structurant, adopté mondialement, applicable à toutes tailles d'organisation. **Limites :** peu de détails techniques opérationnels, et encore moins dans la révision 3 qui renvoie vers d'autres documents ; un contexte américain, sans les obligations réglementaires européennes ; et pas de traitement explicite de la dimension « crise » (la gouvernance exécutive, la communication et la pression médiatique ne sont pas au cœur du document).

## 4.2 SANS PICERL — les 6 phases

Le modèle SANS (Preparation, Identification, Containment, Eradication, Recovery, Lessons Learned) est plus granulaire que le NIST sur la distinction entre Containment, Eradication et Recovery — trois phases que le NIST regroupe. Cette granularité est utile pédagogiquement et opérationnellement : les trois phases mobilisent des compétences, des outils, et des temporalités différentes.

Le modèle SANS est la base des formations SANS les plus reconnues en IR : FOR508 (Advanced Incident Response, Threat Hunting, and Digital Forensics), FOR500 (Windows Forensic Analysis), et FOR578 (Cyber Threat Intelligence). Il est profondément ancré dans la communauté des praticiens.

**Limite principale :** la linéarité implicite du modèle (P→I→C→E→R→L) ne reflète pas la réalité itérative de l'IR. En pratique, on revient constamment en arrière : on identifie de nouveaux systèmes compromis pendant l'éradication (retour à l'identification), on découvre de nouvelles persistances pendant la recovery (retour à l'éradication), et les lessons learned commencent dès les premières heures de l'incident (pas seulement après la clôture).

## 4.3 ISO 27035 — le cadre normatif

La norme ISO 27035 (Information Security Incident Management), en plusieurs parties, fournit un cadre formel pour la gestion des incidents dans un contexte de système de management de la sécurité de l'information (SMSI) conforme à ISO 27001. Elle est plus structurée sur la gouvernance et la documentation que les cadres NIST/SANS, mais moins technique.

ISO 27035 est pertinente pour les organisations certifiées ISO 27001 qui doivent intégrer la gestion des incidents dans leur SMSI, et pour les organisations qui ont besoin d'un cadre normatif reconnu pour justifier leur approche auprès d'auditeurs ou de régulateurs.

## 4.4 Cadre ANSSI, CERT-FR et PRIS

Le cadre français de la réponse à incident s'articule autour de plusieurs composantes.

L'**ANSSI** (Agence nationale de la sécurité des systèmes d'information) est l'autorité nationale en matière de cybersécurité. Elle opère le **CERT-FR**, qui reçoit les déclarations d'incident, publie des avis et des alertes, coordonne la réponse aux incidents d'ampleur nationale et appuie les victimes les plus critiques, administrations et OIV en tête. Il peut déployer des équipes spécialisées, notamment en environnement industriel. Les autres organisations ne sont pas pour autant seules : elles s'appuient sur les CSIRT régionaux ou sectoriels, et sur [17Cyber](https://17cyber.gouv.fr/), le guichet ouvert à toutes les victimes.

Le CERT-FR publie aussi des **fiches réflexes**, courtes et directement utilisables. Elles vont par paires : une fiche pour qualifier la situation, une autre pour l'endiguer. Il faut les imprimer avant d'en avoir besoin, car le jour où l'imprimante et le réseau sont coupés, il est trop tard[^c4-rfx].

| Situation | Qualifier | Endiguer |
|---|---|---|
| Chiffrement ou effacement en cours | [RFX-001](https://cert.cyber.gouv.fr/fiche/CERTFR-2024-RFX-001/) | [RFX-002](https://cert.cyber.gouv.fr/fiche/CERTFR-2024-RFX-002/) |
| Compte de messagerie compromis | [RFX-003](https://cert.cyber.gouv.fr/fiche/CERTFR-2024-RFX-003/) | [RFX-004](https://cert.cyber.gouv.fr/fiche/CERTFR-2024-RFX-004/) |
| Système compromis | [RFX-005](https://cert.cyber.gouv.fr/fiche/CERTFR-2024-RFX-005/) | [RFX-006](https://cert.cyber.gouv.fr/fiche/CERTFR-2024-RFX-006/) |
| Site web défiguré | [RFX-007](https://cert.cyber.gouv.fr/fiche/CERTFR-2024-RFX-007/) | [RFX-008](https://cert.cyber.gouv.fr/fiche/CERTFR-2024-RFX-008/) |
| Équipement de bordure réseau | [2025-RFX-001](https://cert.cyber.gouv.fr/fiche/CERTFR-2025-RFX-001/) | [2025-RFX-002](https://cert.cyber.gouv.fr/fiche/CERTFR-2025-RFX-002/) |
| Tenant Azure (Entra ID, Microsoft 365) | [2025-RFX-003](https://cert.cyber.gouv.fr/fiche/CERTFR-2025-RFX-003/) | [2025-RFX-004](https://cert.cyber.gouv.fr/fiche/CERTFR-2025-RFX-004/) |
| Tiers compromis | [2025-RFX-005](https://cert.cyber.gouv.fr/fiche/CERTFR-2025-RFX-005/) | [2025-RFX-006](https://cert.cyber.gouv.fr/fiche/CERTFR-2025-RFX-006/) |
| Fuite de données | [2025-RFX-007](https://cert.cyber.gouv.fr/fiche/CERTFR-2025-RFX-007/) | [2025-RFX-008](https://cert.cyber.gouv.fr/fiche/CERTFR-2025-RFX-008/) |
| Infostealer | [2026-RFX-001](https://cert.cyber.gouv.fr/fiche/CERTFR-2026-RFX-001/) | [2026-RFX-002](https://cert.cyber.gouv.fr/fiche/CERTFR-2026-RFX-002/) |

Pour la suite des opérations, l'ANSSI a formalisé une **doctrine de remédiation**, dite E3R : endiguement, éviction, éradication, puis reconstruction[^c4-e3r]. L'endiguement limite la liberté de mouvement de l'attaquant, fait gagner du temps et préserve les traces : on coupe Internet, on met les sauvegardes hors d'atteinte. L'éviction recrée un cœur de confiance hors de portée de l'attaquant, par exemple en remplaçant un annuaire compromis par un annuaire sain. L'éradication part de ce cœur pour retirer les accès restants et surveiller les retours, en réinstallant secteur par secteur.

L'ordre compte. Nettoyer des postes un par un alors que l'annuaire est encore entre les mains de l'attaquant ne tient pas : il revient par ce qui est resté compromis, parfois dans l'heure, et souvent mieux préparé.

![Schéma temporel : gestion de crise, investigation et supervision en continu, puis endiguement, éviction, éradication et reconstruction](../../../../assets/reponse-a-incident-e3r-dans-le-temps.webp)

*L'enquête et la supervision durent pendant toute la remédiation, et après. Schéma : [ANSSI, Piloter la remédiation](https://messervices.cyber.gouv.fr/documents-guides/20231218_Volet_operationnel_cyberattaquesetremediation_a5_v1j.pdf), [Licence ouverte 1.0](https://www.etalab.gouv.fr/licence-ouverte-open-licence/), recadré.*

Le référentiel **PRIS** (Prestataires de réponse aux incidents de sécurité) définit les exigences de qualification pour les prestataires d'IR. La version 3.2, publiée en octobre 2025, avait ajouté la gestion de crise d'origine cyber aux quatre activités historiques. La version 3.3, du 15 décembre 2026, en compte désormais six : recherche d'indicateurs de compromission, investigation numérique, analyse de codes malveillants, pilotage et coordination des investigations, gestion de crise d'origine cyber et, dernière venue, pilotage de la remédiation[^c4-pris]. Un prestataire peut n'être qualifié que pour certaines d'entre elles. Avant de signer, il faut donc lire sa décision de qualification et vérifier que ce qu'on attend de lui y figure.

Les **obligations de notification** sont multiples, et elles viennent de changer : la directive NIS 2 est transposée en France par la loi Résilience du 23 décembre 2026. Les délais, les entités concernées et le détail des textes sont réunis au chapitre 9.

L'articulation avec les **services d'enquête** passe par le dépôt de plainte. En pratique, elle se dépose auprès du commissariat ou de la brigade, ou par courrier au procureur de la République, et l'orientation se fait ensuite. Selon l'affaire, elle peut être confiée à l'**OFAC**, l'Office anti-cybercriminalité de la police nationale, qui a succédé à l'OCLCTIC fin 2023 (à ne pas confondre avec l'OFAC américain, qui gère les sanctions financières) ; à l'**Unité nationale cyber** de la gendarmerie, qui a pris la suite du C3N ; à la **BL2C**, la brigade de lutte contre la cybercriminalité de la préfecture de police de Paris ; ou à la section spécialisée du **parquet de Paris**, compétente dans toute la France pour les affaires complexes.

## 4.5 Kill Chain, Diamond Model et ATT&CK comme outils d'investigation

Ces cadres ne sont pas des « modèles IR » au sens de NIST ou SANS — ce sont des outils que l'investigateur utilise pendant la réponse pour structurer ses observations et ses hypothèses.

La **Cyber Kill Chain** (Lockheed Martin) structure le raisonnement sur la progression de l'attaque en 7 étapes (Reconnaissance, Weaponization, Delivery, Exploitation, Installation, Command & Control, Actions on Objectives). Elle est utile pour situer l'attaque dans son cycle de vie : si l'attaquant en est à « Actions on Objectives » (exfiltration, chiffrement), c'est qu'il a traversé toutes les étapes précédentes — et l'investigation doit les reconstituer.

Le **Diamond Model** (adversary, capability, infrastructure, victim) structure le raisonnement sur l'attribution et le contexte. Pour chaque événement de l'intrusion, l'analyste identifie l'adversaire (qui ?), la capacité utilisée (quel outil, quelle technique ?), l'infrastructure employée (quel C2, quel hébergement ?), et la victime ciblée (quel système, quelle donnée ?).

La **matrice MITRE ATT&CK** fournit un vocabulaire commun pour décrire les TTP (Tactics, Techniques, and Procedures) observées pendant l'investigation. Chaque étape du chemin d'attaque est mappée sur les tactiques ATT&CK (Initial Access, Execution, Persistence, etc.), ce qui normalise le rapport, facilite le partage avec la communauté, et oriente la remédiation (pour chaque technique utilisée : quelle détection ou quelle mesure préventive aurait pu la contrer ?).

Depuis 2026, ATT&CK a réorganisé les techniques qui neutralisent les défenses : « désactiver ou modifier des outils » est passé de `T1562.001` à `T1685`[^c4-att]. Les rapports plus anciens gardent l'ancien identifiant.

En clair, chacun aide à poser une question différente :

| Outil | La question qu'il aide à poser |
|---|---|
| **Cyber Kill Chain** | À quelle étape l'avons-nous vu, et où sont les traces des étapes d'avant ? |
| **Diamond Model** | Qui, avec quel outil, depuis quelle infrastructure, contre quelle cible ? |
| **MITRE ATT&CK** | Comment nommer cette technique, quelle détection et quelle mesure lui répondent ? |

## 4.6 Intérêt et limites des modèles

Aucun modèle ne reflète fidèlement la réalité d'un incident majeur. Les phases ne sont pas séquentielles mais itératives et parallèles : on contient pendant qu'on investigue, on investigue pendant qu'on éradique, on découvre de nouveaux problèmes pendant la reconstruction. L'incident avance sur plusieurs fronts simultanément, et les « phases » des modèles sont des repères intellectuels pour structurer la pensée, pas des check-lists rigides à suivre dans l'ordre.

Le danger des modèles est de créer une illusion de contrôle linéaire. L'analyste qui pense « je suis en phase de Containment, donc je ne fais pas d'Eradication » se trompe — si une opportunité d'éradiquer se présente pendant le confinement (par exemple, un mécanisme de persistance trivial à supprimer), il serait absurde de ne pas la saisir sous prétexte que « ce n'est pas la bonne phase ».

Les modèles doivent être connus, intériorisés, puis adaptés au contexte. Ils sont des garde-fous contre l'oubli (« avons-nous pensé aux lessons learned ? ») et des outils de communication (« nous sommes en phase de Containment, voici ce que cela signifie »), pas des carcans.

## 4.7 Fil rouge — BLACKTIDE : le cadre opérationnel

> **🔍 BLACKTIDE — Épisode 4**
>
> L'IRP d'Arvantis, écrit deux ans plus tôt, reprend les 4 phases de l'ancienne version du NIST SP 800-61 et les décline en actions concrètes. Le vocabulaire reste compris de tous ; le passage à la révision 3 est noté pour le RETEX. Le mapping ATT&CK est utilisé comme grille de lecture des TTP observées au fil de l'investigation — chaque technique identifiée est documentée avec son ID ATT&CK dans le journal d'incident.
>
> Le prestataire PRIS sous contrat, CyberForce, utilise son propre cadre méthodologique (basé sur SANS PICERL), compatible avec le cadre interne d'Arvantis. L'articulation a été définie contractuellement : CyberForce apporte l'expertise forensic et l'expérience d'incidents similaires, l'équipe interne apporte la connaissance du SI et du contexte métier. L'IR lead reste Nadia (interne) — le consultant senior de CyberForce est en support, pas en pilotage.
>
> L'ANSSI est notifiée à 08h00 (obligation OIV — site de Fos-sur-Mer). Le CERT-FR accuse réception et propose un appui : déploiement d'une équipe spécialisée OT pour auditer le réseau SCADA de Fos, prévu pour lundi.

[^c4-nist]: NIST, [SP 800-61 Rev. 3](https://csrc.nist.gov/pubs/sp/800/61/r3/final), avril 2025.
[^c4-rfx]: CERT-FR, [Fiches réflexes](https://cert.cyber.gouv.fr/fiche/). Les fiches existent aussi en PDF, sous licence CC BY-NC-SA 4.0.
[^c4-e3r]: ANSSI, [Piloter la remédiation](https://messervices.cyber.gouv.fr/documents-guides/20231218_Volet_operationnel_cyberattaquesetremediation_a5_v1j.pdf), volet opérationnel, décembre 2023.
[^c4-pris]: ANSSI, [Mise à jour du référentiel d'exigences PRIS](https://cyber.gouv.fr/actualites/mise-a-jour-referentiel-pris/), 15 décembre 2026.
[^c4-att]: MITRE ATT&CK, [T1685 — Disable or Modify Tools](https://attack.mitre.org/techniques/T1685/)

---
