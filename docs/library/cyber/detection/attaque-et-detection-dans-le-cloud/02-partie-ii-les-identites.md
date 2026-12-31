---
title: Partie II — Les identités
source: Cyber/06 Détection & réponse/Détection & SOC/Attaque et détection dans le cloud.md
note: Attaque et détection dans le cloud
up:
- - Attaque et détection dans le cloud
  - index.md
---

## Chapitre 5 — Clés, sessions et jetons

### 5.1 Permanent ou temporaire

Une **clé permanente** ne s'arrête jamais. Chez AWS, on la reconnaît à son préfixe, de quatre lettres, différent de celui des clés temporaires. Chez Google, c'est un fichier JSON associé à un compte de service. Chez Microsoft, c'est le secret d'une application, valable jusqu'à deux ans quand on le crée depuis le portail.

Un **accès temporaire** expire. Il se compose de plusieurs éléments, dont un jeton de session. Chez AWS, il dure de quinze minutes à trente-six heures selon la façon dont il est obtenu.

La première règle du domaine en découle : **supprimer les clés permanentes** partout où une identité temporaire peut les remplacer. Il en reste toujours quelques-unes. On les inventorie, on leur donne un propriétaire, on limite les adresses depuis lesquelles elles fonctionnent.

### 5.2 Que faire d'une clé trouvée

Une clé d'accès se retrouve dans un dépôt public. On suit cet ordre :

1. **désactiver** la clé, sans la supprimer, pour garder son identifiant dans les recherches ;
2. chercher **tous** ses usages dans le journal, dans **toutes les régions**, depuis la date de la fuite ;
3. chercher ce qu'elle a **créé** : utilisateurs, clés, rôles, sessions ;
4. révoquer les **sessions** issues de cette clé ;
5. corriger la cause.

L'étape 4 est la plus oubliée. Une clé permanente permet d'obtenir des accès temporaires. Désactiver la clé n'arrête pas forcément ceux qu'elle a déjà produits. AWS le rappelle : ils restent valables jusqu'à leur expiration, sauf à retirer les droits correspondants.[^rev]

### 5.3 Le jeton volé dans le navigateur

Un attaquant qui vole le cookie de session d'un administrateur n'a besoin ni de son mot de passe ni de son second facteur. Les parades relèvent de l'annuaire : sessions courtes pour les rôles sensibles, liaison du jeton à l'appareil, réévaluation en continu, poste d'administration séparé. Le cours [Gestion des identités et des accès (IAM)](../../hardening/gestion-des-identites-et-des-acces-iam/index.md) les détaille.

[^rev]: AWS, [*Disabling permissions for temporary security credentials*](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_control-access_disable-perms.html).

---


## Chapitre 6 — Lire une politique de droits

### 6.1 Chez AWS

Une politique AWS répond à quatre questions : qui, quoi, sur quoi, à quelles conditions.

```json
{
  "Effect": "Allow",
  "Action": ["s3:GetObject", "s3:ListBucket"],
  "Resource": [
    "arn:aws:s3:::boussole-photos",
    "arn:aws:s3:::boussole-photos/*"
  ],
  "Condition": {
    "StringEquals": { "aws:PrincipalOrgID": "o-exemple" }
  }
}
```


Une interdiction explicite l'emporte toujours. En l'absence d'autorisation, tout est refusé. Mais plusieurs politiques se combinent : celles de l'identité, celles de la ressource, les limites de permission, les garde-fous de l'organisation. Personne ne les additionne correctement de tête. On utilise l'analyseur du fournisseur.

La **politique de confiance** d'un rôle est un document distinct. Elle ne dit pas ce que le rôle peut faire, mais **qui peut l'endosser**. Une erreur à cet endroit ouvre le rôle au monde.

### 6.2 Chez Microsoft

Il existe deux systèmes, et cette dualité trompe tout le monde. Les **rôles Entra ID** administrent l'annuaire : utilisateurs, applications, politiques d'accès. Les **rôles Azure** administrent les ressources : machines, stockages, réseaux.

Un administrateur général d'Entra n'a, au départ, aucun droit sur les ressources Azure. Mais une action nommée `elevateAccess` lui permet de se les attribuer. Storm-0501 l'a utilisée. Cette opération est rarissime dans une exploitation normale, donc c'est un excellent signal d'alerte.

### 6.3 Chez Google

Les droits s'attribuent à un niveau, organisation, dossier, projet ou ressource, et se transmettent vers le bas. Un droit accordé par erreur en haut s'applique partout. Les anciens rôles de base, *propriétaire* et *éditeur*, donnent trop, et l'on évite de les employer.

La notion à surveiller est l'**usurpation de compte de service** : une identité autorisée à obtenir un jeton au nom d'une autre. C'est un mécanisme légitime, préférable aux fichiers de clés. C'est aussi une échelle, si le compte visé est puissant.

---


## Chapitre 7 — Les droits qui en cachent d'autres

### 7.1 L'élévation indirecte

Un compte sans aucun titre d'administrateur peut parfois le devenir en deux gestes. L'élévation repose rarement sur une faille. Elle vient d'un droit dont on n'a pas mesuré la portée.

| Droit accordé | Ce qu'il permet en réalité |
|---|---|
| Modifier la politique d'un utilisateur ou d'un rôle | S'attribuer n'importe quel droit |
| Créer une clé pour un autre utilisateur | Devenir cet utilisateur |
| Modifier la confiance d'un rôle | S'autoriser à l'endosser |
| Confier un rôle à un service (`iam:PassRole`) et créer ce service | Faire agir une machine ou une fonction à sa place |
| Modifier le code d'une fonction existante | Agir avec le rôle de cette fonction |
| Déployer une pile d'infrastructure avec création de rôles | Créer un administrateur, comme UNC6426 |
| Ajouter un secret à une application Entra | Agir au nom de l'application |
| Obtenir un jeton d'un compte de service Google | Agir en tant que ce compte |

### 7.2 Raisonner en graphe

On ne trouve pas ces chemins en lisant des politiques une par une. On les trouve en dessinant qui peut devenir qui. Des outils libres le font : PMapper ou Cloudsplaining pour AWS, AzureHound et BloodHound pour Azure et Entra. Les attaquants utilisent les mêmes. Le principe tient en quelques lignes.

```python
"""chemins.py : qui peut devenir administrateur, et par quel chemin ?"""
from collections import deque

# (départ, arrivée, moyen) : « départ » peut agir en tant que « arrivée »
LIENS = [
    ("stagiaire", "role-lecture", "peut endosser le rôle"),
    ("role-lecture", "cle-dans-bucket", "lit un fichier de configuration"),
    ("cle-dans-bucket", "compte-integration", "la clé y est écrite"),
    ("compte-integration", "role-deploiement", "peut endosser le rôle"),
    ("role-deploiement", "ADMIN", "crée une fonction avec un rôle administrateur"),
    ("pod-reservation", "role-noeud", "interroge le service de métadonnées"),
    ("role-noeud", "registre-images", "peut écrire dans le registre"),
    ("analyste", "role-journaux", "peut endosser le rôle"),
    ("prestataire", "ADMIN", "modifie ses propres droits"),
]


def chemin(depart, cible="ADMIN"):
    suivants = {}
    for a, b, moyen in LIENS:
        suivants.setdefault(a, []).append((b, moyen))
    file, vus = deque([(depart, [])]), {depart}
    while file:
        ici, trace = file.popleft()
        if ici == cible:
            return trace
        for b, moyen in suivants.get(ici, []):
            if b not in vus:
                vus.add(b)
                file.append((b, trace + [f"{moyen} -> {b}"]))
    return None


if __name__ == "__main__":
    for identite in ("stagiaire", "prestataire", "pod-reservation", "analyste"):
        trace = chemin(identite)
        print(f"{identite} : " + ("aucun chemin" if trace is None else f"{len(trace)} étape(s)"))
        for etape in trace or []:
            print("   ", etape)
```


```text
stagiaire : 5 étape(s)
    peut endosser le rôle -> role-lecture
    lit un fichier de configuration -> cle-dans-bucket
    la clé y est écrite -> compte-integration
    peut endosser le rôle -> role-deploiement
    crée une fonction avec un rôle administrateur -> ADMIN
prestataire : 1 étape(s)
    modifie ses propres droits -> ADMIN
pod-reservation : aucun chemin
analyste : aucun chemin
```


Le chemin du stagiaire compte cinq étapes. Chacune, prise seule, semble raisonnable, et chacune a probablement été validée par quelqu'un. L'ensemble donne à un stagiaire les clés de l'entreprise.

Il suffit de couper **un** maillon. Le plus rentable est celui que partagent le plus de chemins, ici le rôle de déploiement. On lui interdit de confier un rôle administrateur, et l'on supprime la clé qui traîne.

### 7.3 Les garde-fous

Trois mécanismes limitent les dégâts d'une erreur :

- la **limite de permission**, un plafond qu'un rôle ne peut dépasser, même si on lui accorde davantage ;
- la **politique d'organisation**, qui interdit une action dans tous les comptes, y compris à leurs administrateurs : couper les journaux, quitter l'organisation, utiliser une région inutile ;
- l'**élévation temporaire**, qui n'accorde les droits puissants qu'à la demande, pour une heure, avec un motif.

> **Fil rouge, épisode 1**
>
> Adèle lance un outil de cartographie sur les comptes de Boussole. Il y a 214 identités, dont 41 peuvent devenir administratrices. L'organigramme en compte trois.
>
> Parmi les 38 autres : un compte `ci-ancien`, créé en 2022 pour une chaîne d'intégration remplacée depuis. Sa clé n'a pas été utilisée depuis quatorze mois. Le développeur qui l'a créée travaille maintenant dans une fromagerie. Adèle ouvre un ticket pour la supprimer. Priorité : normale.

---


## Chapitre 8 — Entra ID, applications et consentements

Beaucoup d'entreprises ont leur cloud chez un fournisseur et leur annuaire chez Microsoft. L'annuaire est donc la porte de tous les autres.

### 8.1 L'application qui demande un accès

Une application peut demander à lire la messagerie ou les fichiers d'un utilisateur. Il clique sur « Accepter », et l'application reçoit un jeton durable, sans connaître son mot de passe. Changer le mot de passe n'y change rien.

On interdit donc aux utilisateurs d'autoriser seuls des applications, ou on limite ce droit à des éditeurs vérifiés et à des permissions anodines. On passe en revue les autorisations existantes, en commençant par celles qui couvrent **tous** les utilisateurs.

### 8.2 L'application qui agit seule

D'autres applications ont leurs propres droits, sans utilisateur. Leur identité s'appelle un *principal de service*. Elles disposent d'un secret ou d'un certificat, n'ont pas de second facteur, et appartiennent souvent à quelqu'un qui est parti.

Ajouter un secret à une application existante et puissante est une persistance très discrète. L'application continue de fonctionner normalement, avec une clé de plus. On surveille l'opération, et l'on préfère les identités managées ou la fédération, qui se passent de secret.

### 8.3 La fédération comme porte dérobée

Un domaine **fédéré** délègue la vérification des mots de passe à un serveur extérieur. Un administrateur peut en ajouter un. Storm-0501 a déclaré comme fédéré un domaine sous son contrôle, ce qui lui permettait de fabriquer des jetons au nom de presque n'importe qui.

La modification des réglages de fédération n'arrive pas une fois par an dans une entreprise. Elle mérite une alerte de la plus haute priorité et une vérification par téléphone.

### 8.4 Les comptes sans second facteur

La leçon de Storm-0501 se transforme en requête : quels comptes privilégiés n'ont **aucune méthode forte enregistrée** ? On traite cette liste avant toutes les autres. On protège aussi l'**enregistrement** d'une méthode, en exigeant un appareil connu ou un code temporaire remis en personne. Sinon, le premier arrivé s'en charge.

---
