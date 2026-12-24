---
title: Chapitre 10 — Intrusion numérique par social engineering
source: Cyber/02 OSINT/Facteur humain/HUMINT & social engineering.md
note: HUMINT & social engineering
up:
- - HUMINT & social engineering
  - ../index.md
- - Partie II — Social engineering numérique
  - index.md
---

identité, SSO, MFA et workflows

## 10.1 Social engineering du helpdesk

Le helpdesk est la surface d'attaque la plus sous-estimée en matière de social engineering numérique. Les techniciens de support sont formés à résoudre les problèmes rapidement et avec courtoisie — deux objectifs qui entrent en conflit direct avec la sécurité lorsqu'un attaquant appelle en se faisant passer pour un employé bloqué.

Deux mécanismes opposés coexistent : l'attaquant appelle le support en se faisant passer pour un salarié (ce chapitre), ou appelle le salarié en se faisant passer pour le support (7.6). Le scénario classique du premier est le reset de credentials. L'attaquant appelle le helpdesk en se faisant passer pour un employé dont il a collecté les informations par OSINT (nom, poste, manager, identifiant employé si disponible) et demande un reset de mot de passe ou un reset de MFA. Si les procédures de vérification d'identité du helpdesk sont faibles (questions auxquelles les réponses sont trouvables en OSINT — date de naissance, nom du manager, identifiant employé), l'attaquant obtient un accès légitime au compte de l'employé.

Le rapport Unit 42 2025 documente plusieurs cas graves. Dans un cas, un attaquant a contacté le helpdesk à plusieurs reprises, chaque appel affinant le prétexte avec les informations glanées lors des appels précédents. Après avoir passé les vérifications d'identité, il a obtenu un reset MFA qui lui a donné accès aux systèmes internes. L'ensemble des actions post-compromission mimait un comportement utilisateur légitime, évitant de déclencher les alertes EDR.

**Cas publics :**

- **Marks & Spencer, avril 2025.** Le président du groupe a évoqué devant les députés britanniques une « usurpation sophistiquée » passée par un tiers. Le rançongiciel a suivi. Coût estimé : environ 300 millions de livres de résultat d'exploitation.[^mands]
- **Clorox, 2023.** Dans sa plainte de 2025 contre son prestataire de support, l'entreprise affirme que des mots de passe et des MFA ont été réinitialisés sans aucune vérification, pour 380 millions de dollars de dommages. Le prestataire conteste.[^clorox]
- **Scattered Spider.** L'avis conjoint de la CISA, du FBI et de leurs partenaires, mis à jour en juillet 2025, décrit plusieurs appels successifs : les premiers servent à apprendre la procédure de réinitialisation, le dernier à l'exploiter.[^scattered]

**Défense P0 : une procédure de réinitialisation qui résiste à un appelant bien renseigné.** Le guide publié par Mandiant en janvier 2026 donne la base.[^shsaas-2]

- **Refuser comme preuve** tout ce qui s'achète ou se trouve en ligne : date de naissance, matricule, nom du manager, numéro de sécurité sociale.
- **Rappeler** sur le numéro enregistré avant la demande, jamais sur celui que donne l'appelant. Attention si ce numéro vient d'être modifié.
- **Faire confirmer par le manager**, contacté par le support et non par l'appelant.
- **Contrôle renforcé** : visioconférence avec pièce d'identité comparée au dossier, ou passage sur site. Pour un compte à privilèges, passage sur site ou deux approbateurs. La visioconférence seule est fragile face aux trucages : la combiner au rappel et au manager.
- **Ne jamais réinitialiser mot de passe et MFA dans le même appel.** Prévenir l'utilisateur sur tous ses canaux et appliquer un délai.
- **Prestataire au téléphone** : raccrocher et appeler le responsable de compte connu.
- **En période d'alerte** : suspendre les réinitialisations en libre-service et l'ajout de facteurs à distance.
- **Droit de refuser** : le technicien qui bloque un vrai cadre pressé doit être félicité. Sans cela, la procédure ne tient pas.
- **Tester** la procédure par des appels simulés, y compris chez le prestataire si le support est externalisé, et l'inscrire au contrat.

## 10.2 Le détournement de MFA

Le MFA (Multi-Factor Authentication) est une défense essentielle, mais il n'est pas infaillible face au social engineering.

**Le phishing en temps réel (reverse proxy).** Des outils comme Evilginx, et surtout des services criminels loués prêts à l'emploi, créent des relais qui s'interposent entre la cible et le service légitime (Microsoft 365, Google Workspace). La cible saisit ses identifiants et son code MFA sur ce qui semble être la page de connexion légitime — mais le proxy capture le token de session authentifié. L'attaquant peut alors utiliser ce token pour accéder au compte sans avoir besoin de re-passer le MFA. Cette technique contourne toutes les formes de MFA basées sur des codes (OTP, push notification) — seul le MFA résistant au phishing (FIDO2/WebAuthn, qui vérifie l'origine du domaine) est immunisé.

**La push fatigue (MFA bombing).** L'attaquant, qui possède déjà les identifiants de la cible (obtenus par phishing, credential stuffing ou achat sur le darkweb), déclenche des demandes de validation MFA push en série. Submergé par les notifications, l'employé finit par approuver une demande — soit par lassitude, soit par erreur, soit pour « faire cesser les notifications ». Certains systèmes modernes (Microsoft Authenticator, Duo) ont implémenté des contre-mesures : number matching (l'utilisateur doit saisir un code affiché à l'écran, pas simplement approuver) et limitation du nombre de notifications.

**Le device code phishing.** Cette technique détourne le « device code flow » d'OAuth 2.0, conçu pour connecter un appareil sans clavier (téléviseur, salle de réunion). L'attaquant lance une demande de connexion, transmet le code affiché à la cible sous un prétexte (réunion, document) et la cible le saisit sur la **vraie** page Microsoft ou Google. C'est l'appareil de l'attaquant qui est connecté.

- **Pourquoi c'est grave** : l'adresse est légitime et même une passkey ne protège pas, puisque la victime s'authentifie réellement.
- **Évolution** : utilisée par des groupes liés à la Russie depuis 2024, la technique est vendue en kit depuis début 2026, et Microsoft a décrit en avril une campagne automatisée par IA.[^devicecode]
- **Parade** : bloquer ce flux par une règle d'accès conditionnel dans Microsoft Entra ID, après inventaire des usages réels (Microsoft le recommande partout où c'est possible).[^dcblock]
- **Si un compte a été touché** : révoquer les sessions et jetons, vérifier les appareils enregistrés. Le seul blocage du flux ne coupe pas un jeton déjà émis.

**La rétrogradation.** Un compte protégé par FIDO2 mais qui garde le SMS ou le code en secours reste attaquable : la page piégée prétend que la clé « ne fonctionne pas » et propose l'autre méthode. La solidité du compte est celle de sa méthode la plus faible, procédure de récupération comprise.

## 10.3 Exploitation des processus d'onboarding et d'offboarding

Les processus d'arrivée (onboarding) et de départ (offboarding) sont des fenêtres de vulnérabilité structurelles.

En phase d'onboarding, un attaquant peut se présenter comme un nouvel employé ou un nouveau prestataire pour obtenir des identifiants, un badge d'accès ou un poste de travail. Si le processus d'onboarding ne comporte pas de vérification robuste de l'identité (photo sur le contrat, validation par le manager, vérification d'identité officielle), l'usurpation est possible. Les informaticiens nord-coréens embauchés sous une fausse identité (17.3) montrent jusqu'où va ce scénario.

**Vérifier un recrutement à distance :**

- Entretien caméra allumée, sans arrière-plan virtuel, avec des questions sur le lieu et le parcours déclarés.
- Pièce d'identité vérifiée par un service spécialisé et comparée à la personne le premier jour.
- Diplômes et employeurs contactés par leurs coordonnées officielles, pas celles du CV.
- Adresse de livraison du poste : un changement de dernière minute, ou la même adresse pour plusieurs recrues, est un signal d'alerte.
- Au démarrage, accès limités, et détection des outils de prise de main et boîtiers KVM sur IP.

En phase d'offboarding, les comptes non désactivés, les accès VPN non révoqués, les sessions OAuth non terminées constituent des portes d'entrée pour un attaquant qui a obtenu les identifiants d'un ancien employé (par social engineering de l'ancien employé lui-même, ou par achat de credentials).

## 10.4 La compromission de la supply chain humaine

La supply chain humaine — l'ensemble des prestataires, fournisseurs et sous-traitants qui ont un accès physique ou logique aux systèmes de l'organisation — est une surface d'attaque souvent négligée.

Le nettoyage de nuit a accès à tous les bureaux. La maintenance informatique a accès aux locaux serveurs. Le traiteur a accès à la cuisine et souvent aux couloirs. Le prestataire de reprographie a accès à des documents confidentiels. Les accès logiques comptent autant : dans le DBIR 2026, un tiers est impliqué dans 48 % des violations de données.[^dbir-5] Cibler ces prestataires (par social engineering direct ou par compromission de leurs systèmes) permet un accès indirect à l'organisation cible avec un niveau de contrôle souvent inférieur à celui appliqué aux employés internes.

## 10.5 Red team scenarios et résultats typiques

Aucune statistique publique fiable ne permet d'annoncer un taux de réussite « typique ». Les chiffres des cabinets reposent sur leurs propres clients et leurs propres leurres.

- **Repères solides pour l'email** : médiane de 1,4 % de clics en simulation[^dbir-5], mais jusqu'à 30,8 % selon le leurre dans une même organisation.[^ucsd-4]
- **Support téléphonique** : pas de moyenne publiée exploitable. Un petit nombre d'appels ne donne pas un pourcentage ; écrire « 2 réinitialisations obtenues sur 4 appels », pas « 50 % ».
- **Dans un rapport** : donner le nombre de personnes, le leurre et sa difficulté. Un taux de clic sans la difficulté du leurre ne se compare à rien, ni à la campagne précédente, ni au secteur.

Ces résultats ne traduisent pas l'incompétence des salariés, mais la qualité du leurre et l'absence d'un processus qui rattrape l'erreur.

[^mands]: BleepingComputer, [M&S confirms social engineering led to massive ransomware attack](https://www.bleepingcomputer.com/news/security/mands-confirms-social-engineering-led-to-massive-ransomware-attack/), juillet 2025 ; [Insurance Business](https://www.insurancebusinessmag.com/uk/news/cyber/sophisticated-impersonation-behind-300-million-cyber-attack-541874.aspx).
[^clorox]: CSO Online, [Clorox sues Cognizant over $380M over alleged helpdesk failures in cyberattack](https://www.csoonline.com/article/4027266/clorox-sues-cognizant-over-380m-over-alleged-helpdesk-failures-in-cyberattack.html), juillet 2025.
[^scattered]: CISA, FBI et partenaires, [Scattered Spider, avis AA23-320A](https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-320a), mis à jour le 29 juillet 2025.
[^shsaas-2]: Mandiant, [Expansion of ShinyHunters-branded SaaS data theft](https://cloud.google.com/blog/topics/threat-intelligence/expansion-shinyhunters-saas-data-theft) et [guide de défense associé](https://cloud.google.com/blog/topics/threat-intelligence/defense-against-shinyhunters-cybercrime-saas), 30 janvier 2026.
[^devicecode]: Microsoft, [AI-enabled device code phishing campaign](https://www.microsoft.com/en-us/security/blog/2026/04/06/ai-enabled-device-code-phishing-campaign/), 6 avril 2026 ; Okta, [Device code phishing](https://www.okta.com/en-gb/blog/threat-intelligence/device-code-phishing--it-s-phishing-with-dynamite/).
[^dcblock]: Microsoft Learn, [Block authentication flows with Conditional Access policy](https://learn.microsoft.com/entra/identity/conditional-access/policy-block-authentication-flows).
[^dbir-5]: Verizon, [2026 Data Breach Investigations Report](https://www.verizon.com/business/resources/reports/dbir/), sections « Social Engineering » et « Results and analysis », mai 2026.
[^ucsd-4]: G. Ho et al., [Understanding the Efficacy of Phishing Training in Practice](https://sysnet.ucsd.edu/~voelker/pubs/phishtrain-oakland25.pdf), IEEE Symposium on Security and Privacy, 2025 ; [présentation de l'université](https://today.ucsd.edu/story/cybersecurity-training-programs-dont-prevent-employees-from-falling-for-phishing-scams).

---
