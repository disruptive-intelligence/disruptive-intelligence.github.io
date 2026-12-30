---
title: Chapitre 8 — Smishing, messageries, collaboration et vecteurs alternatifs
source: Cyber/02 OSINT/Facteur humain/HUMINT & social engineering.md
note: HUMINT & social engineering
up:
- - HUMINT & social engineering
  - ../index.md
- - Partie II — Social engineering numérique
  - index.md
---

## 8.1 SMS et smishing

Le smishing (SMS phishing) exploite les spécificités du canal SMS : messages courts, contexte limité, URLs raccourcies qui masquent la destination réelle, et confiance instinctive dans les SMS (perçus comme plus personnels et plus fiables que les emails). Le spoofing d'expéditeur SMS (sender ID spoofing) permet d'afficher un nom d'entreprise (« Helios-RH », « IT-Support ») au lieu d'un numéro, ce qui renforce la crédibilité : le faux message peut même s'insérer dans le fil des vrais messages du même expéditeur. En France, un SMS douteux se transfère au 33700.

![SMS de fausse livraison avec un lien court](../../../../assets/humint-social-engineering-exemple-smishing.webp)

*Un SMS typique : une livraison, un code crédible, un lien illisible. Image : Belbury, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Example_phishing_SMS.svg), [CC0](https://creativecommons.org/publicdomain/zero/1.0/deed.fr).*

Les prétextes classiques incluent : notification de livraison avec lien de suivi, alerte bancaire avec demande de vérification, message RH sur les congés ou la paie, et alerte de sécurité (« accès suspect à votre compte »). En simulation, le taux de clic médian sur les canaux téléphoniques est 40 % plus élevé que par email (environ 2 % contre 1,4 %)[^dbir-4], parce que les utilisateurs mobiles sont moins entraînés à la vigilance sur ce canal et que les indicateurs de fraude (URL complète, en-têtes, adresse d'expéditeur) sont moins visibles sur un écran de smartphone.

## 8.2 Messageries chiffrées et réseaux sociaux

WhatsApp, Signal, Telegram et les messageries intégrées des réseaux sociaux sont devenus des vecteurs de social engineering à part entière. Leur utilisation par les attaquants s'explique par plusieurs facteurs : le chiffrement de bout en bout complique la surveillance et l'analyse par les équipes de sécurité, le sentiment de confidentialité encourage le partage d'informations sensibles, et les fonctionnalités de messages éphémères réduisent les traces.

**LinkedIn InMail** est le vecteur de choix pour le ciblage professionnel. Les faux recruteurs (vecteur utilisé par le groupe APT Lazarus dans l'opération « Dream Job » et par des services de renseignement pour l'élicitation) exploitent la norme de la plateforme : recevoir un InMail d'un recruteur est un événement normal et positif sur LinkedIn. La transition vers WhatsApp ou Signal (« pour discuter plus librement ») isole la cible du contexte professionnel et élimine les contrôles de la plateforme.

**Les groupes** sur Telegram, Discord et WhatsApp sont exploités pour le social engineering de masse ciblé : infiltrer un groupe professionnel ou communautaire permet de gagner de la crédibilité par la présence dans un espace de confiance, de collecter de l'information en écoutant les conversations, et d'approcher des cibles individuelles avec un prétexte renforcé (« on est dans le même groupe sur le forum X »).

**Signal et WhatsApp : le compte lui-même est visé.** Le chiffrement n'est pas cassé, c'est l'utilisateur qui ouvre la porte. Le FBI a décrit en 2026 des campagnes russes visant des responsables, militaires et journalistes, qui se font passer pour le « support » de l'application afin d'obtenir le code d'inscription, le PIN ou la clé de récupération des sauvegardes, ou qui font scanner un QR code reliant un appareil de plus.[^signal]

- Aucun support ne demande un code, un PIN ou une clé de récupération.
- Vérifier régulièrement la liste des appareils liés.
- Activer le verrouillage d'inscription (Signal) ou la vérification en deux étapes (WhatsApp).

## 8.3 Suites collaboratives : Teams, Slack, Google Workspace

Les plateformes de collaboration d'entreprise sont devenues des vecteurs de social engineering majeurs depuis la généralisation du travail hybride. Le message y paraît interne par nature, et il échappe aux filtres de messagerie.

**Microsoft Teams.** L'ouverture des communications externes (External Access) permet à un attaquant d'envoyer des messages à des employés depuis un tenant Microsoft 365 externe. L'interface Teams affiche un avertissement « externe » souvent ignoré. Les prétextes incluent : partage de document « urgent » (lien vers une landing page de phishing), invitation à une réunion (lien Zoom/Meet malveillant), et prise de contact par un faux collègue d'un autre site ou d'un partenaire.

**Le faux support sur Teams.** Scénario devenu courant : la boîte de la victime est inondée de courriels, puis un « Help Desk » la contacte sur Teams depuis un autre tenant et propose son aide. Il lui fait ouvrir Assistance rapide (Quick Assist) ou un autre outil de prise de main, puis installe ses propres outils.[^teams]

Quatre mesures réduisent nettement ce risque. On limite les échanges externes Teams aux domaines partenaires listés, et l'on bloque Quick Assist ainsi que les outils de prise de main que le support n'utilise pas. On publie aussi le nom exact du canal et de l'outil du vrai support, pour que chacun puisse comparer. Enfin, une inondation soudaine de courriels se traite comme un incident, pas comme du spam : elle prépare souvent l'appel.

**Faux partages de documents.** Les notifications OneDrive/SharePoint/Google Drive « [Nom] a partagé un document avec vous » sont exploitées pour le phishing. L'attaquant crée un document sur sa propre instance et le partage avec la cible. La notification est donc authentique et le document réellement hébergé chez Microsoft ou Google. C'est le contenu du document qui renvoie, par un lien ou un bouton, vers la fausse page de connexion ou un relais. Les filtres voient un domaine de confiance : seuls l'expéditeur du partage et la seconde connexion demandée permettent de repérer le piège.

**OAuth consent phishing (consent grant attack).** L'attaquant crée une application OAuth malveillante qui demande des permissions d'accès au compte de la cible (lecture des emails, accès aux fichiers, accès au calendrier). La cible est redirigée vers une page de consentement légitime (Microsoft ou Google) et autorise l'accès — l'attaquant obtient alors un accès durable qui ne dépend plus du mot de passe ni du MFA : il faut révoquer l'autorisation de l'application, pas seulement réinitialiser le compte. Variante vocale de 2025 : faire approuver par téléphone une fausse version de Data Loader, un outil relié à Salesforce.[^sfvoix] Cette technique est particulièrement insidieuse parce que la page de consentement est une page légitime de Microsoft ou Google, pas une page de phishing. La défense repose sur la restriction des applications tierces autorisées (Microsoft Entra ID : désactiver le consentement utilisateur, imposer l'approbation par un administrateur) et la surveillance des grants OAuth.

**Faux bots et automatisations.** Les plateformes comme Slack et Teams permettent l'intégration de bots et de workflows automatisés. Un attaquant qui compromet un workspace ou obtient un accès admin peut créer un faux bot (« Security-Bot », « HR-Assistant ») qui collecte des informations auprès des employés sous un prétexte automatisé.

## 8.4 QR codes malveillants (quishing)

Le quishing exploite les QR codes comme vecteur de redirection. L'utilisation massive des QR codes depuis 2020 (menus de restaurant, documents administratifs, affiches événementielles) a normalisé le scan de QR codes inconnus — ce qui constitue un vecteur d'attaque sous-estimé.

Les vecteurs de distribution incluent : QR codes physiques collés sur des panneaux légitimes (parking d'entreprise, accueil, salles de réunion), QR codes inclus dans des emails de phishing (contournant les filtres URL qui ne scannent pas les images), QR codes dans des documents imprimés (faux courriers RH, fausses affiches d'événement). La redirection pointe vers une landing page de credential harvesting ou un téléchargement de malware mobile.

La défense passe par la sensibilisation (ne pas scanner de QR code sans vérifier l'URL de destination — les smartphones modernes affichent l'URL avant la navigation), l'absence de QR codes menant à une connexion dans les communications internes (la règle devient alors simple : un QR code qui demande un mot de passe est un piège), et l'inspection physique régulière des QR codes affichés dans les locaux.

## 8.5 Social engineering multi-canal

La combinaison de plusieurs vecteurs dans une même opération augmente considérablement la crédibilité et le taux de succès. Le schéma typique est : email préparatoire → appel téléphonique → SMS de confirmation, ou approche LinkedIn → transition WhatsApp → appel téléphonique → demande par email.

Chaque canal renforce la crédibilité du précédent. Un email seul peut être analysé froidement. Mais un email suivi d'un appel téléphonique (« je vous appelle suite à l'email que je vous ai envoyé ce matin ») crée un effet de convergence qui désarme la vigilance — la cible perçoit une cohérence entre deux canaux distincts, ce qui renforce la perception de légitimité. En défense, la conséquence est simple : une confirmation n'a de valeur que si c'est la cible qui choisit le canal et le numéro.

[^dbir-4]: Verizon, [2026 Data Breach Investigations Report](https://www.verizon.com/business/resources/reports/dbir/), sections « Social Engineering » et « Results and analysis », mai 2026.
[^signal]: BleepingComputer, [FBI: Russian hackers now target Signal backup recovery keys](https://www.bleepingcomputer.com/news/security/fbi-russian-hackers-now-target-signal-backup-recovery-keys/), juin 2026.
[^teams]: Microsoft, [Help on the line: how a Microsoft Teams support call led to compromise](https://www.microsoft.com/en-us/security/blog/2026/03/16/help-on-the-line-how-a-microsoft-teams-support-call-led-to-compromise), 16 mars 2026 ; Unit 42, [Spring Ring voice phishing campaigns](https://unit42.paloaltonetworks.com/spring-ring-voice-phishing-campaigns/), 2026.
[^sfvoix]: Google Threat Intelligence, [The Cost of a Call: From Voice Phishing to Data Extortion](https://cloud.google.com/blog/topics/threat-intelligence/voice-phishing-data-extortion), 4 juin 2025.

---
