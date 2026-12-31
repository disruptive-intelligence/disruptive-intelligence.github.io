---
title: 'Chapitre 27 — Containers : Docker, Kubernetes et sécurité'
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Infrastructure IT.md
note: Infrastructure IT
up:
- - Infrastructure IT
  - ../index.md
- - Partie VI — Cloud, containers et architectures modernes
  - index.md
---

*Traitement « socle » — les concepts et les risques fondamentaux, pas un cours DevSecOps complet.*

**Docker** : une image est un template read-only (construit depuis un Dockerfile), un container est une instance en exécution d'une image. Le registry (Docker Hub, registries privés — Harbor, GitLab Registry) stocke les images. La sécurité des images : utiliser des images officielles, scanner les vulnérabilités (Trivy, Snyk, Clair), et le risque de supply chain d'images (une image Docker Hub malveillante donne accès à tout ce que le container peut atteindre). L'isolation container vs VM : le container partage le kernel hôte → l'isolation est moins forte qu'une VM (namespaces et cgroups vs virtualisation matérielle). Le container escape est rare mais possible. Bonnes pratiques : utilisateur non-root dans le container, read-only filesystem, pas de capabilities inutiles, secrets via volume sécurisé (pas dans l'image), réseau isolé, registry privé. Le **Docker socket** (/var/run/docker.sock) : si le socket est monté dans un container → l'attaquant peut créer des containers avec des privilèges complets sur l'hôte → full host compromise.

**Kubernetes** : pods (la plus petite unité — 1+ containers), deployments (gestion du cycle de vie des pods), services (exposition réseau des pods), namespaces (isolation logique), ConfigMaps (configuration), Secrets (données sensibles — encodées en base64, PAS chiffrées par défaut → utiliser un KMS externe), Ingress (exposition HTTP/HTTPS externe ; l'API est figée au profit de Gateway API, et le contrôleur le plus répandu, Ingress NGINX, ne reçoit plus de correctifs depuis mars 2026[^ingress]). La sécurité K8s : **RBAC** (Role-Based Access Control — le mécanisme d'autorisation ; risque : cluster-admin attribué à tout le monde), **Network Policies** (segmentation réseau entre pods — par défaut, tous les pods peuvent communiquer entre eux), **Pod Security Standards** (baseline/restricted — restreindre les capabilities, forcer le non-root). Les risques majeurs : API server exposé sur Internet sans authentification, RBAC trop permissif, secrets en clair dans les ConfigMaps, images non vérifiées, et mouvement latéral entre pods (sans Network Policies, compromettre un pod = accéder à tous les pods du cluster). Le **service mesh** (Istio, Linkerd) ajoute le mTLS automatique entre tous les services, le rate limiting, et l'observabilité — couche d'infrastructure sécurité pour les microservices.

![Un nœud maître avec API Server, contrôleur, ordonnanceur et etcd ; deux nœuds avec Kubelet, Kube-Proxy et pods](../../../../assets/infrastructure-it-kubernetes-architecture.webp)

*Autant d’objets à maintenir : le plan de contrôle en vert (aujourd’hui appelé « control plane »), les nœuds en bleu, et les images qui tournent dans les pods. Image : Khtan66, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Kubernetes.png), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.fr).*

## Ce qui change quand un serveur ne vit que dix minutes

Sur un serveur classique, on installe un correctif. Un conteneur, lui, ne se répare pas : on reconstruit l'image, puis on remplace toutes les copies en service. C'est plus propre, mais cela demande de savoir quelles images tournent et depuis quand. Une image construite il y a un an contient les failles d'il y a un an, même si elle a été démarrée ce matin.

L'enquête change aussi. Le conteneur attaqué a pu disparaître avant que quelqu'un le regarde, avec ses fichiers et ses journaux. Il faut donc envoyer les journaux à l'extérieur en continu, garder les événements du cluster et savoir mettre un pod de côté sans le détruire. Prévoir ce geste à l'avance, et l'essayer une fois, évite de supprimer la seule preuve en voulant bien faire.

## Les droits dans Kubernetes demandent une lecture attentive

Certains droits ressemblent à de petites permissions et n'en sont pas. Pouvoir créer un pod dans un espace permet d'utiliser les comptes de service et de lire les secrets de cet espace. Selon les protections en place, cela permet aussi de monter le disque de la machine. Pouvoir lire les secrets revient à posséder tout ce qu'ils ouvrent.

On sépare donc les espaces par niveau de confiance et on applique le profil « restricted » partout où c'est possible. Le compte de service de chaque application ne reçoit que ses propres droits, et l'on ne monte pas son jeton dans un pod qui n'appelle jamais l'API. La plupart des applications n'ont aucun besoin de parler à Kubernetes.

## Avez-vous vraiment besoin d'un cluster ?

Kubernetes répond à des problèmes réels : beaucoup de services, des équipes nombreuses, des mises en ligne fréquentes. Il apporte aussi des mises à jour plusieurs fois par an, un réseau à comprendre, des certificats et une surface d'attaque supplémentaire. Pour trois applications internes, deux machines virtuelles bien tenues ou un service de conteneurs géré demandent beaucoup moins d'attention.

Le retrait d'Ingress NGINX donne un bon exemple de ce coût. Ce composant, présent dans une grande partie des clusters, ne reçoit plus de correctifs depuis mars 2026, et ses utilisateurs doivent le remplacer.[^ingress] Rien n'a cessé de fonctionner ce jour-là, ce qui est justement le danger : un cluster qui marche peut dépendre d'une pièce que plus personne ne répare.

[^ingress]: Kubernetes, [retrait d'Ingress NGINX](https://kubernetes.io/blog/2025/11/11/ingress-nginx-retirement/), 11 novembre 2025.

---
