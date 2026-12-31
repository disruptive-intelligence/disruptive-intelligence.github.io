---
title: Partie V — Tests, CI/CD et pipeline DevSecOps
source: Cyber/05 Hardening/Applications/Sécurité applicative (AppSec).md
note: Sécurité applicative (AppSec)
up:
- - Sécurité applicative (AppSec)
  - index.md
---

---


## Chapitre 20 — Secure Code Review

La code review comme activité de sécurité : la review manuelle trouve ce que les outils manquent — failles de logique métier, erreurs d'autorisation subtiles, problèmes de conception. La méthodologie (quoi chercher en priorité) : entrées utilisateur non validées, requêtes SQL/NoSQL par concaténation, gestion des sessions et tokens (création, validation, invalidation), vérification d'autorisation manquante (l'endpoint vérifie-t-il que l'utilisateur a le droit ?), gestion des erreurs (stack traces exposées ? catch trop large ?), secrets dans le code (clés, tokens, credentials), utilisation de fonctions dangereuses (eval, exec, pickle.loads, innerHTML, dangerouslySetInnerHTML).

La checklist par type de PR : nouvelle fonctionnalité (threat modeling fait ?, input validation, output encoding, auth check, logging), modification d'API (autorisation vérifiée, validation du schéma, rate limiting, backward compatibility), mise à jour de dépendances (CVE connue ? changelog vérifié ? tests passés ?), changement d'infrastructure (secrets dans les manifests ? permissions trop larges ?). Les outils d'aide : Semgrep (règles custom — `rules: pattern: cursor.execute("..." + $VAR)` → détecte les raw queries par concaténation), CodeQL (analyse sémantique profonde).

### Relire une décision, pas seulement des lignes

Une modification ajoute un bouton « Télécharger tous les examens ». Le code est propre, les tests passent. Une bonne relecture pose pourtant d'autres questions : qui voit ce bouton, combien de dossiers peut-on demander, où reste le fichier créé et qui reçoit son adresse ? Ces questions se trouvent entre les lignes.

Commencez par lire la raison du changement et suivez une donnée de son entrée à sa sortie. Regardez ensuite la partie sensible : les droits, les requêtes, les fichiers et les clés. Une relecture très longue perd vite en qualité. Séparez les changements automatiques du reste et demandez une modification plus petite si personne ne peut vraiment la comprendre.

### Écrire un commentaire qui aide

« Ce n'est pas sécurisé » laisse le développeur chercher seul. Écrivez plutôt : « Un utilisateur peut changer `patient_id` et créer un export pour quelqu'un d'autre. Il manque la vérification présente dans `peut_lire`. Peux-tu l'ajouter avec un test à deux comptes ? » Le problème, l'effet et la prochaine étape sont clairs.

Lorsque le même commentaire revient trois fois, ne le répétez pas pendant des années. Ajoutez une règle Semgrep, un composant commun ou un test. La relecture humaine peut alors se concentrer sur ce qui demande du jugement.

---


## Chapitre 21 — SAST, DAST, SCA et tests automatisés

**SAST** (Static Application Security Testing — analyse le code source sans l'exécuter ; Semgrep — rapide, rules custom, open source, SonarQube — qualité + sécurité, CodeQL — analyse sémantique ; forces : trouve tôt, couvre tout le code ; faiblesses : faux positifs, ne voit pas les failles de logique). **DAST** (Dynamic Application Security Testing — teste l'application en cours d'exécution ; OWASP ZAP — open source référence, Burp Suite — l'outil du pentester, Nuclei — templates communautaires ; forces : trouve les vulnérabilités exploitables ; faiblesses : ne couvre que les endpoints atteints, plus lent). **SCA** (Software Composition Analysis — scanne les dépendances ; pip-audit, npm audit, Snyk, Dependabot, Trivy). **IAST** (Interactive AST — agent dans l'application, combine SAST et DAST, moins de faux positifs mais plus intrusif). La complémentarité : SAST + DAST + SCA ensemble couvrent plus que chacun seul.

### Les outils répondent à des questions différentes

Le SAST demande : « Vois-je dans le code une forme connue comme dangereuse ? » Le SCA demande : « Est-ce que j'utilise un composant dont une faille est connue ? » Le DAST demande : « Est-ce que cette adresse réagit mal quand je lui envoie certaines valeurs ? » Aucun ne sait seul si un médecin donné doit lire un dossier donné.

Le test des droits doit donc être écrit par l'équipe. Il connaît la règle : Alice peut lire son examen, Bruno ne le peut pas. Placez-le à côté des autres tests, pas dans un document annuel. Il deviendra l'un des contrôles les plus utiles du projet.

### Faire vivre un scanner sans noyer l'équipe

Activer d'un coup toutes les règles peut produire mille alertes. SecureHealth garde cette liste comme point de départ, mais ne bloque d'abord que les **nouvelles** erreurs graves et très fiables. Les anciennes reçoivent un responsable et un plan. L'équipe voit alors ses progrès au lieu de contourner un contrôle impossible à satisfaire.

Une fausse alerte est fermée avec une raison et, si possible, une correction de la règle. Vérifiez aussi ce que l'outil n'a pas vu : une page derrière la connexion, un langage non pris en charge, une route oubliée. « Zéro résultat » doit toujours être accompagné du périmètre réellement testé.

---


## Chapitre 22 — CI/CD Security et pipeline DevSecOps

Le pipeline comme surface d'attaque (un pipeline compromis injecte du code malveillant dans chaque build). Les secrets dans le CI (gitleaks, truffleHog, detect-secrets — pré-commit hooks ; vault pour les secrets de production — HashiCorp Vault, AWS Secrets Manager). Le pipeline DevSecOps complet : pré-commit (secrets detection gitleaks), build (SAST Semgrep + SCA pip-audit), build Docker (scan image Trivy), test staging (DAST ZAP authentifié), deploy (policy check, signature cosign), runtime (monitoring, WAF, alerting). Les PR ne mergent pas si un finding critique est détecté. Le SBOM généré à chaque build (CycloneDX). La signature des artefacts (Sigstore/cosign — intégrité de la chaîne de production).

Le workflow de gestion des vulnérabilités : découverte → triage (vrai positif ?) → priorisation (SLA par sévérité : critique = 24h, élevé = 1 semaine, moyen = 1 mois) → correction → vérification → clôture. Les exceptions documentées avec justification et date de revue. Dashboard de suivi (Grafana, Jira).

### Donner peu de pouvoir à la construction

Le programme qui construit l'application lit du code venu de plusieurs personnes. S'il possède aussi une clé capable de modifier toute la production, une petite modification malveillante peut faire beaucoup de dégâts. Séparez donc deux étapes : la première teste sans secret ; la seconde publie uniquement un résultat accepté.

```mermaid
flowchart TB
    P[Modification proposée] --> T[Tests sans secret]
    T --> R[Relecture humaine]
    R --> C[Construction isolée]
    C --> S[Empreinte, inventaire<br/>et signature]
    S --> E[Essai dans un<br/>environnement séparé]
    E --> V[Mise en ligne<br/>par étapes]
    V --> O[Observation et<br/>retour possible]
```


Voici la forme de la première étape. Dans un vrai projet, remplacez les deux textes en capitales par les empreintes complètes obtenues sur les dépôts officiels :

```yaml
name: tests
on: pull_request
permissions:
  contents: read
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@EMPREINTE_COMPLETE_CHECKOUT
        with:
          persist-credentials: false
      - uses: actions/setup-python@EMPREINTE_COMPLETE_SETUP_PYTHON
      - run: python -m pip install --require-hashes -r requirements.txt
      - run: pytest
```


Une étiquette de version peut être déplacée ; une empreinte complète désigne un contenu précis. Ces lignes n'empêchent pas du code testé d'être mauvais, mais elles lui donnent peu d'accès. Méfiez-vous aussi des caches et des fichiers transmis à l'étape de publication : ils peuvent transporter le problème d'une étape à l'autre.

### Bloquer moins, mais bloquer juste

Si le contrôle prend une heure et échoue souvent pour une mauvaise raison, l'équipe cherchera une sortie. Gardez les vérifications rapides à chaque modification et lancez les essais longs plus tard. Une urgence peut disposer d'une exception, avec deux personnes, une date de fin et une vérification après la livraison.

SecureHealth suit deux temps : celui qui sépare la découverte de la correction, puis celui qui sépare la correction de la mise en ligne. Ce second délai révèle parfois le vrai problème. Le code peut être corrigé en deux heures et rester trois semaines dans une file d'attente.

> **🎯 SecureHealth — pipeline :** pré-commit gitleaks, CI Semgrep + pip-audit + Trivy, staging ZAP. Les PR ne mergent pas si critique. Dashboard : vulnérabilités ouvertes par sévérité, MTTR, couverture. Temps de correction : de « jamais » à 72h pour les critiques.

---


## Chapitre 23 — Pentest applicatif et bug bounty

La méthodologie de pentest applicatif (OWASP Testing Guide v4.2 — 12 catégories de tests). La reconnaissance (cartographie endpoints via OpenAPI/Swagger, technologies, versions). L'exploitation (ZAP, Burp Suite, sqlmap — pour chaque vulnérabilité du cours, l'outil de test). Le rapport (findings classés par criticité, preuve d'exploitation, impact, recommandation de correction).

Le **bug bounty** (HackerOne, YesWeHack — complète les tests internes avec des regards extérieurs). Prérequis : niveau de sécurité de base (sinon le volume de rapports est ingérable), processus de triage défini, budget, et règles du scope (ce qui est testable et ce qui ne l'est pas). Les programmes privés (invitation) vs publics (ouvert à tous). La coordination avec l'équipe de développement (le rapport d'un chercheur externe arrive → triage → validation → correction → rémunération → clôture).

### Préparer un test qui répond à une question

« Faites un pentest » peut donner un joli rapport sans toucher ce qui inquiète l'entreprise. SecureHealth formule plutôt trois questions : un patient peut-il lire un autre dossier, un compte de médecin volé permet-il un export massif, et une clinique peut-elle voir les données d'une autre ? Les testeurs reçoivent deux clients, plusieurs rôles et une période adaptée.

Avant le début, les parties écrivent ce qui est permis, les heures, les personnes à prévenir et l'action à suivre en cas de panne. Les données utilisées sont fictives. Cette autorisation protège à la fois l'entreprise et les testeurs. Elle distingue un essai convenu d'une intrusion.

### Le rapport n'est que la moitié du travail

Un bon constat explique le chemin suivi et permet de le reproduire. L'équipe cherche ensuite la même erreur ailleurs. Corriger une seule route laisse souvent trois routes voisines avec le même défaut. Elle ajoute un test, publie la correction et demande une vérification.

Pour un bug bounty, commencez avec un petit périmètre et des personnes disponibles pour répondre. Un chercheur qui attend deux mois sans nouvelle perd confiance. Une réponse rapide, même simple, compte beaucoup : « Nous avons reproduit le problème ; prochaine nouvelle vendredi. » La récompense ne remplace pas cette relation.

---
