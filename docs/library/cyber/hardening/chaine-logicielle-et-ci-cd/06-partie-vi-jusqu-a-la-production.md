---
title: Partie VI — Jusqu'à la production
source: Cyber/05 Hardening/Applications/Chaîne logicielle et CI-CD.md
note: Chaîne logicielle et CI-CD
up:
- - Chaîne logicielle et CI-CD
  - index.md
---

## Chapitre 22 — Refuser ce qui n'est pas attendu

### 22.1 Le contrôle à l'entrée

Toute la partie précédente aboutit ici. Le dernier endroit où l'on peut arrêter un artefact douteux est la porte de la production. Dans Kubernetes, un **contrôleur d'admission** examine chaque demande et refuse celles qui violent une règle. Kyverno, OPA Gatekeeper, la politique native *ValidatingAdmissionPolicy* ou le contrôleur de Sigstore jouent ce rôle.

Voici une règle Kyverno. Elle exige que les images de Cadence aient été signées par le workflow de publication, et par lui seul.

```yaml
apiVersion: policies.kyverno.io/v1
kind: ImageValidatingPolicy
metadata:
  name: images-signees-par-la-chaine
spec:
  validationActions: [Audit]        # observer d'abord, puis [Deny]
  matchConstraints:
    resourceRules:
      - apiGroups: ['']
        apiVersions: ['v1']
        operations: ['CREATE', 'UPDATE']
        resources: ['pods']
  matchImageReferences:
    - glob: 'registre.cadence.example/*'
  attestors:
    - name: chaine
      cosign:
        keyless:
          identities:
            - issuer: 'https://token.actions.githubusercontent.com'
              subject: 'https://github.com/cadence-soins/tournees/.github/workflows/publier.yml@refs/tags/v3.2.0'
  validations:
    - expression: >-
        images.containers.map(image, verifyImageSignatures(image, [attestors.chaine])).all(e, e > 0)
      message: "Image non signée par la chaîne de publication"
```


### 22.2 La mettre en place sans tout casser

On procède en trois temps. D'abord en **observation** : la règle signale et n'empêche rien. On découvre les images installées à la main, les outils du fournisseur, le conteneur de secours de quelqu'un. On traite chaque cas. Puis on **bloque** dans un environnement de test, enfin en production.

On prépare aussi une **dérogation d'urgence**. Un jour, le service de vérification sera en panne au pire moment. La dérogation est nominative, limitée à une heure, et déclenche une alerte.

### 22.3 Sans Kubernetes

Le principe s'applique partout. Un script de déploiement vérifie l'attestation avant d'installer. Un serveur Linux n'accepte que les paquets d'un dépôt signé. Un parc Windows n'exécute que les programmes de l'éditeur, par App Control. Un téléphone fait cela depuis quinze ans.

---


## Chapitre 23 — Déployer sans donner les clés

### 23.1 Pousser ou tirer

Dans le modèle classique, la chaîne **pousse** : elle possède les droits sur la production et s'y connecte. Si elle est compromise, la production l'est.

Dans le modèle *GitOps*, la production **tire**. Un agent installé dans le cluster, comme Argo CD ou Flux, lit un dépôt qui décrit l'état voulu et s'y conforme. La chaîne ne possède plus aucun accès à la production. Elle peut seulement proposer une modification de ce dépôt, relue comme les autres.

```mermaid
flowchart LR
    C["Chaîne<br/>construit et signe"] --> G["Registre"]
    C -->|"propose une version"| D["Dépôt d'état<br/>relecture obligatoire"]
    D -->|"lu par"| A["Agent dans<br/>le cluster"]
    G -->|"image vérifiée"| A
    A --> P["Production"]
```


Le risque se déplace sans disparaître. Le dépôt d'état devient l'un des objets les plus sensibles de l'entreprise, et l'agent détient de larges droits. Son interface d'administration ne s'expose pas, et ses droits se découpent par projet.

### 23.2 L'infrastructure décrite par du code

Terraform et ses cousins créent des serveurs, des réseaux et des droits à partir de fichiers. Trois points demandent une attention particulière.

L'**état** de Terraform contient souvent des secrets en clair. On le range dans un stockage chiffré, à accès restreint. Les **modules et fournisseurs** externes sont des dépendances comme les autres : on fige leur version et leur empreinte dans `.terraform.lock.hcl`. Et la simple **prévisualisation** d'un changement peut exécuter du code. On ne la lance donc pas automatiquement, avec des droits, sur la proposition d'un inconnu.

### 23.3 Revenir en arrière

Un déploiement progressif, sur 1 % puis 10 % des utilisateurs, limite les dégâts d'une version défectueuse ou piégée. Encore faut-il savoir revenir. On s'exerce, et l'on se rappelle que revenir au code d'avant ne rend pas les secrets volés entre-temps.

> **Fil rouge, épisode 5**
>
> La règle d'admission est en observation depuis dix jours. Le rapport tient sur une page : 214 images conformes, 9 qui ne le sont pas. Huit sont d'anciens outils. La neuvième s'appelle `debug-temp`. Elle tourne en production depuis 2023, avec les droits d'administrateur du cluster, et personne ne reconnaît l'avoir installée.
>
> C'est Ilan, le plus ancien développeur, qui finit par lever la main. « Je crois que c'est moi. C'était un vendredi. »

---


## Chapitre 24 — Votre logiciel est la dépendance de quelqu'un

### 24.1 Le regard des clients

Les quatre mille cabinets qui installent les mises à jour de Cadence lui font confiance comme elle fait confiance à npm. Tout ce que l'on exige de ses fournisseurs, on le leur doit.

On publie donc : une **adresse** pour signaler une faille, dans un fichier `security.txt` ; une **politique** qui dit sous quel délai on répond ; un **inventaire** par version ; une **signature** et le moyen de la vérifier ; une **page d'incident** hébergée ailleurs que l'application.

### 24.2 La mise à jour automatique

Un mécanisme de mise à jour est un accès d'administration à toutes les machines des clients. On vérifie la signature **sur la machine du client**, avec une clé embarquée dans le programme, et non la simple présence d'une connexion chiffrée. On refuse l'installation d'une version plus ancienne, qui réintroduirait une faille corrigée. On prévoit le remplacement de la clé, car elle finira par devoir changer.

Le cadre *The Update Framework* (TUF) décrit une organisation robuste, avec plusieurs clés aux rôles séparés, dont l'une reste hors ligne. Il inspire les systèmes de PyPI et de Sigstore.

### 24.3 Les questions que l'on vous posera

Les grands clients, les hôpitaux et les administrations envoient des questionnaires. Une page préparée à l'avance fait gagner des semaines : comment le code est-il relu, qui peut publier, où sont les secrets, combien de temps pour corriger une faille critique, quand la chaîne a-t-elle été testée pour la dernière fois ?

---
