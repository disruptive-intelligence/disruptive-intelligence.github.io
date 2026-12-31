---
title: Partie VI — Détecter
source: Cyber/06 Détection & réponse/Détection & SOC/Attaque et détection dans le cloud.md
note: Attaque et détection dans le cloud
up:
- - Attaque et détection dans le cloud
  - index.md
---

## Chapitre 20 — Ce que donnent les outils du fournisseur

### 20.1 Les activer partout

GuardDuty, Defender for Cloud et Security Command Center analysent les journaux du fournisseur et produisent des alertes. Leur activation prend quelques minutes, dans tous les comptes et **toutes les régions**, y compris celles que l'on n'utilise pas. C'est le meilleur premier geste : on part de zéro et l'on obtient une centaine de détections.

Depuis peu, ces outils relient plusieurs signaux faibles en une seule alerte. GuardDuty appelle cela une **séquence d'attaque** et en propose pour les identifiants compromis, les données de stockage, les machines et les clusters.[^gd20]

### 20.2 Leurs limites

Ils ne connaissent pas votre organisation. Ils ignorent que `ci-ancien` ne devrait plus servir, que personne ne travaille le dimanche ou que tel stockage contient des dossiers médicaux. Ils ne voient pas non plus ce qui n'est pas journalisé. On les complète donc par des règles à soi.

[^gd20]: AWS, [*GuardDuty active finding types*](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_finding-types-active.html), familles `AttackSequence`.

---


## Chapitre 21 — Douze règles à écrire d'abord

On classe les règles selon leur **rareté** : un événement qui n'arrive jamais en temps normal produit une alerte fiable sans aucun réglage.

| N° | Ce que l'on cherche | Événement ou opération | Priorité |
|---|---|---|---|
| 1 | Journalisation coupée ou réduite | `StopLogging`, `DeleteTrail`, `PutEventSelectors` ; suppression de paramètres de diagnostic | Critique |
| 2 | Usage du compte racine | `userIdentity.type = Root` | Critique |
| 3 | Connexion d'un compte bris de glace | Journal de connexion | Critique |
| 4 | Élévation d'accès Azure | `Microsoft.Authorization/elevateAccess/action` | Critique |
| 5 | Domaine fédéré ajouté ou modifié | Audit Entra, réglages de domaine | Critique |
| 6 | Droits d'administrateur accordés | `AttachUserPolicy`, `AttachRolePolicy`, attribution de rôle | Haute |
| 7 | Nouvelle clé ou nouvel utilisateur | `CreateAccessKey`, `CreateUser`, secret ajouté à une application | Haute |
| 8 | Copie partagée à l'extérieur | `ModifySnapshotAttribute`, `ModifyDBSnapshotAttribute` | Haute |
| 9 | Confiance d'un rôle élargie | `UpdateAssumeRolePolicy` avec un compte inconnu | Haute |
| 10 | Clé endormie qui se réveille | Usage après 90 jours d'inactivité | Haute |
| 11 | Région jamais utilisée | Création de ressource hors liste | Moyenne |
| 12 | Suppressions en rafale | Bases, copies, clés de chiffrement, conteneurs de sauvegarde | Critique |

La règle 10 aurait suffi pour l'attaque du début de ce cours. Elle demande une liste des clés et de leur dernière utilisation, que tous les fournisseurs savent produire.

Voici la règle 1, écrite dans le format Sigma, que la plupart des outils savent convertir.

```yaml
title: Journalisation CloudTrail coupée ou réduite
status: experimental
logsource:
  product: aws
  service: cloudtrail
detection:
  selection:
    eventSource: cloudtrail.amazonaws.com
    eventName:
      - StopLogging
      - DeleteTrail
      - UpdateTrail
      - PutEventSelectors
  condition: selection
falsepositives:
  - Changement planifié par l'équipe chargée des journaux
level: critical
```


Et la règle 4, pour Microsoft Sentinel :

```sql
AzureActivity
| where OperationNameValue =~ "Microsoft.Authorization/elevateAccess/action"
| project TimeGenerated, Caller, CallerIpAddress, ActivityStatusValue, CorrelationId
```


Ces requêtes sont à essayer sur ses propres données. Les noms de tables et de champs varient selon la façon dont les journaux sont collectés.

---


## Chapitre 22 — Relier les points

### 22.1 Un événement n'est pas une histoire

Lister des stockages est banal. Créer un utilisateur arrive. Copier une base se fait chaque nuit. Réunis en trente minutes, sous une même identité, ces gestes racontent autre chose. On cherche donc des **suites** : plusieurs phases différentes, une même identité, une fenêtre courte.

```python
"""sequence.py : relier des événements CloudTrail anodins en une histoire inquiétante."""
import json
import sys
from collections import defaultdict
from datetime import datetime, timedelta

PHASES = {
    "GetCallerIdentity": "reconnaissance", "ListBuckets": "reconnaissance",
    "SimulatePrincipalPolicy": "reconnaissance", "ListUsers": "reconnaissance",
    "CreateUser": "persistance", "CreateAccessKey": "persistance", "CreateLoginProfile": "persistance",
    "AttachUserPolicy": "élévation", "PutUserPolicy": "élévation", "UpdateAssumeRolePolicy": "élévation",
    "StopLogging": "aveuglement", "DeleteTrail": "aveuglement", "PutEventSelectors": "aveuglement",
    "CreateDBSnapshot": "collecte", "ModifyDBSnapshotAttribute": "exfiltration",
    "PutBucketPolicy": "exfiltration", "DeleteObjects": "destruction", "ScheduleKeyDeletion": "destruction",
}
FENETRE = timedelta(hours=2)


def histoires(evenements, seuil=3):
    par_identite = defaultdict(list)
    for e in evenements:
        phase = PHASES.get(e["eventName"])
        if phase:
            quand = datetime.fromisoformat(e["eventTime"].replace("Z", "+00:00"))
            par_identite[e["userIdentity"]["arn"]].append((quand, phase, e))
    for identite, suite in par_identite.items():
        suite.sort(key=lambda x: x[0])
        debut = suite[0][0]
        retenus = [x for x in suite if x[0] - debut <= FENETRE]
        if len({phase for _, phase, _ in retenus}) >= seuil:
            yield identite, retenus


if __name__ == "__main__":
    evenements = [json.loads(ligne) for ligne in open(sys.argv[1], encoding="utf-8") if ligne.strip()]
    print(len(evenements), "événements lus")
    for identite, suite in histoires(evenements):
        print("ALERTE", identite)
        for quand, phase, e in suite:
            echec = f"  ({e['errorCode']})" if "errorCode" in e else ""
            print(f"  {quand:%H:%M:%S}  {phase:15} {e['eventName']}{echec}  depuis {e['sourceIPAddress']}")
```


```text
13 événements lus
ALERTE arn:aws:iam::111122223333:user/ci-ancien
  02:14:07  reconnaissance  GetCallerIdentity  depuis 203.0.113.77
  02:14:31  reconnaissance  ListBuckets  depuis 203.0.113.77
  02:15:02  reconnaissance  SimulatePrincipalPolicy  depuis 203.0.113.77
  02:16:40  persistance     CreateUser  depuis 203.0.113.77
  02:16:58  persistance     CreateAccessKey  depuis 203.0.113.77
  02:17:20  élévation       AttachUserPolicy  depuis 203.0.113.77
  02:19:05  aveuglement     StopLogging  (AccessDenied)  depuis 203.0.113.77
  02:31:44  collecte        CreateDBSnapshot  depuis 203.0.113.78
```


Le compte de sauvegarde, qui énumère et copie chaque nuit, n'est pas signalé : deux phases seulement. L'analyste non plus. La clé `ci-ancien` en réunit cinq.

La ligne `StopLogging (AccessDenied)` mérite l'attention. L'attaquant a tenté de couper le journal, et un garde-fou l'en a empêché. Une tentative refusée d'une action critique doit alerter **autant** qu'une réussite.

### 22.2 Le changement d'identité

Ce programme a une faiblesse, laissée volontairement. Le fichier contient un treizième événement, à 2 h 52 : le partage de la copie de la base. Il n'apparaît pas dans l'alerte, parce qu'il a été fait par `support2`, l'utilisateur créé à 2 h 16. L'attaquant a changé d'identité, et la suite de ses actions porte un autre nom. Une bonne détection suit ce lien : si A crée B, alors les actions de B prolongent l'histoire de A. De même quand A endosse un rôle. L'exercice 4 de l'annexe propose de l'ajouter.

### 22.3 L'habitude comme référence

Pour les événements ordinaires, on compare avec le passé : ce compte a-t-il déjà appelé ce service ? Depuis ce réseau ? À cette heure ? Les identités de **machines** s'y prêtent mieux que les humains, car leur comportement est monotone. Un rôle de déploiement qui, pour la première fois en un an, liste des utilisateurs, est plus suspect qu'un administrateur qui explore.

---


## Chapitre 23 — Les leurres et la chasse

### 23.1 Des pièges bon marché

On crée une clé d'accès sans aucun droit, et l'on dépose sa copie là où un voleur la cherchera : un fichier de configuration, une variable de la chaîne d'intégration, un partage. Toute utilisation déclenche une alerte. Aucune explication innocente n'existe, ou presque.

On fait de même avec un stockage au nom alléchant, un secret Kubernetes nommé `admin-token`, un compte de service qui ne sert à rien. Une demi-journée de travail fournit une détection qui ne produit pas de fausses alertes.

### 23.2 Dix questions de chasse

Une fois par mois, on cherche sans attendre d'alerte :

1. Quelles identités ont appelé un service pour la première fois ce mois-ci ?
2. Quelles clés ont plus de 90 jours, et lesquelles dorment ?
3. Quels rôles font confiance à un compte que nous ne connaissons pas ?
4. Quelles applications ont reçu un secret récemment ?
5. Quels comptes privilégiés n'ont pas de second facteur résistant ?
6. Quelles ressources existent dans des régions inutilisées ?
7. Quelles copies de disques ou de bases sont partagées ?
8. Quels pods s'exécutent avec des droits d'administrateur du cluster ?
9. Quelles images en production ne viennent pas de notre registre ?
10. Quels comptes n'envoient plus de journaux ?

Le cours [Vulnerability intelligence](../../vulnerabilites/vulnerability-intelligence/index.md) et le parcours consacré à la chasse montrent comment transformer une question en hypothèse vérifiable.

---
