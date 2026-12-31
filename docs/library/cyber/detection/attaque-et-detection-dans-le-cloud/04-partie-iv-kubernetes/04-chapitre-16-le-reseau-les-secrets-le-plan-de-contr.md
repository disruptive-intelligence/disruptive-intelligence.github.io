---
title: Chapitre 16 — Le réseau, les secrets, le plan de contrôle
source: Cyber/06 Détection & réponse/Détection & SOC/Attaque et détection dans le cloud.md
note: Attaque et détection dans le cloud
up:
- - Attaque et détection dans le cloud
  - ../index.md
- - Partie IV — Kubernetes
  - index.md
---

## 16.1 Le réseau plat

Dans un cluster neuf, tout pod peut parler à tout autre pod. Une faille dans le site public donne donc un accès réseau à la base de données de la paie, si elle s'y trouve. Les **politiques réseau** changent cela. On commence par tout refuser dans un espace de noms, puis on autorise les échanges connus.

```yaml
# 1. Tout refuser, en entrée et en sortie
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: tout-refuser
  namespace: reservation
spec:
  podSelector: {}
  policyTypes: [Ingress, Egress]
---
# 2. Autoriser la résolution de noms et la base de données
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: sorties-necessaires
  namespace: reservation
spec:
  podSelector:
    matchLabels: { app: site }
  policyTypes: [Egress]
  egress:
    - to:
        - namespaceSelector:
            matchLabels: { kubernetes.io/metadata.name: kube-system }
      ports:
        - { protocol: UDP, port: 53 }
        - { protocol: TCP, port: 53 }
    - to:
        - podSelector:
            matchLabels: { app: base }
      ports:
        - { protocol: TCP, port: 5432 }
```


La sortie vers Internet compte autant que l'entrée. Un pod qui ne peut joindre que deux adresses gêne considérablement un voleur de secrets. Attention : la politique n'a d'effet que si l'extension réseau du cluster la prend en charge. On le **vérifie** par un essai.

## 16.2 Les secrets

Un secret Kubernetes est codé, et non chiffré, dans la réponse de l'interface. Sa protection dépend des droits de lecture. On active le chiffrement de la base interne du cluster avec une clé du fournisseur. On préfère, pour les secrets importants, un coffre externe qui les fournit au démarrage. Et l'on évite les variables d'environnement, lisibles par quiconque peut inspecter le pod et souvent recopiées dans les journaux d'erreurs. C'est ainsi que les identifiants de la base ont été trouvés dans l'affaire UNC4899.

## 16.3 Le plan de contrôle

L'interface du cluster ne devrait pas être accessible depuis tout Internet. On la rend privée, ou l'on restreint les adresses. On vérifie que les requêtes **anonymes** sont refusées, que personne n'appartient au groupe `system:masters`, dont les droits ne peuvent être révoqués par les rôles, et qu'aucun tableau de bord n'est exposé.

Les services qui entourent le cluster comptent aussi. Docker, Redis, les plateformes de calcul d'IA : le ver PCPJack, décrit par SentinelOne en avril 2026, parcourt ces interfaces ouvertes, vole les identifiants et commence par supprimer les outils d'un groupe concurrent.[^pj]

## 16.4 L'outil de déploiement

Argo CD, Flux ou Jenkins possèdent souvent les droits les plus étendus du cluster. Ce sont les cibles préférées. On leur donne des droits **par projet**, on protège leur interface comme un accès d'administration, on ne laisse aucun jeton s'écrire dans un journal.

> **Fil rouge, épisode 2**
>
> Adèle passe `roles.py`, puis un vrai outil, sur le cluster de Boussole. L'agent de supervision, installé par un prestataire, dispose de tous les droits sur tout. Elle lui écrit. Réponse : « C'est la configuration recommandée. »
>
> Elle lit la documentation du produit. Page 212, un paragraphe décrit une configuration en lecture seule, avec onze lignes de droits. Elle l'applique un mardi matin. Tous les graphiques continuent de fonctionner, sauf un, que personne n'avait jamais ouvert.

[^pj]: SentinelLABS, [*PCPJack: Cloud Worm Evicts TeamPCP and Steals Credentials at Scale*](https://www.sentinelone.com/labs/cloud-worm-evicts-teampcp-and-steals-credentials-at-scale/), 2026.

---
