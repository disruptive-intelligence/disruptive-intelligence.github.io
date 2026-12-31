---
title: Chaîne logicielle et CI-CD
source: Cyber/05 Hardening/Applications/Chaîne logicielle et CI-CD.md
format: cours
revue: '2026-12-31'
---

*Du clavier du développeur au serveur en production : savoir ce que l'on installe, d'où cela vient et qui a pu y toucher*

**Cours complet — 30 chapitres • 8 parties • 7 annexes**

*Dépendances • Verrouillage • Workflows • Identité fédérée • Provenance • SLSA • Contrôle d'admission • Réponse à une compromission*

---

## Avant-propos

Un logiciel moderne est écrit à 10 % par ceux qui le vendent. Le reste vient d'ailleurs : bibliothèques publiées par des inconnus, outils de construction, images de système, modules d'intégration. Ce reste arrive automatiquement, plusieurs fois par jour, et s'exécute avec les droits de l'entreprise.

En mai 2026, quelqu'un a publié 84 versions piégées de paquets utilisés par des millions de projets. Il n'a volé aucun mot de passe. Les paquets portaient une attestation d'origine parfaitement authentique, parce que la véritable chaîne de publication les avait produits. L'équipe victime avait suivi presque toutes les recommandations.

Ce cours explique comment une telle chose est possible, et ce que l'on peut y faire. Il suit le trajet du code, depuis le clavier du développeur jusqu'au serveur en production, en s'arrêtant à chaque endroit où quelqu'un peut glisser la main.

Il s'adresse à ceux qui écrivent du logiciel, à ceux qui exploitent les plateformes et à ceux qui surveillent. Les exemples utilisent surtout GitHub et npm, parce que les attaques récentes les ont visés et que leurs mécanismes sont publics. Les principes valent pour GitLab, Azure DevOps, Jenkins, PyPI ou Maven, et les différences sont signalées.

Le cours [Sécurité applicative (AppSec)](../securite-applicative-appsec/index.md) traite des failles du code que l'on écrit. [Vulnerability management & intelligence](../../vulnerabilites/vulnerability-management-intelligence/index.md) traite des failles connues dans les composants, et du SBOM. On se concentre ici sur la **confiance** : comment savoir que le programme installé est bien celui que l'on croit.

> **Avertissement.** Les techniques d'attaque sont décrites telles que les victimes et les chercheurs les ont publiées, pour les reconnaître et les empêcher. Les programmes Python du cours ont été exécutés et leurs sorties sont réelles. Les configurations de plateforme viennent des documentations officielles ; elles sont à essayer sur un dépôt de test.

## Fil rouge : Opération GREFFE

Cadence édite un logiciel de tournées pour les infirmières et infirmiers à domicile. L'entreprise compte trente-six personnes, dont onze développent. Quatre mille cabinets utilisent son application chaque matin pour savoir qui visiter, dans quel ordre, avec quels soins.

Nour Vasseur y est responsable de la plateforme. C'est-à-dire de tout ce qui se trouve entre « j'ai fini mon code » et « les cabinets l'utilisent ». Personne ne lui a jamais demandé si cet entre-deux était sûr. Un lundi de mai, un message d'un client change cela.

---

## Sommaire

- [Partie I — Comprendre la chaîne](01-partie-i-comprendre-la-chaine/index.md)
    - [Chapitre 1 — De l'idée au serveur](01-partie-i-comprendre-la-chaine/01-chapitre-1-de-l-idee-au-serveur.md)
    - [Chapitre 2 — Huit endroits où glisser la main](01-partie-i-comprendre-la-chaine/02-chapitre-2-huit-endroits-ou-glisser-la-main.md)
    - [Chapitre 3 — Sept affaires](01-partie-i-comprendre-la-chaine/03-chapitre-3-sept-affaires.md)
    - [Chapitre 4 — Les cadres, et à quoi ils servent](01-partie-i-comprendre-la-chaine/04-chapitre-4-les-cadres-et-a-quoi-ils-servent.md)
- [Partie II — Le code et ceux qui l'écrivent](02-partie-ii-le-code-et-ceux-qui-l-ecrivent.md)
    - [Chapitre 5 — Le poste du développeur](02-partie-ii-le-code-et-ceux-qui-l-ecrivent.md#chapitre-5-le-poste-du-developpeur)
    - [Chapitre 6 — Le dépôt et ses règles](02-partie-ii-le-code-et-ceux-qui-l-ecrivent.md#chapitre-6-le-depot-et-ses-regles)
    - [Chapitre 7 — Les secrets dans le code](02-partie-ii-le-code-et-ceux-qui-l-ecrivent.md#chapitre-7-les-secrets-dans-le-code)
    - [Chapitre 8 — Les personnes qui entretiennent le code des autres](02-partie-ii-le-code-et-ceux-qui-l-ecrivent.md#chapitre-8-les-personnes-qui-entretiennent-le-code-des-autres)
- [Partie III — Les dépendances](03-partie-iii-les-dependances/index.md)
    - [Chapitre 9 — Ce que fait vraiment une installation](03-partie-iii-les-dependances/01-chapitre-9-ce-que-fait-vraiment-une-installation.md)
    - [Chapitre 10 — Les noms trompeurs](03-partie-iii-les-dependances/02-chapitre-10-les-noms-trompeurs.md)
    - [Chapitre 11 — Choisir le bon moment pour mettre à jour](03-partie-iii-les-dependances/03-chapitre-11-choisir-le-bon-moment-pour-mettre-a-jo.md)
    - [Chapitre 12 — Savoir ce que l'on utilise](03-partie-iii-les-dependances/04-chapitre-12-savoir-ce-que-l-on-utilise.md)
- [Partie IV — La chaîne d'intégration](04-partie-iv-la-chaine-d-integration/index.md)
    - [Chapitre 13 — Autopsie : six minutes en mai](04-partie-iv-la-chaine-d-integration/01-chapitre-13-autopsie-six-minutes-en-mai.md)
    - [Chapitre 14 — Le texte des inconnus](04-partie-iv-la-chaine-d-integration/02-chapitre-14-le-texte-des-inconnus.md)
    - [Chapitre 15 — Des identités qui ne durent pas](04-partie-iv-la-chaine-d-integration/03-chapitre-15-des-identites-qui-ne-durent-pas.md)
    - [Chapitre 16 — Écrire un workflow solide](04-partie-iv-la-chaine-d-integration/04-chapitre-16-ecrire-un-workflow-solide.md)
    - [Chapitre 17 — GitLab, Jenkins, Azure DevOps](04-partie-iv-la-chaine-d-integration/05-chapitre-17-gitlab-jenkins-azure-devops.md)
- [Partie V — Prouver d'où vient un artefact](05-partie-v-prouver-d-ou-vient-un-artefact.md)
    - [Chapitre 18 — Empreinte, signature, attestation](05-partie-v-prouver-d-ou-vient-un-artefact.md#chapitre-18-empreinte-signature-attestation)
    - [Chapitre 19 — Produire et vérifier une provenance](05-partie-v-prouver-d-ou-vient-un-artefact.md#chapitre-19-produire-et-verifier-une-provenance)
    - [Chapitre 20 — Construire deux fois la même chose](05-partie-v-prouver-d-ou-vient-un-artefact.md#chapitre-20-construire-deux-fois-la-meme-chose)
    - [Chapitre 21 — Les images de conteneurs](05-partie-v-prouver-d-ou-vient-un-artefact.md#chapitre-21-les-images-de-conteneurs)
- [Partie VI — Jusqu'à la production](06-partie-vi-jusqu-a-la-production.md)
    - [Chapitre 22 — Refuser ce qui n'est pas attendu](06-partie-vi-jusqu-a-la-production.md#chapitre-22-refuser-ce-qui-nest-pas-attendu)
    - [Chapitre 23 — Déployer sans donner les clés](06-partie-vi-jusqu-a-la-production.md#chapitre-23-deployer-sans-donner-les-cles)
    - [Chapitre 24 — Votre logiciel est la dépendance de quelqu'un](06-partie-vi-jusqu-a-la-production.md#chapitre-24-votre-logiciel-est-la-dependance-de-quelquun)
- [Partie VII — Détecter et répondre](07-partie-vii-detecter-et-repondre.md)
    - [Chapitre 25 — Ce qu'il faut regarder](07-partie-vii-detecter-et-repondre.md#chapitre-25-ce-quil-faut-regarder)
    - [Chapitre 26 — « Sommes-nous touchés ? »](07-partie-vii-detecter-et-repondre.md#chapitre-26-sommes-nous-touches)
    - [Chapitre 27 — Quand c'est vous qui avez été piégé](07-partie-vii-detecter-et-repondre.md#chapitre-27-quand-cest-vous-qui-avez-ete-piege)
    - [Chapitre 28 — S'entraîner et attaquer sa propre chaîne](07-partie-vii-detecter-et-repondre.md#chapitre-28-sentrainer-et-attaquer-sa-propre-chaine)
- [Partie VIII — Gouverner](08-partie-viii-gouverner.md)
    - [Chapitre 29 — Ce que demande la loi](08-partie-viii-gouverner.md#chapitre-29-ce-que-demande-la-loi)
    - [Chapitre 30 — Une feuille de route réaliste](08-partie-viii-gouverner.md#chapitre-30-une-feuille-de-route-realiste)
- [Annexes](09-annexes.md)
    - [Annexe A — Auto-évaluation en vingt questions](09-annexes.md#annexe-a-auto-evaluation-en-vingt-questions)
    - [Annexe B — Fiche réflexe : un paquet piégé est annoncé](09-annexes.md#annexe-b-fiche-reflexe-un-paquet-piege-est-annonce)
    - [Annexe C — Atelier : casser puis réparer un workflow](09-annexes.md#annexe-c-atelier-casser-puis-reparer-un-workflow)
    - [Annexe D — Atelier : attester et vérifier](09-annexes.md#annexe-d-atelier-attester-et-verifier)
    - [Annexe E — Exercices et corrigés](09-annexes.md#annexe-e-exercices-et-corriges)
    - [Annexe F — Glossaire](09-annexes.md#annexe-f-glossaire)
    - [Annexe G — Pour aller plus loin](09-annexes.md#annexe-g-pour-aller-plus-loin)
