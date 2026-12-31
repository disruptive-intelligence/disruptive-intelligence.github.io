---
title: Chapitre 19 — Lire l'audit de Kubernetes
source: Cyber/06 Détection & réponse/Détection & SOC/Attaque et détection dans le cloud.md
note: Attaque et détection dans le cloud
up:
- - Attaque et détection dans le cloud
  - ../index.md
- - Partie V — Les journaux
  - index.md
---

## 19.1 Une politique de journalisation

Kubernetes peut enregistrer chaque requête, avec quatre niveaux de détail. Le niveau `Metadata` note qui, quoi et quand. Les niveaux supérieurs ajoutent le contenu. Une politique raisonnable enregistre les métadonnées de presque tout, le contenu des demandes de création, et **jamais** le contenu des secrets.

```yaml
apiVersion: audit.k8s.io/v1
kind: Policy
omitStages: [RequestReceived]
rules:
  # Secrets et jetons : qui et quand, jamais le contenu
  - level: Metadata
    resources:
      - group: ""
        resources: [secrets, configmaps, serviceaccounts/token]
  # Commandes dans les pods
  - level: Metadata
    resources:
      - group: ""
        resources: [pods/exec, pods/attach, pods/portforward]
  # Créations et changements de droits : avec le contenu de la demande
  - level: Request
    verbs: [create, update, patch, delete]
    resources:
      - group: ""
        resources: [pods, serviceaccounts]
      - group: apps
      - group: rbac.authorization.k8s.io
  # Le reste
  - level: Metadata
```


Les règles sont lues dans l'ordre, et la première qui correspond s'applique. Dans un service géré, le fournisseur choisit la politique ; on active seulement l'envoi vers son système de journaux.

## 19.2 Quatre questions

Le programme suivant lit un journal d'audit et cherche quelques comportements typiques d'un pod compromis.

```python
"""audit.py : lire le journal d'audit de Kubernetes avec quatre questions en tête."""
import json
import sys


def examiner(e):
    qui, verbe = e["user"]["username"], e["verb"]
    objet = e.get("objectRef", {})
    quoi = "/".join(x for x in (objet.get("resource"), objet.get("subresource")) if x)
    compte_de_pod = qui.startswith("system:serviceaccount:")
    if qui == "system:anonymous" and e["responseStatus"]["code"] < 400:
        yield "accès anonyme accepté"
    if compte_de_pod and quoi == "secrets" and verbe in ("list", "get") and not objet.get("name"):
        yield "un pod liste des secrets"
    if verbe == "create" and quoi == "selfsubjectrulesreviews" and compte_de_pod:
        yield "un pod demande ce qu'il a le droit de faire"
    if quoi == "pods/exec":
        yield "commande lancée dans un pod"
    corps = e.get("requestObject", {}).get("spec", {})
    modele = corps.get("template", {}).get("spec", corps)
    if any(c.get("securityContext", {}).get("privileged") for c in modele.get("containers", [])):
        yield "conteneur privilégié demandé"
    if any("hostPath" in v for v in modele.get("volumes", [])):
        yield "disque de l'hôte demandé"


if __name__ == "__main__":
    for ligne in open(sys.argv[1], encoding="utf-8"):
        e = json.loads(ligne)
        for alerte in examiner(e):
            verdict = "accepté" if e["responseStatus"]["code"] < 400 else "refusé"
            print(f"{e['requestReceivedTimestamp'][11:19]}  {verdict:8} {alerte:44} {e['user']['username']}")
```


```text
10:41:12  accepté  un pod demande ce qu'il a le droit de faire  system:serviceaccount:reservation:default
10:41:15  refusé   un pod liste des secrets                     system:serviceaccount:reservation:default
10:41:16  accepté  un pod liste des secrets                     system:serviceaccount:reservation:default
10:44:50  refusé   conteneur privilégié demandé                 system:serviceaccount:reservation:default
10:44:50  refusé   disque de l'hôte demandé                     system:serviceaccount:reservation:default
11:20:00  accepté  commande lancée dans un pod                  adele@boussole.example
```


L'histoire se lit d'elle-même. À 10 h 41, le pod de réservation demande ce qu'il a le droit de faire. Une application normale ne pose jamais cette question. Trois secondes plus tard, il essaie de lire les secrets du système, puis ceux de son propre espace, avec succès. Puis il tente de déployer, sur tous les nœuds, un conteneur privilégié qui monte le disque de l'hôte. Le refus a sauvé le cluster.

La dernière ligne est différente. Adèle elle-même a ouvert une commande dans un pod. C'est peut-être légitime. On rapproche l'événement d'un ticket.

## 19.3 Ce que l'audit ne voit pas

Il voit les demandes faites à l'interface. Il ne voit ni ce qui s'exécute **dans** un conteneur, ni le trafic, ni les actions passées par `nodes/proxy`. Pour l'intérieur, on ajoute un outil d'observation du système, comme Falco ou Tetragon, ou l'agent d'un éditeur. Il signale un interpréteur de commandes lancé dans un conteneur qui n'en lance jamais, ou un programme écrit puis exécuté.

---
