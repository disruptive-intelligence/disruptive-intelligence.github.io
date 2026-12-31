---
title: Chapitre 14 — Le jeton dans le pod
source: Cyber/06 Détection & réponse/Détection & SOC/Attaque et détection dans le cloud.md
note: Attaque et détection dans le cloud
up:
- - Attaque et détection dans le cloud
  - ../index.md
- - Partie IV — Kubernetes
  - index.md
---

## 14.1 Une identité pour chacun

Chaque pod s'exécute avec un **compte de service**. Par défaut, un jeton de ce compte est déposé dans le conteneur, à un emplacement connu. Il permet de parler à l'interface du cluster.

La plupart des applications n'en ont aucun besoin. Un site de réservation affiche des chambres et n'administre pas Kubernetes. Le jeton est pourtant là, et c'est la première chose qu'un intrus cherche. Elastic décrit cette vérification dans une chaîne d'attaque attribuée à TeamPCP : si le jeton existe, un second programme parcourt les pods du cluster.[^el]

On le retire :

```yaml
apiVersion: v1
kind: ServiceAccount
metadata:
  name: reservation
  namespace: reservation
automountServiceAccountToken: false
```


## 14.2 Les droits du compte

Les jetons récents expirent et sont liés au pod, ce qui limite leur réemploi. Mais tant que l'intrus est dans le pod, il en obtient un nouveau. Ce sont donc les **droits** du compte qui comptent. Kubernetes les attribue par rôles. Certains valent bien plus que leur nom ne le laisse croire.

```python
"""roles.py : repérer les droits Kubernetes qui valent plus qu'ils n'en ont l'air."""

DANGERS = [
    ("*", "*", "tout sur tout"),
    ("get list watch", "secrets", "lit les secrets ; « list » suffit"),
    ("create", "pods", "crée un pod avec n'importe quel compte de l'espace de noms"),
    ("create", "pods/exec", "exécute une commande dans un pod existant"),
    ("create", "serviceaccounts/token", "fabrique un jeton pour un autre compte"),
    ("bind escalate", "clusterroles roles", "s'attribue des droits qu'il n'a pas"),
    ("impersonate", "users groups serviceaccounts", "se fait passer pour un autre"),
    ("create update patch", "clusterrolebindings rolebindings", "distribue des droits"),
    ("get create", "nodes/proxy", "parle directement aux nœuds, hors journal d'audit"),
]


def examiner(regles):
    for regle in regles:
        for verbes, ressources, effet in DANGERS:
            v = set(regle["verbs"]) & set(verbes.split()) or ("*" in regle["verbs"] and {"*"})
            r = set(regle["resources"]) & set(ressources.split()) or ("*" in regle["resources"] and {"*"})
            if v and r and not (verbes != "*" and {"*"} == v and {"*"} == r):
                yield f"{','.join(sorted(v))} sur {','.join(sorted(r))} : {effet}"


ROLES = {
    "lecture-equipe": [{"verbs": ["get", "list", "watch"], "resources": ["pods", "services", "configmaps"]}],
    "tableau-de-bord": [{"verbs": ["get", "list"], "resources": ["pods", "secrets", "nodes"]}],
    "agent-deploiement": [{"verbs": ["create", "update"], "resources": ["deployments", "pods"]}],
    "outil-supervision": [{"verbs": ["get"], "resources": ["nodes", "nodes/proxy"]}],
    "installe-par-le-fournisseur": [{"verbs": ["*"], "resources": ["*"]}],
}

if __name__ == "__main__":
    for nom, regles in ROLES.items():
        alertes = list(examiner(regles))
        print(f"{nom} : " + ("rien à signaler" if not alertes else ""))
        for a in alertes:
            print("   -", a)
```


```text
lecture-equipe : rien à signaler
tableau-de-bord : 
   - get,list sur secrets : lit les secrets ; « list » suffit
agent-deploiement : 
   - create sur pods : crée un pod avec n'importe quel compte de l'espace de noms
outil-supervision : 
   - get sur nodes/proxy : parle directement aux nœuds, hors journal d'audit
installe-par-le-fournisseur : 
   - * sur * : tout sur tout
```


Trois résultats surprennent souvent.

*Lister* les secrets suffit pour les lire, car la réponse contient leur contenu. Le droit `get` n'est pas nécessaire.

*Créer des pods* permet d'en créer un qui utilise n'importe quel compte de service du même espace de noms, et d'en récupérer les droits. Un agent de déploiement est donc aussi puissant que le plus puissant des comptes de l'espace où il déploie.

*Lire* `nodes/proxy` semble anodin et donne accès à l'interface des nœuds, donc à l'exécution de commandes dans leurs pods. La documentation officielle avertit que ce droit n'est pas un droit de lecture seule, et que les actions menées par ce chemin échappent au journal d'audit.[^rbac] Des outils de supervision le demandent couramment.

## 14.3 Les droits sur le cloud

Une application du cluster a parfois besoin d'accéder à un stockage ou à une base du fournisseur. Trois méthodes existent, de la pire à la meilleure.

| Méthode | Problème ou avantage |
|---|---|
| Une clé permanente dans un secret Kubernetes | Volable, éternelle |
| Le rôle du **nœud**, par les métadonnées | Tous les pods du nœud partagent ses droits |
| Une **identité par compte de service** (EKS Pod Identity ou IRSA, Workload Identity) | Temporaire, propre à chaque application |

Avec la troisième, on bloque l'accès des pods aux métadonnées du nœud. On ne garde au rôle du nœud que le strict nécessaire pour rejoindre le cluster et télécharger des images.

[^el]: Elastic Security Labs, [*TeamPCP container attack scenario*](https://www.elastic.co/security-labs/teampcp-container-attack-scenario), 2026.
[^rbac]: Kubernetes, [*Role Based Access Control Good Practices*](https://kubernetes.io/docs/concepts/security/rbac-good-practices/).

---
