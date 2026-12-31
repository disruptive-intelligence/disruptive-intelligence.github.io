---
title: Chapitre 18 — Quand l'environnement d'exécution crée la vulnérabilité
source: Cyber/05 Hardening/Applications/Sécurité applicative (AppSec).md
note: Sécurité applicative (AppSec)
up:
- - Sécurité applicative (AppSec)
  - ../index.md
- - Partie IV — Supply chain, IA et sécurité cloud-native
  - index.md
---

*Ce chapitre ne vise pas à enseigner Docker ou Kubernetes — il identifie les mauvais choix d'exécution qui créent des vulnérabilités applicatives ou amplifient l'impact d'une compromission.*

La sécurité **Docker** du point de vue AppSec : image de base trop large (ubuntu:latest = des centaines de packages vulnérables → distroless ou python:3.12-slim = surface réduite), exécution en root (un webshell déposé via file upload s'exécute en root → USER nonroot dans le Dockerfile), secrets dans les layers (un `docker build` avec un ARG contenant un secret reste dans l'historique des layers → multi-stage build + injection au runtime via un vault), et scan d'images (Trivy, Grype — détecte les CVE dans l'image de base et les packages installés → intégré au pipeline CI).

La sécurité **Kubernetes** du point de vue AppSec : RBAC (si le service account du pod a trop de droits, un RCE dans l'application donne accès au cluster), Network Policies (par défaut tout communique avec tout → un SSRF dans un pod atteint tous les autres services → isoler par Network Policy), Pod Security Standards (restricted empêche l'exécution en root, le montage de volumes hostPath, les capabilities dangereuses), et secrets management (pas de secrets en clair dans les manifests → External Secrets Operator, HashiCorp Vault).

La sécurité **serverless** du point de vue AppSec : le principle of least privilege sur les rôles IAM est fondamental (un Lambda avec `iam:*` et un SSRF = compromission du compte cloud), les dépendances embarquées dans le package (même problématique supply chain), et le cold start (pas de persistence en mémoire entre les invocations — mais les fichiers dans /tmp persistent entre les invocations du même conteneur → nettoyage nécessaire).

Les erreurs de configuration cloud (buckets S3 publics, security groups trop ouverts, rôles IAM trop larges) — les outils CSPM (Prowler, ScoutSuite, CloudSploit) détectent ces erreurs. Le point clé : un code parfaitement sécurisé déployé dans un environnement mal configuré est vulnérable.

## Suivre l'attaquant après la première faille

Un visiteur réussit à exécuter une commande dans le service PDF. Que voit-il ensuite ? S'il trouve un compte administrateur, un disque du serveur et un réseau ouvert, une petite faille devient un incident général. S'il trouve un système en lecture seule, un compte sans droits et deux connexions permises, il reste enfermé dans une petite pièce.

Vous pouvez faire cet exercice sans pirater quoi que ce soit. Ouvrez une session de test dans le conteneur et regardez l'utilisateur, les fichiers visibles, les secrets, le réseau et le compte cloud. Pour chaque accès, demandez pourquoi le service PDF en a besoin. Retirez-le si personne ne sait répondre, puis refaites les parcours utiles.

![Trois empilements : machines virtuelles, conteneurs sur serveur physique, conteneurs dans des machines virtuelles](../../../../assets/securite-applicative-appsec-vm-conteneurs.webp)

*Qui faut-il maintenir ? À gauche, chaque machine virtuelle a son propre système : autant de systèmes à corriger. Au centre, les conteneurs partagent celui de l’hôte. À droite, le cas le plus courant, les deux se cumulent. Figure : NIST, [SP 800-190](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-190.pdf), figure 2 (recadrée).*

## Un conteneur n'est pas une petite machine virtuelle

Les conteneurs partagent le noyau du serveur. Une option comme `privileged` peut retirer une grande partie de leur séparation. Le compte non administrateur, les limites de ressources et les règles réseau gardent donc leur importance. Le fait que le programme se trouve dans Docker ne suffit pas à le qualifier d'isolé.

Dans Kubernetes, les règles réseau ne fonctionnent que si le module réseau du cluster les prend en charge. Créer un fichier `NetworkPolicy` qui n'a aucun effet donne une impression trompeuse. SecureHealth essaie donc vraiment de joindre la base depuis un service interdit. Le test doit échouer, et l'équipe conserve cette preuve après chaque mise à jour du cluster.

---
