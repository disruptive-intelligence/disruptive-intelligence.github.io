---
title: PARTIE VII — Cas de synthèse
source: Cyber/01 CTI & renseignement/Menace cyber/Panorama de la cybermenace — état de l'art.md
note: Panorama de la cybermenace — état de l'art
up:
- - Panorama de la cybermenace — état de l'art
  - index.md
---

## Chapitre 27 — Cas de synthèse n°1 : la convergence étatique-criminel

**Contexte** : En février 2025, un groupe pharmaceutique européen détecte un ransomware (NailaoLocker) sur le réseau de sa filiale en Asie du Sud-Est (le groupe et les détails de l'enquête sont inventés). L'investigation forensique révèle la présence simultanée de backdoors ShadowPad et PlugX — outils historiquement associés à l'espionnage chinois. Le cas est basé sur des incidents réels documentés par Orange CyberDefense, Fortinet et Trendmicro en 2025, ainsi que par l'ANSSI.

**Chaîne d'attaque** : Exploitation d'une vulnérabilité dans un VPN Fortinet non patché (CVE connue, patch disponible depuis 3 mois) → déploiement de ShadowPad comme backdoor persistante → reconnaissance réseau et exfiltration de données R&D pendant 6 semaines → déploiement de NailaoLocker comme couverture/monétisation. L'exfiltration de données précède le ransomware — le ransomware sert de diversion.

**Analyse d'attribution** : L'attribution est complexe. ShadowPad est historiquement associé aux acteurs chinois, mais l'outil a été utilisé par au moins cinq groupes distincts. PlugX est encore plus répandu. NailaoLocker est un ransomware relativement peu sophistiqué. Trois hypothèses sont considérées :

- Hypothèse A (confiance modérée) : un acteur étatique chinois a conduit l'espionnage et déployé le ransomware comme couverture.
- Hypothèse B (confiance basse) : un affilié ransomware indépendant a acheté un accès déjà compromis par un acteur étatique (scénario « victimes multiples du même accès »).
- Hypothèse C (confiance basse) : un acteur hybride combine espionnage et cybercriminalité (modèle APT41).

**Leçons** : la convergence étatique-criminel rend l'attribution plus complexe et exige que la réponse traite simultanément les deux dimensions (remédiation ransomware + investigation espionnage). La présence d'outils d'espionnage change le calcul : le risque n'est plus « seulement » financier mais stratégique.

**Discussion : comment départager les hypothèses ?** Cherchez d'abord la continuité. Si le même compte, le même serveur de commande et les mêmes heures de travail apparaissent avant et après la pause de six semaines, l'hypothèse d'un acteur unique se renforce. Si le chiffrement arrive depuis une nouvelle adresse, avec un autre compte et d'autres outils, un second occupant devient plus vraisemblable. Regardez aussi la rançon : une adresse de paiement utilisée dans d'autres affaires criminelles pèse en faveur d'un affilié ordinaire.

**La décision n'attend pas la réponse.** Dans les trois hypothèses, les données de recherche ont probablement quitté l'entreprise, la porte VPN doit être fermée et chaque serveur examiné. On prévient les partenaires de recherche. Ce qui change avec l'attribution concerne la suite : la durée de la surveillance, le dialogue avec les autorités et la protection des futurs brevets.

---


## Chapitre 28 — Cas de synthèse n°2 : supply chain attack multi-niveaux

**Contexte** : Basé sur les cas réels traités par l'ANSSI en 2025. Un prestataire de services IT (infogérance, hébergement, gestion de projets) servant plusieurs entités françaises est compromis. L'attaquant utilise les interconnexions existantes et les authentifiants volés pour se latéraliser sur les systèmes de plusieurs clients.

**Chaîne d'attaque** : Spearphishing ciblant un administrateur du prestataire → vol de credentials d'administration → accès au système de gestion centralisé → identification des connexions vers les clients → utilisation des authentifiants partagés pour accéder aux SI clients → actions différenciées selon les clients : exfiltration de données pour certains, déploiement de ransomware pour d'autres.

**Complexités** : La coordination de la réponse implique le prestataire (victime initiale), les clients (victimes secondaires), l'ANSSI (coordination), et les CERT respectifs. Chaque organisation a ses propres processus, ses propres contraintes et ses propres intérêts (le prestataire ne souhaite pas exposer l'étendue de la compromission à ses clients). La gestion des notifications NIS2 est complexe : qui notifie quoi, à qui, dans quel délai ?

**Leçons** : la sécurité de la supply chain ne peut pas être gérée par des clauses contractuelles seules. Elle exige : un audit régulier des postures de sécurité des prestataires critiques, une segmentation stricte des interconnexions, un monitoring des accès partagés, et un plan de réponse à incident incluant les scénarios supply chain.

**La première heure, vue du client.** Le téléphone sonne : « Nous avons un incident, nous vous tiendrons au courant. » Que faites-vous ? Vous n'attendez pas. Vous coupez la liaison avec le prestataire, vous désactivez ses comptes, vous conservez les journaux des trente derniers jours et vous cherchez ses connexions récentes. Vous le rappelez ensuite avec des questions précises : quels comptes, depuis quand, quels outils ? Une coupure de deux heures pour rien se pardonne. Une coupure décidée le lendemain peut arriver trop tard.

**Un point de friction à prévoir au contrat.** Le prestataire est conseillé par ses avocats, qui l'invitent à en dire le moins possible. Le client a besoin de tout savoir. Écrivez à l'avance ce qui doit être communiqué, même sans certitude : la date de début estimée, les comptes utilisés, les clients potentiellement atteints. Cette clause se négocie bien un jour de signature, et très mal un jour de crise.

---


## Chapitre 29 — Cas de synthèse n°3

incident multi-vecteurs sur une entité NIS2

**Contexte** : Un groupe industriel européen classé entité essentielle NIS2 fait face simultanément à :

1. Une campagne de spearphishing augmenté IA ciblant les cadres dirigeants (deepfake vocal + email coordonné)
2. Une revendication DDoS hacktiviste sur les portails web publics (NoName057(16))
3. Des signaux faibles d'un APT étatique sur un serveur Exchange interne (beaconing suspect)
4. Une campagne de désinformation sur les réseaux sociaux visant à discréditer un contrat public

**Exercice** : L'analyste doit trier les quatre événements par priorité, attribuer chacun à une catégorie d'acteur avec un niveau de confiance, déterminer si les événements sont corrélés ou indépendants, recommander les actions immédiates pour chaque événement, gérer la communication de crise (que dire au COMEX, au régulateur, aux médias ?), et rédiger la notification NIS2.

**Points clés** : La simultanéité d'événements hétérogènes est un test de la maturité d'un CERT. La capacité à distinguer le bruit (DDoS hacktiviste) du signal critique (APT étatique) sous la pression de la crise est une compétence fondamentale. La composante d'influence (désinformation) est hors du périmètre technique du CERT mais doit être gérée.

**Éléments de correction.** Le serveur Exchange passe en premier. C'est le seul événement où quelqu'un se trouve peut-être déjà à l'intérieur, et il fait le moins de bruit. Une personne expérimentée s'y consacre, sans être interrompue par le reste.

La fausse voix du dirigeant vient ensuite, parce qu'un virement est irréversible au bout de quelques heures. La réponse prend dix minutes : la comptabilité est prévenue, tout ordre inhabituel se confirme par un rappel. La saturation du site se traite avec l'hébergeur, selon une procédure déjà écrite. La campagne de rumeurs revient à la communication, qui collecte et n'y répond que si elle sort de son cercle initial.

Les quatre événements sont-ils liés ? La saturation et les rumeurs peuvent l'être, si elles apparaissent à la même heure et utilisent les mêmes mots. Relier l'intrusion au reste serait tentant, et rien ne le démontre. À la direction, une phrase suffit : « Quatre événements simultanés, un seul est potentiellement grave, nous le traitons en priorité ; prochain point à 15 heures. » L'erreur type consiste à mobiliser toute l'équipe sur le site web, parce que c'est lui que tout le monde regarde.

---


## Chapitre 30 — Cas de synthèse n°4

production d'un threat landscape sectoriel complet

**Exercice** : Produire un CTL sectoriel professionnel pour le secteur aéronautique/défense/spatial européen, en appliquant l'intégralité de la méthodologie du cours.

**Étapes** :

1. Cadrage : définir le périmètre (sectoriel, géographique, temporel), l'audience (COMEX + SOC + partenaires OTAN), les PIR (4-6 questions structurantes)
2. Plan de collecte : identifier les 10 sources principales, justifier leur sélection, documenter leurs biais
3. Collecte et traitement : sélectionner les données pertinentes dans le corpus du cours, normaliser et enrichir
4. Analyse : identifier les 5 menaces prioritaires, produire les assessments avec LCA et WEP, considérer les alternatives, documenter les inconsistances
5. Rédaction : executive summary (2 pages), rapport technique (10+ pages), langage analytique calibré
6. Recommandations : 5-10 recommandations priorisées P0/P1/P2 avec justification fondée sur le CTL
7. Validation : checklist de validation pré-publication (cohérence, sources, niveaux de confiance, biais documentés)
8. Dissémination : choix du TLP, format, canaux

**Critères d'évaluation** : rigueur méthodologique, qualité des assessments, calibrage de la confiance, pertinence des recommandations, qualité rédactionnelle, exploitabilité opérationnelle.

**Comment relire votre propre travail.** Cherchez la recommandation la plus importante et remontez : quelle menace la justifie ? Quel jugement établit cette menace ? Quelles sources soutiennent ce jugement ? Si la chaîne se rompt, la recommandation vient probablement d'une habitude. Faites ensuite l'inverse avec la menace que vous décrivez le plus longuement : conduit-elle à une action ? Si elle n'en produit aucune, elle vous intéressait plus qu'elle n'intéresse votre lecteur. Raccourcissez-la.

---
