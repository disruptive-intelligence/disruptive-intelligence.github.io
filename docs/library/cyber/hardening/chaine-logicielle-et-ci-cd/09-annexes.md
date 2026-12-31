---
title: Annexes
source: Cyber/05 Hardening/Applications/Chaîne logicielle et CI-CD.md
note: Chaîne logicielle et CI-CD
up:
- - Chaîne logicielle et CI-CD
  - index.md
---

## Annexe A — Auto-évaluation en vingt questions

Un point par réponse positive que l'on saurait démontrer sur-le-champ.

- [ ] Nous savons en moins de dix minutes si un paquet donné a été installé chez nous.
- [ ] Toutes les chaînes installent à partir d'un fichier de verrouillage strict.
- [ ] Les scripts d'installation des dépendances sont bloqués par défaut.
- [ ] Une version publiée hier ne peut pas entrer sans dérogation.
- [ ] Nos noms de paquets internes sont réservés sur le registre public.
- [ ] Aucune chaîne n'interroge directement un registre public.
- [ ] Aucun workflow n'exécute de code externe avec des secrets à portée.
- [ ] Les permissions des workflows sont vides par défaut.
- [ ] Les modules externes sont désignés par leur empreinte.
- [ ] Construire et publier sont deux tâches distinctes.
- [ ] La chaîne de publication n'utilise aucun cache partagé.
- [ ] Aucun jeton permanent ne peut publier ni déployer.
- [ ] Les conditions d'identité fédérée précisent dépôt et environnement.
- [ ] Toute branche ou étiquette qui déclenche une publication est protégée.
- [ ] Les machines de construction sont détruites après usage.
- [ ] Leurs sorties réseau sont limitées et journalisées.
- [ ] Les artefacts portent une provenance, et quelqu'un la vérifie.
- [ ] La production refuse une image inconnue.
- [ ] Nos agents d'IA n'ont ni secret ni droit d'écriture quand ils lisent du texte externe.
- [ ] Une adresse de contact sécurité existe, et elle est lue le week-end.

Moins de sept : la première semaine du chapitre 30. De sept à quatorze : le premier trimestre. Au-delà, l'effort porte sur la vérification et sur l'entraînement.


## Annexe B — Fiche réflexe : un paquet piégé est annoncé

1. Noter l'heure, le nom, les versions et la fenêtre de publication.
2. Geler constructions, publications et déploiements.
3. Interroger le miroir, les verrous de toutes les branches, les inventaires, les journaux.
4. Lister les machines où il s'est **exécuté**. Les isoler du réseau.
5. Lister les secrets lisibles depuis ces machines.
6. Révoquer d'abord ce qui permet de publier et de pousser du code. Vérifier chaque révocation.
7. Vider les caches. Réinstaller les machines.
8. Reconstruire les artefacts de la période.
9. Chercher des dépôts, des clés et des workflows inconnus.
10. Prévenir : clients, autorités, assureur si nécessaire.
11. Rouvrir projet par projet. Écrire le compte rendu.


## Annexe C — Atelier : casser puis réparer un workflow

*Durée : deux heures. Avec un dépôt de test **privé**, créé pour l'occasion, sans aucun secret réel.*

**Observer.** Copier le workflow fautif du chapitre 16 et lancer `flux.py`, puis zizmor. Comparer les deux listes. Lesquelles manquent à la première ?

**Comprendre l'injection.** Créer un workflow déclenché par `pull_request`, avec `permissions: {}`, qui affiche le titre de la proposition par la forme dangereuse. Ouvrir une proposition dont le titre contient des guillemets fermants suivis d'une commande anodine, comme `date`. Constater. Passer à la forme avec variable et recommencer.

**Observer le cache.** Créer un workflow qui restaure un cache et affiche un fichier. Regarder dans les réglages quelles branches peuvent le lire. Relire le chapitre 13 avec ce schéma sous les yeux.

**Réparer.** Écrire la version en deux tâches. Vérifier que la seconde échoue si l'on y ajoute `npm ci` sans droit de lecture du code.


## Annexe D — Atelier : attester et vérifier

*Durée : une heure. Avec un dépôt public de test, l'outil `gh` et un petit programme sans intérêt.*

1. Ajouter l'étape d'attestation du chapitre 19 et publier une archive.
2. La télécharger et la vérifier avec `gh attestation verify`.
3. Modifier un octet de l'archive. Vérifier de nouveau et lire l'erreur.
4. Construire la même archive depuis une branche ordinaire. Vérifier sans préciser de workflow, puis en le précisant. Noter la différence.
5. Écrire en une phrase ce que l'attestation prouve, puis en une autre ce qu'elle ne prouve pas.


## Annexe E — Exercices et corrigés

**1.** Un collègue propose de remplacer tous les `@v4` par l'empreinte du moment, dans deux cents dépôts, puis de ne plus y toucher. Qu'en pensez-vous ?

*Corrigé.* C'est mieux qu'une étiquette mobile. Sans mise à jour, les failles connues s'accumulent. Il faut un robot qui propose les nouvelles empreintes, avec un délai, et un verrou qui couvre les modules indirects.

**2.** L'entreprise utilise l'identité fédérée. La condition côté cloud est `repo:entreprise/*`. Quel est le risque ?

*Corrigé.* Tout dépôt de l'organisation, y compris un dépôt d'essai mal protégé, peut obtenir l'accès. On précise le dépôt et l'environnement.

**3.** Un paquet possède une provenance SLSA valide. Peut-on l'installer les yeux fermés ?

*Corrigé.* Non. La provenance dit où et comment il a été construit. Les paquets piégés de TanStack en possédaient une. On la compare à l'attente, et l'on garde les autres protections : délai, scripts bloqués, isolement.

**4.** Une analyse trouve une clé d'accès dans un commit de 2022, supprimé depuis. Le dépôt est privé. Que faire ?

*Corrigé.* La révoquer. L'historique est lisible par toute personne qui a accès au dépôt, par ses anciennes copies et par les applications connectées. On cherche ensuite, dans les journaux, si elle a été utilisée.

**5.** Un workflow déclenché par `pull_request_target` ne récupère jamais le code de la proposition. Il ajoute une étiquette selon la taille. Est-ce dangereux ?

*Corrigé.* C'est l'usage prévu. Il reste à limiter ses permissions à l'écriture des étiquettes, à ne pas insérer de texte externe dans une commande et à l'autoriser explicitement dans la politique du dépôt.

**6.** Pourquoi un délai de sept jours n'aurait-il pas protégé contre XZ ?

*Corrigé.* La porte dérobée est restée environ cinq semaines sans être détectée. Le délai protège contre ce que la communauté découvre vite. Contre une opération patiente, on s'appuie sur la comparaison entre l'archive et le dépôt, la reproductibilité et la réduction des composants exposés.

**7.** Le scanner de sécurité de la chaîne reçoit un jeton capable d'écrire dans le registre, « au cas où ». Commentaire ?

*Corrigé.* C'est la configuration qui a transformé la compromission de Trivy en une série d'autres. Un scanner lit. Il s'exécute dans une tâche séparée, sans secret, sur un artefact déjà construit.

**8.** Le fichier `package-lock.json` change dans une proposition qui ne modifie aucune dépendance déclarée. Que vérifier ?

*Corrigé.* Les adresses et les empreintes modifiées, avec un outil comme `verrou.py`. Une redirection vers un autre paquet ou un autre registre se cache exactement là.


## Annexe F — Glossaire

| Terme | Sens |
|---|---|
| **Attestation** | Déclaration signée à propos d'un artefact |
| **Cache** | Fichiers conservés d'une exécution à l'autre pour gagner du temps |
| **Confusion de dépendances** | Paquet public qui prend la place d'un paquet interne du même nom |
| **Contrôleur d'admission** | Gardien qui accepte ou refuse ce qui entre dans un cluster |
| **Construction hermétique** | Sans accès au réseau, à partir d'entrées déclarées |
| **Construction reproductible** | Donne le même résultat à l'octet près |
| **Environnement** | Cible de déploiement avec ses propres règles d'approbation |
| **Fédération d'identité** | Échange d'une identité signée contre un accès temporaire |
| **GitOps** | La production se conforme à un dépôt qu'elle lit elle-même |
| **OIDC** | Protocole d'identité utilisé pour cette fédération |
| **Provenance** | Attestation décrivant la construction |
| **Publication en deux temps** (*staged publishing*) | Dépôt dans une zone d'attente, puis approbation humaine |
| **Pwn request** | Proposition de modification qui fait exécuter son code avec des droits |
| **Runner** | Machine qui exécute les tâches |
| **SBOM** | Inventaire des composants |
| **Sigstore** | Signature sans clé durable, avec journal public |
| **SLSA** | Échelle de confiance dans la construction et la source |
| **Slopsquatting** | Exploitation de noms de paquets inventés par une IA |
| **TUF** | Cadre de sécurité des systèmes de mise à jour |


## Annexe G — Pour aller plus loin

- TanStack, [compte rendu de l'incident](https://tanstack.com/blog/npm-supply-chain-compromise-postmortem) et [mesures prises](https://tanstack.com/blog/incident-followup). Les deux meilleurs textes de l'année sur le sujet.
- Russ Cox, [*Timeline of the xz open source attack*](https://research.swtch.com/xz-timeline).
- GitHub, [*Secure use reference*](https://docs.github.com/en/actions/reference/security/secure-use).
- SLSA, [spécification 1.2](https://slsa.dev/spec/v1.2/).
- OWASP, [*Top 10 CI/CD Security Risks*](https://owasp.org/www-project-top-10-ci-cd-security-risks/).
- Unit 42, [*The npm Threat Landscape*](https://unit42.paloaltonetworks.com/monitoring-npm-supply-chain-attacks/), mis à jour au fil des campagnes.
- npm, [*Trusted publishing*](https://docs.npmjs.com/trusted-publishers) et [*Staged publishing*](https://docs.npmjs.com/staged-publishing).
- zizmor, [catalogue des contrôles](https://docs.zizmor.sh/audits/), qui se lit comme un cours.

Dans la Bibliothèque : [Sécurité applicative (AppSec)](../securite-applicative-appsec/index.md), [Vulnerability management & intelligence](../../vulnerabilites/vulnerability-management-intelligence/index.md), [Conteneurs — Docker & Kubernetes](../../../it/conteneurs/conteneurs-docker-kubernetes/index.md), [Gestion des identités et des accès (IAM)](../gestion-des-identites-et-des-acces-iam/index.md), [IA et sécurité](../../ia/ia-et-securite/index.md), [Réponse à incident](../../detection/reponse-a-incident/index.md).
