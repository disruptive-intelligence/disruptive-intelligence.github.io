---
title: Partie 6 — Attaques web et applicatives
source: Cyber/11 Concepts/Cartes & familles/Taxonomie de la cybersécurité.md
note: Taxonomie de la cybersécurité
up:
- - Taxonomie de la cybersécurité
  - index.md
---

## Vue d'ensemble taxonomique de la Partie 6

Les attaques web se rangent en quelques grandes familles, qu'il faut garder en tête :

- **Contrôle d'accès cassé** : on accède à ce qui ne nous appartient pas (IDOR/BOLA, élévation de privilèges).
- **Injection** : on fait exécuter du code/des commandes (XSS, SQLi, command, LDAP, XPath, SSTI, XXE).
- **Falsification de requêtes** : on fait agir le serveur ou le navigateur à notre place (SSRF, CSRF).
- **Accès aux fichiers** : on lit/écrit des fichiers non prévus (LFI/RFI, path traversal, upload, Zip Slip).
- **Confiance et intégrité** : on abuse de la confiance accordée (désérialisation, CORS, open redirect, host header, prototype pollution).
- **Protocole/infrastructure web** : on exploite la couche HTTP/cache (request smuggling, cache poisoning, web cache deception).
- **Logique et abus** : on détourne le fonctionnement prévu (business logic, rate limit bypass, GraphQL abuse).

🧭 **Taxonomie** — Quand vous rencontrez une attaque web inconnue, rattachez-la d'abord à l'une de ces sept familles : vous saurez immédiatement quel type de défense s'applique.

---


## Chapitre 82 — Broken Access Control

Faille permettant à un utilisateur d'agir au-delà de ses permissions : accéder, modifier ou supprimer des ressources/fonctions qui ne lui sont pas destinées. Le contrôle d'autorisation est absent, incomplet, incohérent ou réalisé côté client. Le serveur exécute une action sans vérifier que l'appelant y a droit *pour cet objet précis*.

Imaginez un hôtel dont la réception vérifie très bien l'identité de chaque client, puis lui remet une clé qui ouvre toutes les chambres. Personne n'a menti sur son nom, et la sécurité est pourtant nulle. Beaucoup d'applications fonctionnent ainsi : la page de connexion a reçu tous les soins, et chaque page suivante suppose que la question est réglée. Il faut au contraire la reposer à chaque demande.

🔧 **Exemple** — Une page affiche « ma facture » via un identifiant dans l'URL ; en changeant l'identifiant, on accède à la facture d'autrui — parce que le serveur ne vérifie pas la propriété.

**Où la ranger.** Contrôle d'accès cassé (OWASP Top 10 n°1 ; CWE-285/862). Famille parente d'IDOR/BOLA et de l'élévation de privilèges. Formes rencontrées : IDOR/BOLA (objets), BFLA (fonctions), élévation verticale/horizontale, forced browsing (accès direct à des URL non liées), contournement par paramètre, fonctions d'administration exposées.

**Conséquences possibles :** accès/modification de données d'autrui, élévation de privilèges, contournement de la logique métier, fuite massive de données.

**Signaux à surveiller :** accès à des identifiants hors périmètre, appels d'endpoints privilégiés par des comptes standard, énumération séquentielle d'identifiants, schémas d'accès anormaux.

🛡️ **Comment s'en protéger** — Contrôle d'accès *systématique côté serveur*, « deny by default », vérification de propriété à chaque accès, RBAC/ABAC centralisé, refus d'exposer la logique d'autorisation au client, tests d'autorisation automatisés.

⚠️ **Erreur fréquente** — Masquer un bouton dans l'interface et croire la fonction protégée : l'endpoint reste appelable directement (« sécurité par l'UI »).

🎯 **À retenir** — N°1 du Top 10. L'authentification dit *qui* ; le contrôle d'accès doit dire *a-t-il le droit, pour cet objet précis* — à chaque requête, côté serveur.


## Chapitre 83 — IDOR / BOLA

*Insecure Direct Object Reference* (web) / *Broken Object Level Authorization* (API) : accéder à un objet en manipulant sa référence (identifiant), sans contrôle de propriété. L'application expose une référence directe à un objet (id numérique, nom de fichier, UUID) et se fie à cette référence sans vérifier que l'utilisateur courant en est bien le propriétaire/autorisé.

Pour un testeur, la vérification prend cinq minutes. On crée deux comptes, on note l'adresse d'un document du premier, puis on l'ouvre avec le second. Si le document s'affiche, la faille est établie, sans outil particulier. Un scanner automatique la manque souvent, car la réponse du serveur est parfaitement normale : lui seul ignore à qui le document appartient.

🔧 **Exemple** — Une API renvoie `/api/orders/{id}` ; en incrémentant `{id}`, on lit les commandes des autres clients faute de vérification d'appartenance.

**Où la ranger.** Sous-type majeur du Broken Access Control (chapitre 82). Formes rencontrées : IDOR sur identifiants séquentiels (énumérables), sur UUID (devinables s'ils fuitent), en lecture vs écriture/suppression, sur fichiers, sur paramètres imbriqués.

**Conséquences possibles :** fuite de données personnelles à grande échelle, modification/suppression de données d'autrui, violation de confidentialité réglementée.

**Signaux à surveiller :** énumération d'identifiants, un même compte accédant à de nombreux objets distincts, accès à des id jamais « possédés » par l'utilisateur.

🛡️ **Comment s'en protéger** — Vérifier la *propriété/autorisation* de chaque objet côté serveur ; préférer des références indirectes ou liées à la session ; ne pas se reposer sur l'imprévisibilité d'un UUID ; tests d'autorisation par objet.

⚠️ **Erreur fréquente** — Penser qu'un UUID « non devinable » protège : c'est de l'obscurité, pas du contrôle d'accès. Un UUID qui fuite (logs, référents) reste exploitable.

🎯 **À retenir** — L'IDOR/BOLA est la faille d'autorisation la plus répandue (surtout en API) : *toujours* vérifier que l'utilisateur a le droit sur *cet objet*, jamais se fier à la seule référence.


## Chapitre 84 — Élévation de privilèges verticale et horizontale

Obtenir des droits supérieurs (verticale) ou accéder aux ressources d'un pair de même niveau (horizontale). *Verticale* : un utilisateur standard accède à des fonctions d'administration. *Horizontale* : un utilisateur accède aux données d'un autre utilisateur de même rôle (l'IDOR en est une forme).

La forme verticale attire l'attention parce qu'elle donne les pleins pouvoirs. La forme horizontale fait souvent plus de victimes : aucun compte n'est devenu administrateur, mais des milliers de dossiers ont été lus un par un. Dans une analyse d'incident, demandez donc combien d'objets un compte a consultés, et pas seulement quel rôle il possédait.

🔧 **Exemple** — Un formulaire de profil accepte un champ `role` non prévu ; l'envoyer avec `role=admin` élève les privilèges si le serveur l'assigne aveuglément (mass assignment).

**Où la ranger.** Broken Access Control (chapitre 82). Formes rencontrées : verticale (user → admin), horizontale (user A → user B), via mass assignment (modifier son propre rôle), via fonctions cachées, via paramètres de rôle manipulables.

**Conséquences possibles :** prise de contrôle de comptes, accès administrateur, compromission étendue de l'application.

**Signaux à surveiller :** comptes standard exécutant des actions privilégiées, modifications de rôle inattendues, accès croisés entre utilisateurs.

🛡️ **Comment s'en protéger** — Contrôles d'accès par fonction *et* par objet, allowlist des champs modifiables (contre le mass assignment), séparation nette des rôles, refus par défaut, tests d'élévation.

⚠️ **Erreur fréquente** — Lier des attributs de requête directement aux objets internes (mass assignment) sans filtrer les champs autorisés.

🎯 **À retenir** — Verticale = monter en droits ; horizontale = aller chez le voisin. Les deux se préviennent par un contrôle d'accès strict, par fonction et par objet.


## Chapitre 85 — XSS — vue d'ensemble

*Cross-Site Scripting* : injection de scripts exécutés dans le navigateur d'autres utilisateurs, dans le contexte du site de confiance. L'application renvoie une donnée contrôlée par l'attaquant *sans encodage adapté au contexte*, si bien que le navigateur l'interprète comme du code (HTML/JS) plutôt que comme du texte.

Le navigateur fait confiance au site, et exécute tout ce que ce site lui envoie. Si un visiteur a réussi à glisser une instruction dans la page, elle s'exécute avec cette même confiance, comme si le site l'avait écrite. La victime n'a rien installé et ne voit rien. C'est aussi pourquoi l'encodage se décide à la sortie : le même texte est inoffensif dans un paragraphe et dangereux dans un attribut ou un script.

🔧 **Exemple** — Un champ de recherche réaffiche le terme saisi sans encodage : un contenu actif soumis par un attaquant s'exécute dans le navigateur de la victime.

**Où la ranger.** Injection (chapitre 64), côté client. CWE-79. Formes rencontrées : Reflected (86), Stored (87), DOM-based (88), Blind (89), Mutation/mXSS (90), Self-XSS, via fichiers/SVG/markdown (91) — et selon le *contexte* d'injection (HTML, attribut, JS, URL).

**Conséquences possibles :** vol de session/cookies, actions au nom de la victime, keylogging, défiguration, hameçonnage dans la page, pivot vers le compte.

**Signaux à surveiller :** présence de balises/contenu actif dans des champs de données, alertes WAF, anomalies dans les paramètres réfléchis, rapports CSP (violations).

🛡️ **Comment s'en protéger** — *Encodage de sortie contextuel* (la défense centrale), validation d'entrée, **CSP** (Content Security Policy), cookies `HttpOnly`, frameworks à échappement automatique, attention aux « sinks » dangereux côté JS.

⚠️ **Erreur fréquente** — Filtrer « <script> » par blocklist : d'innombrables contextes et encodages contournent ce filtre. La bonne approche est l'encodage *selon le contexte de sortie*.

🎯 **À retenir** — XSS = le serveur laisse une donnée devenir du code dans le navigateur. La parade reine est l'encodage contextuel des sorties, renforcé par CSP et HttpOnly.


## Chapitre 86 — Reflected XSS

XSS où le contenu injecté est *renvoyé immédiatement* dans la réponse à une requête (non stocké). Un paramètre de la requête (URL, formulaire) est réfléchi dans la page sans encodage. L'attaque exige que la victime suive un lien piégé.

L'attaquant doit encore convaincre quelqu'un de suivre le lien, ce qui limite le nombre de victimes. Mais l'adresse commence par le vrai nom du site, celui que l'on apprend aux employés à vérifier. Le conseil « regardez le domaine » ne protège plus ici. La correction appartient au développeur, non au visiteur.

🔧 **Exemple** — Une page d'erreur affiche « page introuvable : <valeur du paramètre> » sans encodage ; un lien spécialement formé fait exécuter du contenu actif chez qui le clique.

**Où la ranger.** XSS (chapitre 85) / injection côté client. Formes rencontrées : selon le contexte de réflexion (corps HTML, attribut, script, URL) ; via GET (lien) ou POST (formulaire piégé).

**Conséquences possibles :** vol de session, actions au nom de la victime — limités à ceux qui suivent le lien.

**Signaux à surveiller :** paramètres réfléchis sans encodage, clics sur des liens anormaux, alertes WAF/CSP.

🛡️ **Comment s'en protéger** — Encodage contextuel de toute donnée réfléchie, CSP, validation, méfiance envers les paramètres affichés.

⚠️ **Erreur fréquente** — Considérer le reflected XSS « peu grave » car non persistant : couplé à du phishing, il suffit à compromettre des comptes ciblés.

🎯 **À retenir** — Reflected = injection renvoyée à la volée, déclenchée par un lien piégé. Encoder la sortie réfléchie ferme la faille.


## Chapitre 87 — Stored XSS

XSS où le contenu injecté est *stocké* par l'application (base, fichier) puis *réaffiché* à d'autres utilisateurs. L'attaquant dépose une fois le contenu actif (commentaire, profil, message) ; il s'exécute ensuite chez *tous* ceux qui consultent la page. Pas besoin de lien piégé : c'est persistant et « auto-propagé ».

En 2005, un jeune homme publia sur MySpace un profil contenant un petit script. Chaque visiteur l'ajoutait malgré lui comme ami et recopiait le script sur son propre profil. En moins d'une journée, plus d'un million de pages étaient touchées. Cette anecdote montre la différence avec la forme réfléchie : ici, personne n'a besoin de cliquer sur un lien étrange, il suffit de consulter une page habituelle.

🔧 **Exemple** — Un champ « biographie » de profil accepte du contenu actif ; chaque visiteur du profil l'exécute dans son navigateur.

**Où la ranger.** XSS (chapitre 85). Formes rencontrées : dans commentaires/messages, profils, noms de fichiers, métadonnées, champs admin (impact aggravé si vu par un administrateur).

**Conséquences possibles :** les plus graves des XSS : compromission de nombreux utilisateurs, propagation type « ver », prise de comptes admin si affiché dans une console.

**Signaux à surveiller :** contenu actif persistant dans les données, pics d'événements XSS multi-utilisateurs, violations CSP en série.

🛡️ **Comment s'en protéger** — Encodage à l'affichage (sortie), validation/assainissement à l'entrée, CSP, assainisseur HTML pour le contenu riche, revue des champs affichés en zone privilégiée.

⚠️ **Erreur fréquente** — Assainir uniquement à l'entrée et oublier l'encodage à la sortie (ou l'inverse) : les deux se complètent.

🎯 **À retenir** — Stored XSS = injection persistante qui frappe tous les lecteurs. C'est la variante la plus dangereuse ; encodage de sortie + assainissement + CSP.


## Chapitre 88 — DOM-based XSS

XSS qui se produit *entièrement côté client*, lorsque du JavaScript de la page manipule des données contrôlables sans précaution. Une « source » contrôlable (fragment d'URL, `location`, message) est passée à un « sink » dangereux (qui écrit du HTML/exécute du code) par le script de la page, sans encodage.

Le serveur peut être irréprochable et ses journaux entièrement vides, puisque la partie de l'adresse placée après le dièse ne lui est jamais transmise. L'erreur se trouve dans le code qui s'exécute chez le visiteur. Les équipes qui ne contrôlent que le code du serveur passent donc à côté, et le pare-feu applicatif également.

🔧 **Exemple** — Un script lit la portion d'URL après `#` et l'insère telle quelle dans la page ; une valeur conçue par l'attaquant devient active sans aller au serveur.

**Où la ranger.** XSS (chapitre 85), variante côté navigateur (le serveur peut ne jamais voir la charge). Formes rencontrées : selon source (hash d'URL, paramètres, `postMessage`, stockage) et sink (insertion HTML, évaluation dynamique, manipulation du DOM).

**Conséquences possibles :** identiques aux autres XSS ; particulièrement furtif (invisible côté serveur, donc des défenses serveur seules échouent).

**Signaux à surveiller :** analyse du JS côté client (sources→sinks), tests DAST orientés DOM, rapports CSP, revue de code front.

🛡️ **Comment s'en protéger** — Éviter les sinks dangereux, API sûres de manipulation du DOM, encodage côté client, frameworks à liaison sûre, **Trusted Types**, CSP.

⚠️ **Erreur fréquente** — Compter sur un WAF serveur : le DOM-XSS peut ne jamais transiter par le serveur (par ex. via le fragment d'URL).

🎯 **À retenir** — DOM-XSS vit dans le navigateur : la défense est *côté client* (sinks sûrs, Trusted Types), pas seulement côté serveur.


## Chapitre 89 — Blind XSS

XSS stocké dont l'exécution survient dans un contexte *non visible* de l'attaquant (par ex. une interface d'administration interne). La charge est déposée dans un champ qui sera consulté plus tard par un tiers (support, admin) dans un panneau interne ; l'attaquant ne voit pas le rendu mais reçoit un signal lorsqu'elle s'exécute.

Le délai fait toute la difficulté. Le message est envoyé lundi, et l'agent du support l'ouvre jeudi dans un outil interne que personne n'a jugé utile de protéger. L'attaquant obtient alors la session d'un employé, pas celle d'un client. Les applications internes méritent donc le même encodage que le site public : elles affichent, elles aussi, des textes écrits par des inconnus.

🔧 **Exemple** — Un message envoyé au support s'affiche dans une console interne ; il s'y exécute quand un agent l'ouvre.

**Où la ranger.** Variante de Stored XSS (chapitre 87). Formes rencontrées : via formulaires de contact, logs affichés en console admin, tickets de support, champs exportés vers des outils internes.

**Conséquences possibles :** compromission de comptes *privilégiés* (admins/support), souvent à fort impact, malgré l'absence de retour visible immédiat.

**Signaux à surveiller :** surveillance des consoles internes, CSP sur les back-offices, journalisation des rendus de champs utilisateur en zone admin.

🛡️ **Comment s'en protéger** — Traiter les données utilisateur *partout* où elles sont affichées (y compris back-offices internes), encodage de sortie, CSP sur les interfaces d'administration.

⚠️ **Erreur fréquente** — Sécuriser le front public mais négliger les interfaces internes, considérées « de confiance ».

🎯 **À retenir** — Le blind XSS frappe là où on ne regarde pas : les back-offices internes doivent être protégés comme le front public.


## Chapitre 90 — Mutation XSS (mXSS)

XSS où un contenu *réputé assaini* est ré-interprété (« muté ») par le navigateur lors de la normalisation du HTML, redevenant actif. L'assainisseur et le moteur de rendu du navigateur n'interprètent pas le HTML de la même façon ; après ré-écriture par le navigateur (innerHTML, normalisation), une chaîne inerte peut redevenir exécutable.

Le navigateur corrige le HTML mal écrit, par gentillesse. Le nettoyeur examine un texte, le juge propre, puis le navigateur le réorganise et lui donne un autre sens. On retrouve l'image du contrat relu avant que quelqu'un n'en déplace une virgule. La parade consiste à utiliser une bibliothèque spécialisée et tenue à jour, et à ne plus modifier le contenu après son passage.

🔧 **Exemple** — Un contenu validé par un assainisseur est ensuite ré-inséré et normalisé par le navigateur, produisant une structure active non anticipée.

**Où la ranger.** XSS (chapitre 85), catégorie avancée liée au parsing (chapitre 75). Formes rencontrées : via incohérences de parsing HTML/SVG/MathML, via re-sérialisation, via namespaces.

**Conséquences possibles :** contournement d'assainisseurs HTML, donc XSS malgré une protection apparente.

**Signaux à surveiller :** tests avec des assainisseurs et navigateurs à jour, fuzzing de l'assainisseur, surveillance CSP.

🛡️ **Comment s'en protéger** — Assainisseurs HTML maintenus et éprouvés, éviter le re-traitement du HTML déjà assaini, Trusted Types, CSP, limiter le HTML riche.

⚠️ **Erreur fréquente** — Faire confiance à un assainisseur maison ou obsolète : le mXSS exploite précisément ces écarts.

🎯 **À retenir** — Le mXSS exploite le désaccord entre assainisseur et navigateur. Utiliser un assainisseur reconnu et à jour, et ne pas re-manipuler le HTML assaini.


## Chapitre 91 — XSS via fichiers, SVG, markdown ou éditeurs riches

XSS introduit par des *formats riches* : fichiers SVG/HTML uploadés, markdown converti en HTML, éditeurs WYSIWYG. Ces formats peuvent contenir du contenu actif (un SVG est du XML pouvant porter du script ; le markdown peut produire du HTML ; un éditeur riche stocke du HTML). Servis ou rendus sans assainissement, ils exécutent du code.

Une image SVG n'est pas une photographie : c'est un document qui décrit des formes et peut contenir des instructions. La traiter comme un simple portrait revient à accepter un programme parce qu'il porte une jolie icône. Lorsque le format n'est pas indispensable, le convertir en image ordinaire supprime le problème au lieu de le filtrer.

🔧 **Exemple** — Un avatar au format SVG, contenant du contenu actif, s'exécute lorsqu'il est affiché en ligne dans le navigateur d'un visiteur.

**Où la ranger.** XSS (chapitre 85), à la frontière de l'upload (chapitre 112). Formes rencontrées : SVG actif, upload HTML servi en ligne, markdown→HTML non assaini, contenu d'éditeur riche, métadonnées de fichiers affichées.

**Conséquences possibles :** XSS stocké, souvent à large portée (avatars, documents partagés).

**Signaux à surveiller :** inspection des fichiers riches uploadés, analyse du HTML généré par markdown/éditeurs, CSP, type MIME servi.

🛡️ **Comment s'en protéger** — Assainir le HTML issu du markdown/éditeurs, servir les fichiers uploadés depuis un domaine isolé avec `Content-Disposition` adapté et bon type MIME, désactiver le rendu en ligne du SVG non fiable, CSP.

⚠️ **Erreur fréquente** — Traiter une image SVG comme une image inerte : c'est du code potentiellement actif.

🎯 **À retenir** — Les formats riches (SVG, markdown, éditeurs) sont des vecteurs XSS : assainir le rendu et isoler le service des fichiers uploadés.


## Chapitre 92 — Injection SQL — vue d'ensemble

Injection où une entrée non fiable modifie une *requête SQL*, permettant de lire/écrire la base ou de contourner la logique. L'application construit la requête en *concaténant* des données utilisateur ; l'attaquant injecte de la syntaxe SQL qui change le sens de la requête.

La base de données reçoit une phrase et l'exécute. Si l'application construit cette phrase en collant le texte de l'utilisateur, elle lui laisse terminer la phrase à sa place. Avec une requête paramétrée, la phrase est écrite à l'avance, avec un espace réservé : ce qui arrive dans cet espace sera toujours une valeur, même s'il ressemble à un ordre. La faille est connue depuis la fin des années 1990 et figure toujours parmi les plus dangereuses de la liste CWE de 2026.[^cwe-2026]

🔧 **Exemple** — Un champ de connexion concatène l'entrée dans la clause de filtrage ; une entrée structurée altère la condition et contourne le contrôle.

**Où la ranger.** Injection (chapitre 64). CWE-89. Formes rencontrées : union-based (93), error-based (94), boolean-blind (95), time-blind (96), out-of-band (97), second-order (98), plus NoSQL (99) et variantes (ORM injection).

**Conséquences possibles :** vol/altération massive de données, contournement d'authentification, parfois exécution de commandes ou compromission du serveur de base.

**Signaux à surveiller :** erreurs SQL renvoyées, motifs d'injection dans les paramètres, requêtes anormales/lentes, alertes WAF, pics d'erreurs base.

🛡️ **Comment s'en protéger** — **Requêtes paramétrées/préparées** (défense reine), ORM utilisés correctement, validation par allowlist, moindre privilège du compte base, désactivation des messages d'erreur détaillés.

⚠️ **Erreur fréquente** — « Échapper » manuellement les caractères au lieu de paramétrer : fragile et contournable. Le paramétrage sépare structurellement code et données.

🎯 **À retenir** — SQLi = données traitées comme du SQL. Les requêtes paramétrées éliminent la racine du problème ; le moindre privilège limite l'impact résiduel.


## Chapitre 93 — Union-based SQL injection

SQLi exploitant l'opérateur d'union pour *ajouter* des résultats issus d'autres tables à la réponse légitime. Quand la réponse affiche le résultat d'une requête, l'attaquant fusionne un second jeu de données (d'autres tables/colonnes) au résultat affiché.

La page a été conçue pour afficher des lignes provenant d'une table. L'attaquant n'invente pas un nouvel affichage, il fait passer d'autres lignes dans celui qui existe. C'est la variante la plus rapide pour lui, et l'une des plus visibles pour le défenseur : la taille des réponses change, et des colonnes contiennent soudain des données qui n'ont rien à y faire.

🔧 **Exemple** — Une page listant des produits laisse l'attaquant adjoindre, à la liste affichée, des données provenant d'une autre table.

**Où la ranger.** SQLi (chapitre 92), variante « in-band » (résultats directement visibles). Formes rencontrées : selon le nombre/type de colonnes à aligner, selon les données ciblées (identifiants, autres tables).

**Conséquences possibles :** extraction directe et rapide de données arbitraires de la base.

**Signaux à surveiller :** mots-clés d'union dans les paramètres, réponses contenant des données inattendues, erreurs de nombre de colonnes.

🛡️ **Comment s'en protéger** — Identiques à la SQLi (paramétrage, allowlist, moindre privilège) ; ne jamais refléter des résultats de requêtes construites par concaténation.

⚠️ **Erreur fréquente** — Croire qu'afficher « peu de colonnes » protège : l'attaquant aligne ce qu'il faut.

🎯 **À retenir** — L'union-based est la SQLi la plus directe quand les résultats sont affichés. Paramétrer la requête supprime le vecteur.


## Chapitre 94 — Error-based SQL injection

SQLi où les *messages d'erreur* de la base révèlent des données ou la structure. L'attaquant provoque des erreurs dont le contenu (renvoyé à l'utilisateur) divulgue des informations (noms de tables, valeurs).

Un message d'erreur détaillé rend service au développeur pendant la mise au point. En production, il devient une réponse adressée à l'attaquant. Il faut séparer les deux publics : le visiteur lit « Une erreur est survenue, référence 4821 », et l'équipe retrouve le détail complet dans ses journaux à cette même référence.

🔧 **Exemple** — Une requête mal formée renvoie un message technique détaillé contenant un fragment de donnée de la base.

**Où la ranger.** SQLi in-band (chapitre 92). Formes rencontrées : selon le SGBD et les fonctions d'erreur exploitées.

**Conséquences possibles :** extraction de données et cartographie de la base, reconnaissance facilitée.

**Signaux à surveiller :** messages d'erreur SQL exposés, pics d'erreurs base, motifs d'injection.

🛡️ **Comment s'en protéger** — Paramétrage, **messages d'erreur génériques** en production (pas de détail technique), journalisation côté serveur uniquement, moindre privilège.

⚠️ **Erreur fréquente** — Laisser les traces d'erreur détaillées en production : c'est à la fois une fuite d'information (chapitre 69) et un facilitateur de SQLi.

🎯 **À retenir** — Les erreurs verbeuses transforment une SQLi en extraction facile. Génériciser les erreurs et paramétrer.


## Chapitre 95 — Boolean-based blind SQL injection

SQLi « à l'aveugle » où l'attaquant déduit l'information à partir de réponses *différentes selon une condition vraie/fausse*, sans voir les données. L'application ne renvoie pas les données ni les erreurs, mais son comportement (page différente, présence/absence d'un élément) change selon que la condition injectée est vraie ou fausse — permettant une extraction bit à bit.

Pensez au jeu des vingt questions, dans lequel on devine un objet par oui ou par non. Chaque réponse apporte très peu, mais un programme pose des milliers de questions sans se lasser. L'absence de données affichées ne prouve donc pas que rien ne sort. Dans les journaux, la répétition de demandes presque identiques constitue le meilleur indice.

🔧 **Exemple** — Selon qu'une condition injectée est vraie ou fausse, la page affiche « trouvé » ou « non trouvé » ; l'attaquant reconstitue l'information question après question.

**Où la ranger.** SQLi inférentielle/blind (chapitre 92). Formes rencontrées : selon le signal observable (contenu, code de statut, longueur).

**Conséquences possibles :** extraction de données (plus lente mais fiable), même sans affichage direct.

**Signaux à surveiller :** volume anormal de requêtes quasi identiques variant un paramètre, motifs d'inférence, sans limitation de débit.

🛡️ **Comment s'en protéger** — Paramétrage, réponses uniformes, **limitation de débit** (chapitre 79), détection d'anomalies, moindre privilège.

⚠️ **Erreur fréquente** — Croire qu'« aucune donnée affichée » protège : l'inférence suffit à tout extraire.

🎯 **À retenir** — L'absence d'affichage ne protège pas : le comportement de l'app suffit à fuiter. Paramétrer et limiter le débit.


## Chapitre 96 — Time-based blind SQL injection

SQLi à l'aveugle où l'information se déduit du *temps de réponse* (réponse retardée si la condition est vraie). Quand ni les données ni le comportement ne diffèrent, l'attaquant injecte une condition qui *retarde* la réponse selon vrai/faux, et mesure le délai.

Aucun texte ne change à l'écran : seule la durée parle. Pour l'équipe d'exploitation, l'attaque ressemble d'abord à une lenteur de la base. Une hausse du temps de réponse concentrée sur une seule page, avec des valeurs étonnamment régulières, mérite d'être transmise à la sécurité avant d'ajouter de la puissance au serveur.

🔧 **Exemple** — Une réponse qui arrive « lentement » quand une condition est vraie, et « vite » sinon, révèle l'information par chronométrage.

**Où la ranger.** SQLi inférentielle/blind (chapitre 92). Formes rencontrées : selon les fonctions de temporisation du SGBD.

**Conséquences possibles :** extraction de données, plus lente encore, mais possible sans aucun retour visible.

**Signaux à surveiller :** requêtes provoquant des délais anormaux et répétitifs, charge inhabituelle, absence de limitation.

🛡️ **Comment s'en protéger** — Paramétrage, limitation de débit, time-outs de requêtes, détection d'anomalies, moindre privilège.

⚠️ **Erreur fréquente** — Ignorer les requêtes « lentes » répétées : ce sont des signaux d'inférence temporelle.

🎯 **À retenir** — Même le *temps de réponse* fuit de l'information. Paramétrer, limiter le débit et surveiller les délais anormaux.


## Chapitre 97 — Out-of-band SQL injection

SQLi où les données sont exfiltrées par un *canal différent* (souvent une requête réseau sortante, ex. DNS/HTTP) plutôt que dans la réponse. Quand l'inférence est trop lente ou impossible, l'attaquant fait *émettre* à la base une requête réseau contenant la donnée, vers un serveur qu'il contrôle.

La réponse ne revient pas par la porte où la question est entrée. Le serveur de base de données contacte lui-même l'extérieur, et la donnée voyage dans cet appel. Une règle de bon sens suffit à fermer cette voie, même si la faille subsiste : une base de données n'a presque jamais besoin de joindre Internet.

🔧 **Exemple** — La base est amenée à effectuer une résolution de nom incluant une donnée, captée par l'attaquant côté serveur DNS.

**Où la ranger.** SQLi (chapitre 92), variante hors-bande. Formes rencontrées : via résolution DNS, via requêtes HTTP sortantes, selon les capacités du SGBD.

**Conséquences possibles :** exfiltration efficace, même sans retour applicatif.

**Signaux à surveiller :** flux réseau sortants inattendus depuis le serveur de base (DNS/HTTP), corrélation avec des paramètres suspects.

🛡️ **Comment s'en protéger** — Paramétrage, **filtrage sortant** (la base ne doit pas initier de trafic Internet), durcissement du SGBD, moindre privilège, segmentation.

⚠️ **Erreur fréquente** — Autoriser les serveurs de base à émettre du trafic sortant arbitraire.

🎯 **À retenir** — Couper le trafic sortant des serveurs de base neutralise l'exfiltration hors-bande. Paramétrer reste la base.


## Chapitre 98 — Second-order SQL injection

SQLi où la donnée malveillante est *stockée* d'abord, puis exécutée *plus tard* lorsqu'elle est réutilisée dans une requête. L'entrée passe les contrôles à la saisie (elle est juste stockée), mais une fonctionnalité ultérieure la réinjecte dans une requête sans paramétrage — l'injection se déclenche en différé.

L'erreur vient d'une idée apparemment raisonnable : « cette valeur sort de notre propre base, elle est donc sûre ». Elle a pourtant été écrite par un visiteur trois mois plus tôt. La donnée ne devient pas fiable en dormant dans une table. La requête paramétrée doit être utilisée partout, y compris dans les traitements de nuit que personne n'associe au site web.

🔧 **Exemple** — Une valeur enregistrée dans un profil est ensuite intégrée telle quelle à une requête lors d'un traitement administratif ultérieur.

**Où la ranger.** SQLi (chapitre 92), différée. Formes rencontrées : via champs de profil réutilisés, via traitements par lots, via fonctions d'export/reporting.

**Conséquences possibles :** identiques à la SQLi, mais plus furtifs (découplage saisie/exécution).

**Signaux à surveiller :** difficile : nécessite de tracer le flux des données stockées vers les requêtes ; revue de code, tests ciblés.

🛡️ **Comment s'en protéger** — Paramétrer *toutes* les requêtes, y compris celles utilisant des données « déjà en base » ; ne jamais considérer une donnée stockée comme fiable (frontière de confiance — chapitre 80).

⚠️ **Erreur fréquente** — Assainir à l'entrée puis traiter la donnée stockée comme sûre lors d'une réutilisation ultérieure.

🎯 **À retenir** — Une donnée stockée n'est pas une donnée sûre : paramétrer partout, même en réutilisant des valeurs internes.


## Chapitre 99 — NoSQL injection

Injection ciblant les bases *NoSQL* (documents, clés-valeurs), manipulant la structure des requêtes/opérateurs. Les requêtes NoSQL sont souvent des structures (objets/JSON) ; injecter des opérateurs ou altérer la structure modifie la logique (par ex. transformer une égalité en condition toujours vraie).

Changer de base ne change pas le principe. Le développeur attendait un mot, il reçoit une petite structure que la base comprend comme une condition. Vérifier le type avant toute autre chose bloque l'essentiel des cas : un nom d'utilisateur est une chaîne de caractères, et rien d'autre ne doit être accepté.

🔧 **Exemple** — Un filtre d'authentification attend une valeur simple ; recevoir une structure d'opérateur le rend toujours satisfait, contournant la vérification.

**Où la ranger.** Injection (chapitre 64), variante NoSQL. CWE-943. Formes rencontrées : injection d'opérateurs, injection par type (passer un objet là où une chaîne est attendue), injection dans des fonctions d'évaluation côté base.

**Conséquences possibles :** contournement d'authentification, accès/altération de données, parfois exécution côté base.

**Signaux à surveiller :** types inattendus dans les paramètres (objets au lieu de chaînes), opérateurs dans les entrées, requêtes anormales.

🛡️ **Comment s'en protéger** — Validation stricte de type et de schéma, requêtes paramétrées propres au moteur, refus des structures non attendues, moindre privilège, éviter l'évaluation dynamique côté base.

⚠️ **Erreur fréquente** — Croire que « NoSQL = pas d'injection ». Le principe d'injection demeure, sous une autre forme.

🎯 **À retenir** — NoSQL n'immunise pas contre l'injection : valider type et schéma, et n'accepter que des structures attendues.


## Chapitre 100 — Command injection

Injection où une entrée non fiable est insérée dans une *commande système* exécutée par le serveur. L'application appelle le système d'exploitation en concaténant des données utilisateur ; l'attaquant ajoute des commandes exécutées avec les droits du processus.

Le système d'exploitation obéit à celui qui parle, sans demander d'où vient le texte. La solution la plus sûre n'est pas de filtrer les caractères dangereux, une liste que l'on oublie toujours de compléter. Elle consiste à ne pas passer par l'interpréteur : les langages modernes savent lancer un programme en lui remettant ses arguments séparément, ou accomplir la tâche eux-mêmes.

🔧 **Exemple** — Une fonctionnalité « ping » qui passe une adresse fournie à une commande système permet, si concaténée sans contrôle, d'enchaîner une autre commande.

**Où la ranger.** Injection (chapitre 64). CWE-78. Formes rencontrées : injection directe, injection « aveugle » (sans retour), injection d'arguments (argument injection).

**Conséquences possibles :** exécution de code sur le serveur (RCE), compromission complète, pivot vers le réseau.

**Signaux à surveiller :** caractères de chaînage/échappement dans les paramètres, processus enfants inattendus, alertes EDR sur le serveur, trafic sortant anormal.

🛡️ **Comment s'en protéger** — Éviter d'appeler le shell ; utiliser des **API directes** sans interpréteur ; si nécessaire, passer des arguments via des API sûres (pas de concaténation), allowlist stricte, moindre privilège du processus.

⚠️ **Erreur fréquente** — « Échapper » la chaîne de commande : approche fragile. Le mieux est de *ne pas* passer par un shell.

🎯 **À retenir** — La command injection donne souvent un RCE direct : éviter le shell et n'utiliser que des API paramétrées avec moindre privilège.


## Chapitre 101 — LDAP injection

Injection ciblant les requêtes *LDAP* (annuaires), altérant les filtres de recherche/authentification. Construction de filtres LDAP par concaténation ; l'attaquant injecte de la syntaxe de filtre pour modifier la logique (contourner une authentification, élargir une recherche).

L'annuaire répond à des filtres, avec ses propres parenthèses et ses propres jokers. Le risque ne se limite pas à la connexion. Un champ de recherche d'employés mal protégé peut livrer l'organigramme complet, avec les numéros et les groupes, ce qui constitue un excellent point de départ pour un hameçonnage ciblé.

🔧 **Exemple** — Un filtre d'authentification construit avec l'entrée utilisateur peut être transformé en condition trop permissive.

**Où la ranger.** Injection (chapitre 64). CWE-90. Formes rencontrées : injection dans le filtre de recherche, injection dans le DN, contournement d'authentification.

**Conséquences possibles :** contournement d'authentification, divulgation d'entrées d'annuaire, élévation.

**Signaux à surveiller :** caractères spéciaux LDAP dans les entrées, recherches anormalement larges, motifs d'injection.

🛡️ **Comment s'en protéger** — Échappement LDAP via API dédiées, validation par allowlist, requêtes paramétrées, moindre privilège du compte de liaison.

⚠️ **Erreur fréquente** — Réutiliser des entrées utilisateur directement dans des filtres LDAP de connexion.

🎯 **À retenir** — L'annuaire LDAP est, lui aussi, un interpréteur : échapper via API dédiée et valider en allowlist.


## Chapitre 102 — XPath injection

Injection ciblant les requêtes *XPath* sur des documents XML. Construction de requêtes XPath par concaténation ; l'attaquant modifie l'expression pour accéder à des nœuds non prévus ou contourner une condition.

Cette forme est devenue rare, parce que peu d'applications gardent encore leurs comptes dans un fichier XML. Elle survit dans des équipements et des logiciels anciens, ceux que l'on audite le moins. Un détail aggrave la situation : un document XML n'a généralement pas de droits par utilisateur. Celui qui contourne la condition peut souvent lire tout le document.

🔧 **Exemple** — Une authentification stockée en XML, interrogée par XPath construit avec l'entrée, peut voir sa condition contournée.

**Où la ranger.** Injection (chapitre 64). CWE-643. Formes rencontrées : XPath injection classique, « blind » (inférentielle, comme la SQLi aveugle).

**Conséquences possibles :** contournement d'authentification, lecture de données XML non autorisées.

**Signaux à surveiller :** caractères de syntaxe XPath dans les entrées, accès anormaux, motifs d'injection.

🛡️ **Comment s'en protéger** — Requêtes XPath paramétrées, échappement via API, validation, éviter de stocker des données sensibles d'authentification en XML interrogé dynamiquement.

⚠️ **Erreur fréquente** — Considérer le XML comme « inerte » : interrogé par XPath concaténé, il est injectable.

🎯 **À retenir** — XPath est un interpréteur de plus : paramétrer et valider, comme pour toute injection.


## Chapitre 103 — SSTI (Server-Side Template Injection)

Injection dans un *moteur de templates* côté serveur, où l'entrée est évaluée comme expression de template. Quand une entrée utilisateur est insérée dans un template *interprété* (au lieu d'être passée en donnée), l'attaquant peut exécuter des expressions du moteur, menant souvent à l'exécution de code serveur.

Le modèle est une lettre à trous. L'application doit remplir les trous, jamais laisser le visiteur écrire la lettre. La confusion apparaît souvent avec les outils de campagne ou de facture, dont on veut rendre les textes « personnalisables ». Si des utilisateurs doivent vraiment écrire leurs modèles, on choisit un langage volontairement pauvre, incapable d'appeler le système.

🔧 **Exemple** — Un message d'e-mail personnalisé qui insère directement une entrée dans le template fait évaluer une expression au lieu de l'afficher comme texte.

**Où la ranger.** Injection (chapitre 64). CWE-1336. Formes rencontrées : selon le moteur de template ; du simple accès d'objets à l'exécution de code (RCE) selon les capacités exposées.

**Conséquences possibles :** de la fuite d'information jusqu'au RCE, selon le moteur et le bac à sable.

**Signaux à surveiller :** expressions de template dans les entrées, comportements d'évaluation inattendus, alertes serveur/EDR.

🛡️ **Comment s'en protéger** — Ne jamais insérer d'entrée utilisateur *dans la structure* d'un template ; passer les données en *contexte* (variables), pas en template ; bacs à sable, moteurs logic-less, validation.

⚠️ **Erreur fréquente** — Construire dynamiquement des templates à partir d'entrées « pour la personnalisation ».

🎯 **À retenir** — Le SSTI mène souvent au RCE : les données doivent *alimenter* un template, jamais *le constituer*.


## Chapitre 104 — XXE (XML External Entity)

Attaque exploitant le traitement des *entités externes* XML par un analyseur mal configuré. Un parser XML qui résout les entités externes peut être amené à lire des fichiers locaux, effectuer des requêtes réseau (SSRF), ou subir un déni de service (expansion d'entités).

Le format XML possède une fonction ancienne : remplacer un mot par le contenu d'un fichier. Très peu de développeurs l'utilisent, beaucoup d'analyseurs l'ont longtemps activée. Le document importé demande donc poliment un fichier du serveur, et celui-ci le fournit. Désactiver la fonction ne prive personne, ce qui en fait une correction idéale. Pensez aussi aux formats bureautiques, qui contiennent du XML sans le dire.

🔧 **Exemple** — Un import de document XML déclenche, via une entité externe, la lecture d'un fichier du serveur renvoyé dans la réponse.

**Où la ranger.** Erreurs de parsing (chapitre 75) / injection. CWE-611. Formes rencontrées : XXE en lecture de fichier, XXE-vers-SSRF, XXE aveugle (out-of-band), « billion laughs » (DoS par expansion).

**Conséquences possibles :** lecture de fichiers sensibles, SSRF, déni de service, exfiltration hors-bande.

**Signaux à surveiller :** déclarations d'entités/DOCTYPE dans les entrées XML, accès fichiers/réseau anormaux depuis le parser.

🛡️ **Comment s'en protéger** — **Désactiver les entités externes et le DOCTYPE** dans les parsers XML, utiliser des configurations sûres par défaut, préférer des formats plus simples, limiter tailles/profondeur.

⚠️ **Erreur fréquente** — Utiliser un parser XML aux réglages par défaut historiquement permissifs.

🎯 **À retenir** — XXE = parser XML trop permissif. Désactiver entités externes et DOCTYPE règle l'essentiel.


## Chapitre 105 — SSRF (Server-Side Request Forgery)

Attaque où le serveur est *manipulé pour émettre des requêtes* vers des destinations choisies par l'attaquant. Une fonctionnalité qui récupère une ressource à partir d'une URL fournie peut être détournée pour atteindre des cibles internes (services privés, métadonnées cloud) non accessibles directement.

Le serveur devient un coursier que l'on envoie où l'on veut. Il possède un badge que l'attaquant n'a pas : il se trouve à l'intérieur. Vérifier l'adresse saisie ne suffit pas toujours, car un nom peut désigner une machine interne, ou changer de destination entre le contrôle et l'appel. La décision doit porter sur l'adresse finalement jointe, avec une liste de destinations autorisées. En 2025, l'OWASP a rangé cette famille dans le contrôle d'accès.[^owasp25-3]

🔧 **Exemple** — Une fonction « prévisualiser une URL » est dirigée vers un service interne normalement inaccessible depuis l'extérieur.

**Où la ranger.** Falsification de requêtes côté serveur, rattachée depuis 2025 au contrôle d'accès cassé dans le Top 10 de l'OWASP (CWE-918). Formes rencontrées : SSRF classique (réponse visible), blind (106), vers métadonnées cloud (107), via parser d'URL, via redirection ouverte (pivot), DNS rebinding.

**Conséquences possibles :** accès à des services internes, vol de secrets cloud (via métadonnées), cartographie interne, pivot, parfois RCE indirect.

**Signaux à surveiller :** requêtes sortantes du serveur vers des cibles internes/inhabituelles, accès au service de métadonnées, URL suspectes en paramètre.

🛡️ **Comment s'en protéger** — Allowlist stricte des destinations, interdiction des plages internes et du service de métadonnées, validation/normalisation d'URL, **filtrage sortant**, durcissement du service de métadonnées (cloud).

⚠️ **Erreur fréquente** — Filtrer par blocklist d'IP : contournable (redirections, encodages, rebinding DNS, IPv6). Préférer l'allowlist.

🎯 **À retenir** — SSRF = le serveur devient le proxy de l'attaquant vers l'interne. Allowlist des destinations + blocage des métadonnées + filtrage sortant.


## Chapitre 106 — Blind SSRF

SSRF où l'attaquant *ne voit pas* la réponse, mais confirme/agit via des canaux indirects. Même sans retour, le serveur peut être amené à atteindre des cibles internes ; l'attaquant détecte le succès par des signaux hors-bande (résolution DNS, requête reçue) et déclenche des effets.

L'attaquant ne voit rien, mais il apprend. La demande est-elle partie ? A-t-elle duré longtemps ? Un service interne existe-t-il à cette adresse ? Pièce par pièce, il dessine la carte du réseau. Dans vos journaux de sortie, un serveur d'application qui contacte soudain des domaines inconnus vaut une alerte, même si aucune donnée n'a été affichée.

🔧 **Exemple** — Une fonction de récupération d'URL, dont la réponse n'est pas affichée, provoque néanmoins une requête observable côté attaquant, prouvant l'accès interne.

**Où la ranger.** SSRF (chapitre 105). Formes rencontrées : détection via DNS/HTTP hors-bande, exploitation d'effets de bord internes.

**Conséquences possibles :** cartographie interne, déclenchement d'actions, vol de secrets via cibles connues, même sans retour direct.

**Signaux à surveiller :** trafic sortant inattendu, résolutions DNS anormales, corrélation avec des paramètres URL.

🛡️ **Comment s'en protéger** — Identiques à la SSRF : allowlist, blocage interne/métadonnées, filtrage sortant, normalisation d'URL.

⚠️ **Erreur fréquente** — Penser qu'« absence de réponse affichée » signifie « pas exploitable ».

🎯 **À retenir** — Le blind SSRF est exploitable sans retour : les mêmes défenses (allowlist + filtrage sortant) s'appliquent.


## Chapitre 107 — SSRF vers métadonnées cloud

SSRF visant le *service de métadonnées* des environnements cloud, qui peut exposer des identifiants temporaires. Les instances cloud disposent d'un point interne fournissant configuration et *crédentiels temporaires* ; un SSRF qui l'atteint peut récupérer ces secrets et usurper le rôle de l'instance.

En 2019, l'affaire Capital One a fait connaître ce scénario : une faiblesse web a permis d'obtenir les identifiants d'une machine cloud, puis les données d'environ cent millions de personnes aux États-Unis. Le mur percé était celui de l'application, mais l'ampleur venait des droits de la machine. Deux réglages auraient réduit l'affaire : exiger le mode renforcé des métadonnées et limiter ce rôle à ses seuls fichiers.

🔧 **Exemple** — Une fonctionnalité serveur récupérant une URL est dirigée vers l'adresse interne de métadonnées, exposant des identifiants de rôle.

**Où la ranger.** SSRF (chapitre 105), cas cloud à fort impact. Formes rencontrées : selon le fournisseur et la version du service de métadonnées (les versions renforcées exigent une étape supplémentaire).

**Conséquences possibles :** vol d'identifiants cloud, élévation et mouvement latéral dans le cloud, accès aux ressources (stockage, bases).

**Signaux à surveiller :** accès au point de métadonnées depuis un composant qui ne devrait pas, usage anormal d'identifiants de rôle.

🛡️ **Comment s'en protéger** — Versions renforcées du service de métadonnées, blocage explicite de cette adresse depuis les applications, moindre privilège des rôles d'instance, allowlist SSRF.

⚠️ **Erreur fréquente** — Laisser le service de métadonnées en version permissive et les rôles d'instance surprivilégiés.

🎯 **À retenir** — Le SSRF vers métadonnées transforme une faille web en vol d'identifiants cloud : durcir le service de métadonnées et appliquer le moindre privilège aux rôles.


## Chapitre 108 — File inclusion (vue d'ensemble)

Attaques amenant l'application à *inclure/charger un fichier* contrôlé par l'attaquant. Une application qui choisit dynamiquement un fichier à inclure à partir d'une entrée peut être détournée pour charger un fichier local sensible (LFI) ou distant (RFI).

L'application voulait choisir entre « accueil » et « contact ». Elle a laissé l'internaute écrire le nom du fichier. La correction ne consiste pas à interdire les noms inquiétants, mais à ne plus demander de nom : le visiteur envoie « 1 » ou « 2 », et le serveur sait à quel fichier cela correspond.

🔧 **Exemple** — Un paramètre « page » utilisé pour inclure un fichier permet, mal contrôlé, de désigner un autre fichier que ceux prévus.

**Où la ranger.** Accès aux fichiers / injection de chemin. CWE-98, CWE-22. Formes rencontrées : LFI (109), RFI (110), path traversal (111) comme mécanisme sous-jacent.

**Conséquences possibles :** lecture de fichiers sensibles, parfois exécution de code (selon le type de fichier inclus), divulgation de configuration/secrets.

**Signaux à surveiller :** séquences de traversée et chemins inhabituels en paramètre, accès fichiers anormaux.

🛡️ **Comment s'en protéger** — Ne pas construire de chemins/inclusions à partir d'entrées ; allowlist d'identifiants mappés à des fichiers fixes ; désactiver l'inclusion distante ; moindre privilège.

⚠️ **Erreur fréquente** — Filtrer naïvement les « ../ » : de multiples encodages contournent. Préférer l'allowlist mappée.

🎯 **À retenir** — Ne jamais dériver un chemin de fichier d'une entrée libre : mapper des identifiants vers des fichiers prédéfinis.


## Chapitre 109 — LFI (Local File Inclusion)

Inclusion d'un *fichier local* du serveur choisi par l'attaquant. L'application inclut un fichier dont le chemin dépend d'une entrée ; l'attaquant désigne des fichiers sensibles locaux (configuration, logs).

Un fichier de configuration semble moins précieux qu'une base de clients. Il contient pourtant souvent le mot de passe de cette base. La lecture d'un seul fichier ouvre ainsi une seconde porte. Après une telle faille, on ne se contente pas de corriger la page : on change tous les secrets que le serveur pouvait lire.

🔧 **Exemple** — Un paramètre de langue utilisé pour inclure un fichier de traduction est détourné pour pointer vers un fichier de configuration.

**Où la ranger.** File inclusion (chapitre 108). Formes rencontrées : lecture de fichiers sensibles ; dans certains contextes, chaînage vers exécution (par ex. via fichiers contrôlés ailleurs).

**Conséquences possibles :** divulgation de configuration/secrets, reconnaissance, parfois exécution indirecte.

**Signaux à surveiller :** chemins de traversée, accès à des fichiers hors du répertoire prévu.

🛡️ **Comment s'en protéger** — Allowlist mappée, base path verrouillée, désactivation des wrappers dangereux, moindre privilège, normalisation des chemins.

⚠️ **Erreur fréquente** — Concaténer une entrée à un chemin de base sans normalisation ni allowlist.

🎯 **À retenir** — LFI = inclure un fichier local non prévu. Allowlist mappée et base path verrouillée.


## Chapitre 110 — RFI (Remote File Inclusion)

Inclusion d'un fichier *distant* (hébergé par l'attaquant), souvent menant à l'exécution de code. Une configuration permettant l'inclusion d'une ressource distante laisse l'attaquant faire charger et exécuter un fichier qu'il contrôle.

Cette variante a beaucoup reculé, car les langages modernes refusent par défaut d'inclure un fichier distant. On la rencontre surtout sur de vieux sites jamais mis à jour. Elle donne immédiatement le contrôle du serveur, puisque l'on fait exécuter son propre code. Un site que plus personne n'entretient devrait être converti en pages statiques ou retiré.

🔧 **Exemple** — Un paramètre d'inclusion accepte une URL externe, faisant charger un contenu distant par le serveur.

**Où la ranger.** File inclusion (chapitre 108). Formes rencontrées : selon la techno et la configuration autorisant l'inclusion distante.

**Conséquences possibles :** exécution de code à distance (souvent), compromission du serveur.

**Signaux à surveiller :** URL externes en paramètre d'inclusion, trafic sortant inattendu, exécution anormale.

🛡️ **Comment s'en protéger** — **Désactiver l'inclusion distante**, allowlist locale stricte, moindre privilège, filtrage sortant.

⚠️ **Erreur fréquente** — Laisser activées des options d'inclusion d'URL distantes.

🎯 **À retenir** — RFI mène souvent au RCE : désactiver toute inclusion distante.


## Chapitre 111 — Path traversal / Directory traversal

Accès à des fichiers/répertoires *hors du dossier prévu* en manipulant le chemin. En insérant des séquences de remontée de répertoire (et leurs encodages), l'attaquant « sort » du dossier autorisé pour atteindre d'autres fichiers.

Les deux points qui remontent d'un dossier peuvent s'écrire de nombreuses manières. Chercher la suite de caractères interdite revient donc à courir après des déguisements. La méthode solide calcule d'abord le chemin définitif, puis vérifie qu'il se trouve encore dans le dossier permis. On contrôle l'arrivée, pas le trajet.

🔧 **Exemple** — Un paramètre de nom de fichier de téléchargement, mal contrôlé, désigne un fichier situé en dehors du répertoire public.

**Où la ranger.** Accès aux fichiers (CWE-22). Mécanisme sous-jacent du LFI et de nombreux abus de fichiers. Formes rencontrées : traversée en lecture, en écriture, via encodages multiples, via chemins absolus.

**Conséquences possibles :** lecture/écriture arbitraire de fichiers, divulgation de secrets, parfois exécution.

**Signaux à surveiller :** séquences de traversée et encodages suspects, accès hors périmètre.

🛡️ **Comment s'en protéger** — Normalisation puis vérification que le chemin résolu reste dans le répertoire autorisé, allowlist de noms, refus des chemins absolus/relatifs, moindre privilège.

⚠️ **Erreur fréquente** — Filtrer « ../ » en surface sans normaliser : les variantes encodées passent.

🎯 **À retenir** — Toujours *normaliser puis vérifier l'appartenance* du chemin résolu au dossier autorisé.


## Chapitre 112 — Unrestricted file upload

Upload de fichiers insuffisamment contrôlé, permettant de déposer un fichier dangereux (ex. webshell) ou abusif. L'application accepte un fichier sans vérifier type réel, contenu et emplacement de stockage/service ; un fichier exécutable ou actif peut alors être déposé puis déclenché.

Trois questions se posent dans l'ordre. Ce fichier est-il réellement ce qu'il prétend être ? Où va-t-on le ranger ? Que fera le serveur si quelqu'un l'ouvre ? La troisième est la plus importante. Un fichier dangereux, stocké dans un espace où rien ne s'exécute et servi depuis un autre domaine, perd l'essentiel de son pouvoir.

🔧 **Exemple** — Un formulaire d'avatar acceptant tout fichier, servi ensuite depuis le domaine principal, permet de déposer un fichier actif déclenché par sa simple consultation.

**Où la ranger.** Accès aux fichiers / exécution. CWE-434. Formes rencontrées : upload de webshell, contournement d'extension/type MIME (MIME confusion), upload de SVG/HTML actif (XSS — chapitre 91), écrasement de fichiers, archive abusive (Zip Slip — chapitre 113).

**Conséquences possibles :** exécution de code serveur (webshell), XSS stocké, déni de service (gros fichiers), écrasement de fichiers critiques.

**Signaux à surveiller :** types/extensions inattendus, fichiers actifs uploadés, accès ultérieurs à ces fichiers, alertes EDR.

🛡️ **Comment s'en protéger** — Validation du *type réel* (pas seulement l'extension), renommage, stockage **hors webroot** ou sur domaine isolé sans exécution, `Content-Disposition`, taille limitée, analyse antivirus, moindre privilège.

⚠️ **Erreur fréquente** — Se fier à l'extension ou au type MIME déclaré par le client (tous deux falsifiables).

🎯 **À retenir** — Un upload mal maîtrisé peut donner un RCE. Valider le contenu réel, stocker hors zone exécutable, servir depuis un domaine isolé.


## Chapitre 113 — Zip Slip (archive extraction abuse)

Attaque où l'*extraction d'une archive* écrit des fichiers hors du répertoire cible via des chemins malveillants dans l'archive. Les entrées d'une archive peuvent contenir des chemins de traversée ; une extraction qui ne valide pas les destinations écrit des fichiers ailleurs (écrasement de fichiers système/config).

L'archive ressemble à un colis dont l'une des étiquettes porterait « à poser dans le bureau du directeur ». L'outil d'extraction obéit à l'étiquette. L'erreur se cache souvent dans une bibliothèque, si bien que le développeur croit avoir bien fait. Vérifiez que chaque fichier extrait arrive dans le dossier choisi, et fixez une taille maximale pour éviter l'archive minuscule qui se déplie en téraoctets.

🔧 **Exemple** — Une archive importée contient une entrée dont le chemin remonte hors du dossier d'extraction prévu, visant à écraser un fichier sensible.

**Où la ranger.** Path traversal (chapitre 111) appliqué aux archives. Formes rencontrées : selon le format d'archive et le lien symbolique éventuel.

**Conséquences possibles :** écrasement de fichiers critiques, parfois exécution de code, compromission.

**Signaux à surveiller :** chemins de traversée dans les entrées d'archive, écritures hors du dossier d'extraction.

🛡️ **Comment s'en protéger** — Valider chaque destination (chemin résolu dans le dossier cible), refuser les chemins absolus/traversants, ignorer les liens symboliques, bibliothèques d'extraction sûres, moindre privilège.

⚠️ **Erreur fréquente** — Extraire une archive en faisant confiance aux chemins qu'elle contient.

🎯 **À retenir** — Toute extraction d'archive doit valider la destination de chaque entrée, comme un path traversal.


## Chapitre 114 — Insecure deserialization

Reconstruction d'objets à partir de données sérialisées non fiables, menant à l'altération du comportement ou à l'exécution de code. Désérialiser des données contrôlées par l'attaquant peut instancier des objets et déclencher des « chaînes de gadgets » aboutissant à l'exécution de code, surtout avec des formats binaires riches.

Sérialiser, c'est démonter un meuble pour le mettre dans un carton. Désérialiser, c'est le remonter en suivant la notice jointe. Si l'attaquant a réécrit la notice, le monteur suit ses instructions. C'est pourquoi le problème ne tient pas au contenu apparent des données, mais au fait que leur lecture déclenche des actions. Un format simple, qui ne transporte que des valeurs, évite presque tout.

🔧 **Exemple** — Un jeton d'état sérialisé, modifié par l'attaquant, est désérialisé côté serveur et altère l'exécution.

**Où la ranger.** Désérialisation (chapitre 74) ; OWASP « Software or Data Integrity Failures », A08 de l'édition 2025. CWE-502. Formes rencontrées : RCE par chaînes de gadgets, manipulation d'objets/état, déni de service.

**Conséquences possibles :** RCE (fréquent), élévation, contournement de logique, DoS.

**Signaux à surveiller :** données sérialisées modifiées, comportements d'instanciation anormaux, alertes EDR.

🛡️ **Comment s'en protéger** — Ne pas désérialiser de données non fiables ; formats de données simples (sans types/objets) ; signer/chiffrer les données sérialisées ; allowlist de classes ; mises à jour.

⚠️ **Erreur fréquente** — Transmettre au client des objets sérialisés « pour l'état » puis les désérialiser en confiance.

🎯 **À retenir** — Désérialiser une entrée non fiable = exécuter potentiellement du code étranger. Éviter, ou signer/typer strictement.


## Chapitre 115 — CSRF (Cross-Site Request Forgery)

Attaque forçant le navigateur d'une victime *authentifiée* à émettre une requête non voulue vers une application de confiance. Le navigateur joint automatiquement les cookies de session ; un site malveillant déclenche une requête vers l'application cible, qui l'exécute en croyant qu'elle vient de l'utilisateur.

Le navigateur joint automatiquement le cookie à chaque demande, comme un badge resté accroché à la veste. Une page étrangère peut donc provoquer une action, sans pouvoir en lire le résultat. Les navigateurs récents limitent ce comportement par défaut, ce qui a fait reculer l'attaque. Le jeton anti-CSRF demeure utile pour les actions sensibles, car toutes les configurations ne bénéficient pas de cette protection.

🔧 **Exemple** — Une page piégée provoque, à l'insu de la victime connectée, une requête de modification de paramètre sur le site cible.

**Où la ranger.** Falsification de requêtes côté client / abus de confiance de session. CWE-352. Formes rencontrées : CSRF sur actions sensibles (changement d'e-mail, virement), login CSRF, CSRF sur API selon la gestion des jetons.

**Conséquences possibles :** actions non autorisées au nom de la victime (modification de compte, transactions), parfois prise de contrôle.

**Signaux à surveiller :** requêtes sensibles sans jeton anti-CSRF valide, référents/origines incohérents, schémas inhabituels.

🛡️ **Comment s'en protéger** — **Jetons anti-CSRF**, cookies `SameSite`, vérification d'origine, ré-authentification pour les actions sensibles, éviter les actions à effet de bord en GET.

⚠️ **Erreur fréquente** — Croire que HTTPS ou l'authentification protègent du CSRF : ils ne le font pas (la requête « semble » légitime).

🎯 **À retenir** — CSRF abuse de la session de la victime : jetons anti-CSRF + `SameSite` + vérification d'origine sont la parade.


## Chapitre 116 — Clickjacking

Tromper l'utilisateur pour qu'il clique sur un élément invisible/déguisé, déclenchant une action non voulue. L'attaquant superpose (souvent via une iframe) le site cible sous une page leurre transparente, de sorte que les clics de la victime atterrissent sur le site cible.

La victime voit un jeu et clique au bon endroit. Le vrai bouton, invisible, se trouve juste au-dessus. Rien n'a été volé : on lui a emprunté son geste. Un simple en-tête interdit à d'autres sites d'afficher la page dans un cadre et règle la question. Pour un virement ou une suppression, demander en plus une confirmation explicite reste une bonne pratique.

🔧 **Exemple** — Un bouton « jouer » d'une page leurre est superposé à une action sensible du site cible chargé en transparence.

**Où la ranger.** Abus de l'interface / UI redressing. CWE-1021. Formes rencontrées : clickjacking classique, likejacking, manipulation de glisser-déposer.

**Conséquences possibles :** actions non voulues (validation, achat, changement de réglage), souvent couplées à d'autres attaques.

**Signaux à surveiller :** site cible chargé en iframe par des tiers, absence d'en-têtes anti-cadrage.

🛡️ **Comment s'en protéger** — En-têtes **anti-cadrage** (`X-Frame-Options`/CSP `frame-ancestors`), confirmation explicite des actions sensibles, frame-busting moderne.

⚠️ **Erreur fréquente** — Ne pas définir de politique de cadrage, laissant le site intégrable par n'importe qui.

🎯 **À retenir** — Empêcher le cadrage du site (`frame-ancestors`) neutralise le clickjacking.


## Chapitre 117 — CORS misconfiguration

Mauvaise configuration du *partage de ressources entre origines* (CORS), exposant des données à des sites non autorisés. CORS assouplit la politique de même origine ; une configuration trop permissive (origines reflétées sans contrôle, autorisation des identifiants depuis n'importe quelle origine) laisse un site tiers lire des réponses authentifiées.

Le navigateur empêche normalement un site de lire les réponses d'un autre. CORS sert à ouvrir une exception. L'erreur classique consiste à recopier l'origine reçue pour que « ça marche », ce qui transforme l'exception en règle générale. Notez aussi que CORS n'est pas une protection du serveur : un programme qui n'est pas un navigateur l'ignore totalement.

🔧 **Exemple** — Une API renvoie une autorisation CORS reflétant toute origine *et* autorisant les identifiants, permettant à un site tiers de lire des données privées.

**Où la ranger.** Abus de confiance entre origines. CWE-942. Formes rencontrées : reflet d'origine non validé, wildcard avec identifiants, confiance excessive en sous-domaines.

**Conséquences possibles :** vol de données authentifiées par un site tiers, contournement de la politique de même origine.

**Signaux à surveiller :** en-têtes CORS reflétant des origines arbitraires, wildcard avec credentials, revue de configuration.

🛡️ **Comment s'en protéger** — Allowlist stricte d'origines, ne pas combiner wildcard et identifiants, valider l'origine côté serveur, limiter les méthodes/en-têtes exposés.

⚠️ **Erreur fréquente** — Refléter dynamiquement l'origine reçue « pour que ça marche » avec les identifiants activés.

🎯 **À retenir** — CORS doit reposer sur une allowlist d'origines ; jamais wildcard + identifiants.


## Chapitre 118 — Open redirect

Une fonctionnalité de redirection accepte une *destination contrôlable*, renvoyant l'utilisateur vers un site arbitraire. L'application redirige vers une URL fournie sans la restreindre ; un lien sur le domaine de confiance renvoie en réalité ailleurs.

Seule, la redirection ne vole rien, et beaucoup d'équipes la classent en bas de liste. Combinée à un hameçonnage, elle fournit une adresse authentique et rassurante. Combinée à une connexion déléguée, elle peut envoyer un jeton au mauvais destinataire. La correction est très simple : n'accepter que des chemins internes, ou une courte liste de sites.

🔧 **Exemple** — Un lien de déconnexion qui redirige vers une URL fournie en paramètre est utilisé pour renvoyer la victime vers un site de phishing, tout en partant d'un domaine de confiance.

**Où la ranger.** Validation d'entrée / abus de confiance. CWE-601. Formes rencontrées : redirection directe, via paramètre encodé, pivot pour SSRF/OAuth, support de phishing.

**Conséquences possibles :** phishing crédibilisé, vol de jetons (flux OAuth), pivot SSRF, atteinte à la réputation du domaine.

**Signaux à surveiller :** redirections vers des domaines externes via paramètre, schémas de phishing partant du domaine.

🛡️ **Comment s'en protéger** — Allowlist de destinations internes, redirections relatives uniquement, validation stricte, page d'avertissement pour les sorties.

⚠️ **Erreur fréquente** — Considérer l'open redirect « mineur » : il crédibilise le phishing et casse des flux OAuth.

🎯 **À retenir** — N'autoriser que des destinations en allowlist (ou relatives). Un open redirect est un multiplicateur d'autres attaques.


## Chapitre 119 — Host header injection

Abus de l'en-tête `Host` (ou apparentés) lorsque l'application lui fait confiance pour construire des URL ou prendre des décisions. L'application réutilise un `Host` contrôlable (par ex. pour générer des liens de réinitialisation) ; l'attaquant le falsifie pour empoisonner ces liens ou contourner des contrôles.

L'application demande au visiteur : « Comment m'appelez-vous ? », puis inscrit la réponse dans ses courriels officiels. Le message de réinitialisation vient donc réellement de l'entreprise, avec un lien qui mène ailleurs. Le nom du site doit être écrit dans la configuration, jamais déduit de la demande.

🔧 **Exemple** — Un e-mail de réinitialisation construit son lien à partir du `Host` reçu ; falsifié, le lien pointe vers un domaine attaquant qui capte le jeton.

**Où la ranger.** Rupture de frontière de confiance (chapitre 80) côté HTTP. CWE-644. Formes rencontrées : empoisonnement de liens (réinitialisation de mot de passe), routage/cache trompé, contournement d'autorisation basée sur l'hôte.

**Conséquences possibles :** vol de jetons de réinitialisation, prise de comptes, empoisonnement de cache, contournement.

**Signaux à surveiller :** valeurs de `Host` incohérentes avec le domaine attendu, liens générés anormaux.

🛡️ **Comment s'en protéger** — Ne pas faire confiance au `Host` ; utiliser une valeur canonique configurée côté serveur ; allowlist d'hôtes ; valider les en-têtes.

⚠️ **Erreur fréquente** — Construire des liens absolus à partir de l'en-tête `Host` de la requête.

🎯 **À retenir** — L'en-tête `Host` est contrôlable par le client : reposer dessus pour des décisions sensibles est une faille. Utiliser une valeur canonique fixe.


## Chapitre 120 — HTTP request smuggling

Attaque exploitant des *désaccords d'interprétation* des limites de requêtes HTTP entre deux serveurs en chaîne (frontal et back-end). Quand le frontal et le back-end délimitent différemment les requêtes (longueur vs encodage par morceaux), l'attaquant « cache » une requête à l'un qui sera traitée par l'autre, désynchronisant le flux.

Deux employés lisent la même pile de papier et ne s'accordent pas sur l'endroit où finit la première lettre. La fin de l'une devient alors le début de l'autre. Sur un site partagé par de nombreux visiteurs, le morceau restant peut se coller à la demande d'un inconnu. Les composants anciens et les chaînes de serveurs hétérogènes sont les plus exposés, d'où l'intérêt d'un protocole récent de bout en bout.

🔧 **Exemple** — Deux composants comptent différemment où finit une requête, si bien qu'un fragment est interprété comme une requête supplémentaire par le back-end.

**Où la ranger.** Erreurs de parsing (chapitre 75) au niveau protocole. Formes rencontrées : selon l'incohérence exploitée entre composants ; variantes de désynchronisation.

**Conséquences possibles :** contournement de contrôles, empoisonnement de cache, capture de requêtes d'autres utilisateurs, détournement de session.

**Signaux à surveiller :** anomalies de framing HTTP, réponses désynchronisées, outils de détection spécialisés, journaux incohérents.

🛡️ **Comment s'en protéger** — Cohérence stricte du traitement HTTP entre composants, normalisation au frontal, rejet des requêtes ambiguës, configurations à jour, HTTP/2 de bout en bout bien configuré.

⚠️ **Erreur fréquente** — Empiler des serveurs/proxys aux interprétations HTTP divergentes sans normalisation.

🎯 **À retenir** — Le smuggling naît du désaccord entre serveurs sur « où finit une requête ». Normaliser et rejeter l'ambiguïté.


## Chapitre 121 — Cache poisoning

Empoisonnement d'un *cache* (web/CDN) pour servir un contenu malveillant à de nombreux utilisateurs. Si le cache utilise comme clé une partie de la requête, mais que la réponse dépend d'éléments *non inclus dans la clé* (en-têtes non clés), l'attaquant peut faire stocker une réponse empoisonnée servie ensuite à tous.

Le cache garde une photocopie pour éviter de refaire la page. Si quelqu'un réussit à faire photocopier une version modifiée, tous les visiteurs suivants la reçoivent, sans que l'attaquant ait à leur parler. L'effet est celui d'un XSS stocké, alors que la base de données est propre. Pendant l'enquête, pensez à vider le cache *après* l'avoir conservé comme preuve.

🔧 **Exemple** — Un en-tête influençant la réponse mais ignoré par la clé de cache permet de faire mémoriser une version altérée de la page.

**Où la ranger.** Abus d'infrastructure web / parsing. CWE-444 apparenté. Formes rencontrées : via en-têtes non clés, via paramètres ignorés par la clé, couplé à host header injection ou smuggling.

**Conséquences possibles :** diffusion massive de contenu malveillant (XSS, redirection), déni de service, atteinte à l'intégrité.

**Signaux à surveiller :** réponses en cache incohérentes, en-têtes inattendus influençant la réponse, surveillance du CDN.

🛡️ **Comment s'en protéger** — Inclure dans la clé de cache *tous* les éléments influençant la réponse, normaliser les entrées, durcir la configuration du cache, isoler les contenus dynamiques.

⚠️ **Erreur fréquente** — Laisser des en-têtes influencer la réponse sans les inclure dans la clé de cache.

🎯 **À retenir** — Tout ce qui modifie la réponse doit faire partie de la clé de cache, sinon le cache devient un amplificateur d'attaque.


## Chapitre 122 — Web cache deception

Tromper le cache pour qu'il stocke une page *contenant des données privées*, ensuite accessible à l'attaquant. En faisant croire au cache qu'une page dynamique privée est une ressource statique « cachable », l'attaquant l'amène à stocker la version personnalisée d'une victime, qu'il récupère ensuite.

Ici, l'attaquant ne modifie pas la photocopie : il fait photocopier une page privée, puis vient la lire. Le cache décide d'après l'adresse, qui ressemble à celle d'une image. L'application, elle, sert la page du compte. Les deux ont raison selon leur propre règle. Il faut donc décider la mise en cache d'après la réponse, et marquer explicitement les pages personnelles comme non conservables.

🔧 **Exemple** — Une URL construite pour ressembler à une ressource statique amène le cache à mémoriser une page de profil personnalisée.

**Où la ranger.** Abus d'infrastructure web (proche du cache poisoning, intention inverse). Formes rencontrées : via extensions/chemins trompeurs, via règles de cache trop larges.

**Conséquences possibles :** fuite de données privées d'autres utilisateurs, exposition d'informations de session.

**Signaux à surveiller :** mise en cache de réponses authentifiées/personnalisées, règles de cache incohérentes.

🛡️ **Comment s'en protéger** — Ne jamais mettre en cache les réponses authentifiées/personnalisées, règles de cache strictes basées sur le type réel, en-têtes de cache explicites, normalisation des chemins.

⚠️ **Erreur fréquente** — Règles « tout ce qui ressemble à du statique est cachable » sans vérifier le caractère privé de la réponse.

🎯 **À retenir** — Le contenu privé ne doit jamais être mis en cache : des règles de cache précises évitent que des données personnelles soient partagées.


## Chapitre 123 — Prototype pollution

Attaque (écosystème JavaScript) altérant le *prototype partagé* des objets, modifiant le comportement global de l'application. En injectant des propriétés spéciales lors de fusions/copies d'objets non sécurisées, l'attaquant pollue le prototype hérité par tous les objets, ce qui peut altérer la logique, contourner des contrôles, voire mener à du XSS/RCE selon le contexte.

En JavaScript, la plupart des objets héritent d'un ancêtre commun. Modifier l'ancêtre revient à changer une clause dans tous les contrats en même temps. Une option de sécurité absente, donc fausse par défaut, peut soudain devenir vraie partout. Le symptôme est déroutant : le comportement change dans une partie de l'application qui n'a aucun rapport avec le formulaire utilisé.

🔧 **Exemple** — Une fusion récursive d'un objet d'entrée injecte une propriété héritée qui modifie une valeur par défaut utilisée ailleurs dans l'application.

**Où la ranger.** Rupture d'intégrité d'objets / injection de propriétés. CWE-1321. Formes rencontrées : côté client (vers XSS) et côté serveur (vers contournement/RCE), via fusion profonde, parsing, ou paramètres imbriqués.

**Conséquences possibles :** contournement de logique, déni de service, XSS, parfois RCE.

**Signaux à surveiller :** propriétés spéciales dans les entrées, comportements globaux anormaux, audit des opérations de fusion/copie.

🛡️ **Comment s'en protéger** — Bloquer les clés dangereuses, objets sans prototype pour les données, fonctions de fusion sûres, validation de schéma, bibliothèques à jour, gel des prototypes le cas échéant.

⚠️ **Erreur fréquente** — Fusionner récursivement des entrées non fiables dans des objets sans filtrer les clés spéciales.

🎯 **À retenir** — La pollution de prototype contamine *tous* les objets : filtrer les clés dangereuses et n'utiliser que des fusions sûres.


## Chapitre 124 — Rate limit bypass

Contournement des mécanismes de *limitation de débit*, réactivant les attaques par répétition massive. Si la limitation s'appuie sur un critère manipulable (en-tête d'IP falsifiable, casse d'URL, paramètres, comptes multiples), l'attaquant la contourne et reprend brute force, énumération ou scraping.

Compter par adresse IP suppose qu'une personne possède une seule adresse. Un attaquant en loue des milliers. Il faut compter selon ce qui lui coûte vraiment quelque chose : le compte visé, l'appareil, le numéro de téléphone, la carte de paiement. Et lorsque la limite est atteinte, une réponse progressive vaut mieux qu'un blocage brutal, que l'on pourrait retourner contre un utilisateur légitime.

🔧 **Exemple** — Une limite appliquée selon un en-tête d'adresse falsifiable est contournée en variant cet en-tête à chaque requête.

**Où la ranger.** Abus / contournement de contrôle (lié au chapitre 79). Formes rencontrées : via rotation d'IP/en-têtes, via variations d'URL/paramètres, via parallélisme, via comptes multiples.

**Conséquences possibles :** réactivation du brute force/credential stuffing, énumération, déni de service, surcoûts.

**Signaux à surveiller :** volume élevé malgré la limite, variations systématiques des critères de limitation, distribution d'IP anormale.

🛡️ **Comment s'en protéger** — Limiter sur des critères fiables (identité authentifiée, jetons), ne pas se fier aux en-têtes client, limitation côté serveur/passerelle, détection d'anomalies, défenses combinées.

⚠️ **Erreur fréquente** — Limiter sur un en-tête d'IP fourni par le client (falsifiable) au lieu d'une source fiable.

🎯 **À retenir** — Une limitation contournable n'en est pas une : s'appuyer sur des critères non manipulables.


## Chapitre 125 — Business logic abuse

Détournement du *fonctionnement légitime* de l'application pour obtenir un avantage non prévu, sans faille technique. L'attaquant respecte la « technique » mais abuse des règles : ordre des étapes, cumuls, valeurs limites, conditions de course métier, automatisation d'actions prévues pour être manuelles.

Un client commande, reçoit ses points de fidélité, dépense les points, puis annule la commande. Chaque étape est correcte, la suite ne l'est pas. Aucun outil ne connaît cette règle, parce qu'elle n'est écrite nulle part. La meilleure source d'idées se trouve au service client : ses agents savent depuis longtemps comment certaines personnes contournent le système.

🔧 **Exemple** — Enchaîner des étapes dans un ordre non prévu pour obtenir un bien sans franchir l'étape de paiement.

**Où la ranger.** Logique métier (chapitre 72) côté attaque. Formes rencontrées : abus de remises/cumuls, contournement de workflow, manipulation de quantités/prix, exploitation de la concurrence (chapitre 73), automatisation abusive.

**Conséquences possibles :** fraude, perte financière, contournement de contrôles, avantage indu — invisibles aux scanners.

**Signaux à surveiller :** schémas d'usage anormaux, séquences d'actions atypiques, écarts métier, supervision fonctionnelle.

🛡️ **Comment s'en protéger** — Threat modeling métier, validation des règles et de l'ordre des étapes côté serveur, contrôles de cohérence, plafonds, idempotence, tests orientés abus, surveillance comportementale.

⚠️ **Erreur fréquente** — Tester uniquement « est-ce que ça marche comme prévu », jamais « comment quelqu'un pourrait en abuser ».

🎯 **À retenir** — L'abus de logique métier n'est pas un bug, c'est un usage détourné : seuls la réflexion métier et les tests d'abus le révèlent.


## Chapitre 126 — GraphQL abuse

Attaques propres aux API *GraphQL*, exploitant leur flexibilité de requêtage. GraphQL laisse le client composer ses requêtes (champs, profondeur, relations) ; sans garde-fous, cela ouvre la porte à la surcharge, à l'exposition excessive de données et au contournement d'autorisation par champ.

Avec une API classique, le serveur décide de ce que contient chaque réponse. Avec GraphQL, le client compose son menu. Il peut donc commander un plat contenant un plat, qui en contient un autre, jusqu'à épuiser la cuisine. Les limites de profondeur et de coût répondent à ce risque. N'oubliez pas l'autre : chaque champ demandé doit être autorisé séparément, même lorsqu'on l'atteint par un détour.

🔧 **Exemple** — Une requête très imbriquée force le serveur à parcourir des relations en cascade, saturant les ressources.

**Où la ranger.** Abus d'API (Partie 10) appliqué à GraphQL. Formes rencontrées : requêtes profondes/imbriquées (DoS), introspection révélant le schéma, exposition excessive de champs, autorisation manquante au niveau champ/objet (BOLA/BFLA), batching abusif.

**Conséquences possibles :** déni de service, fuite de données (champs/objets non autorisés), reconnaissance via introspection.

**Signaux à surveiller :** requêtes anormalement profondes/coûteuses, introspection en production, volumes inhabituels.

🛡️ **Comment s'en protéger** — Limites de profondeur/complexité/coût, autorisation *par champ et par objet*, désactivation/contrôle de l'introspection en production, limitation de débit, pagination obligatoire, validation de schéma.

⚠️ **Erreur fréquente** — Exposer GraphQL avec introspection ouverte et sans limite de complexité ni contrôle d'autorisation fin.

🎯 **À retenir** — La flexibilité de GraphQL est sa surface d'attaque : limiter la complexité et contrôler l'autorisation au niveau champ/objet.

---

> Vous disposez désormais d'une taxonomie complète des attaques web (chapitres 82–126), reliées à leurs familles, impacts, signaux de détection et défenses. Toutes se ramènent aux sept familles de la vue d'ensemble — et, plus en amont, aux familles de vulnérabilités de la Partie 5.

---

> Partie 7 : Attaques réseau et infrastructure
>
> On quitte la couche applicative pour la couche réseau (chapitre 42). Ici, les attaques visent les *protocoles*, les *flux* et les *équipements*. Le fil conducteur : un attaquant qui a un pied dans le réseau (ou à proximité) cherche à *écouter*, *usurper*, *se déplacer* et *perturber*.
>
> **Posture** : mécanismes et défenses, pas de procédure offensive opérationnelle.

[^cwe-2026]: MITRE, [CWE Top 25 de 2026](https://cwe.mitre.org/top25/archive/2026/2026_cwe_top25.html).
[^owasp25-3]: OWASP, [Top 10:2025, introduction](https://owasp.org/Top10/2025/0x00_2025-Introduction/).

---
