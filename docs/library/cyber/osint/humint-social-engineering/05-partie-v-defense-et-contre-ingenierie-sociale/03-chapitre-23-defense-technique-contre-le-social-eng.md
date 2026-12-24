---
title: Chapitre 23 — Défense technique contre le social engineering
source: Cyber/02 OSINT/Facteur humain/HUMINT & social engineering.md
note: HUMINT & social engineering
up:
- - HUMINT & social engineering
  - ../index.md
- - Partie V — Défense et contre-ingénierie sociale
  - index.md
---

## 23.1 Défense email

**DMARC en mode « reject ».** La configuration DMARC p=reject empêche l'usurpation directe du domaine de l'entreprise (un attaquant ne peut pas envoyer un email qui semble venir de @helios-aero.fr depuis un serveur non autorisé). C'est une mesure P0 — mais elle ne protège pas contre le typosquatting, les domaines lookalike ou la compromission d'email légitime.

**Bannières « email externe ».** L'ajout d'une bannière visible sur tous les emails provenant de l'extérieur de l'organisation (« ATTENTION : cet email provient d'un expéditeur externe ») aide à repérer un faux nom de dirigeant. Affichée sur tous les emails externes, elle finit par ne plus être vue : la réserver aux cas utiles (premier contact, nom identique à celui d'un dirigeant, domaine récent).

**Passerelles anti-phishing.** Les solutions de sécurité email modernes (Proofpoint, Mimecast, Microsoft Defender pour Office 365) analysent les URLs, les pièces jointes (sandboxing), le comportement de l'expéditeur et le contenu pour détecter les phishings. Leur efficacité est réelle mais non absolue — les emails de BEC (texte seul, pas de lien ni de pièce jointe) passent souvent les filtres.

**Bouton de signalement relié à une action.** Un bouton dans la messagerie, un accusé de réception, et la capacité de retirer le message de toutes les boîtes en quelques minutes. C'est ce qui transforme le salarié attentif en capteur. Les simulations servent d'abord à entraîner cette chaîne (21.2).

**Hors de la messagerie.** Le navigateur est devenu le lieu de l'attaque (pages relais, ClickFix, autorisations d'applications). Compléter par un filtrage DNS, une gestion des extensions et une surveillance des saisies de mot de passe d'entreprise sur des sites inconnus.

## 23.2 Défense téléphonique

**Callback verification.** Pour toute demande sensible reçue par téléphone, rappeler l'interlocuteur sur un numéro de référence connu (annuaire interne, site web officiel) — jamais sur le numéro affiché (qui peut être spoofé) ni sur un numéro fourni par l'appelant.

**Procédures de helpdesk renforcées.** Voir la procédure détaillée en 10.1 : rappel sur le numéro enregistré, confirmation du manager, contrôle renforcé pour les comptes à privilèges, jamais mot de passe et MFA dans le même appel.

**Vérification dans l'autre sens.** Le salarié doit aussi pouvoir vérifier le support : code affiché dans un portail interne, numéro de ticket consultable, ou rappel par le standard.

**Authentification des numéros (MAN, STIR/SHAKEN).** Elle réduit l'usurpation, sans l'éliminer (7.4). Un numéro affiché n'est jamais une preuve d'identité.

## 23.3 Défense d'accès physique

**Contrôle d'accès multi-couches.** Badge seul pour les zones communes, badge + code pour les zones intermédiaires, badge + biométrie pour les zones sensibles (salle serveur, R&D, direction). La biométrie ne se prête pas comme un badge, mais elle est très encadrée. Pour l'accès des salariés aux locaux, le règlement type de la CNIL demande de démontrer qu'un badge ne suffit pas, une analyse d'impact, et de préférence un gabarit conservé sur un support détenu par la personne.[^cnilbio]

**Anti-tailgating.** Tourniquets unitaires, sas à passage unique, portiques à détection de double passage. Ces dispositifs sont efficaces mais nécessitent un investissement significatif et modifient les flux de circulation (impact sur l'ergonomie et l'acceptabilité par les employés).

**Politique visiteurs.** Accompagnement systématique des visiteurs par un employé de l'arrivée au départ, badge visiteur visuellement distinct (couleur, format), registre des visites, récupération du badge en fin de visite.

## 23.4 Gestion des identités et des accès

**MFA résistant au phishing.** Le déploiement de FIDO2/WebAuthn (clés de sécurité physiques ou passkeys) bloque le phishing en temps réel, parce que l'authentification est liée au domaine : la clé ne répond que sur le site légitime. C'est la mesure technique la plus efficace contre la collecte d'identifiants, à trois conditions : supprimer les méthodes plus faibles laissées en secours, protéger l'enregistrement de nouvelles clés, et traiter à part ce qu'elle ne couvre pas (code d'appareil, autorisation d'application, vol de session sur le poste).

![Clé YubiKey 5C NFC sur un trousseau, à côté d’une clé neuve dans son emballage](../../../../assets/humint-social-engineering-cle-fido2.webp)

*Une clé de sécurité FIDO2. Sur un faux site, elle ne répond pas : elle vérifie l’adresse à la place de l’utilisateur. Image : Daniel Aleksandersen, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:YubiKey_5C_NFC.jpg), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.fr).*

**Principe du moindre privilège.** Chaque utilisateur ne dispose que des accès nécessaires à ses fonctions. Cela limite l'impact d'une compromission : un identifiant d'employé standard compromis par phishing donne accès aux ressources de l'employé, pas aux ressources de l'ensemble de l'organisation.

**Surveillance des accès anormaux.** UEBA (User and Entity Behavior Analytics) et ITDR (Identity Threat Detection and Response) détectent les comportements anormaux après compromission : connexion depuis une géolocalisation inhabituelle, accès à des ressources hors du périmètre habituel, escalade de privilèges.

**Facteurs et sessions.** Alerter à chaque ajout de méthode d'authentification, exiger un appareil géré pour cet ajout, raccourcir les sessions des applications sensibles et savoir révoquer sessions, jetons et autorisations d'applications en une seule procédure.

## 23.5 Les processus métier

**Validation multi-niveaux pour les virements.** Tout virement supérieur à un seuil, et tout virement vers un nouveau bénéficiaire quel que soit le montant, nécessite la validation de deux personnes, dont au moins une vérification par callback. Surveiller aussi les séries de virements juste sous le seuil. Les changements de coordonnées bancaires sont soumis à la même procédure.

**Séparation des tâches.** La personne qui initie un virement ne peut pas être la même personne qui le valide. La séparation des tâches élimine le scénario du BEC où un seul employé suffit pour déclencher un virement frauduleux.

[^cnilbio]: CNIL, [Questions-réponses sur le règlement type biométrie](https://cnil.fr/fr/question-reponses-sur-le-reglement-type-biometrie) (délibération n° 2019-001 du 10 janvier 2019).

---
