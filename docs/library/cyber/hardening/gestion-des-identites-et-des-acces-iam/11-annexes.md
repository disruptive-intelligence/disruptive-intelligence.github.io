---
title: Annexes
source: Cyber/05 Hardening/Identités & accès/Gestion des identités et des accès (IAM).md
note: Gestion des identités et des accès (IAM)
up:
- - Gestion des identités et des accès (IAM)
  - index.md
---

## Annexe A — Auto-évaluation en vingt questions

Compter un point par réponse positive que l'on saurait **démontrer** à un tiers en moins d'une heure.

- [ ] Tous les comptes d'administration utilisent une méthode résistante à l'hameçonnage, sans repli.
- [ ] Les protocoles d'authentification anciens sont bloqués.
- [ ] La connexion par code d'appareil est bloquée ou réservée à une liste nommée.
- [ ] L'ajout d'une méthode d'authentification et l'enregistrement d'un appareil sont protégés.
- [ ] Les utilisateurs ne peuvent pas autoriser seuls une application tierce.
- [ ] Les administrateurs du cloud ne sont pas synchronisés depuis l'annuaire interne.
- [ ] Deux comptes de secours existent, et ont été testés dans les six derniers mois.
- [ ] Le support dispose d'une procédure écrite avec rappel sur un numéro connu.
- [ ] Le support ne peut pas réinitialiser un compte à privilèges.
- [ ] Chaque externe a un parrain et une date de fin.
- [ ] Un départ ferme automatiquement les accès principaux.
- [ ] Les droits de l'ancien poste expirent après une mobilité.
- [ ] Les accès exceptionnels expirent par défaut.
- [ ] La dernière revue a retiré des droits, et ce retrait a été vérifié.
- [ ] Les administrateurs utilisent un compte et un poste séparés.
- [ ] Le mot de passe administrateur local est unique sur chaque machine.
- [ ] Chaque compte de service a un propriétaire.
- [ ] Aucune clé permanente ne se trouve dans les chaînes de déploiement.
- [ ] Les journaux de connexion sont conservés un an, hors de la plateforme d'origine.
- [ ] La révocation complète d'un compte a été répétée et chronométrée.

En dessous de huit, les trente premiers jours du chapitre 40 sont la priorité. Entre huit et quinze, le socle existe et la gouvernance reste à construire. Au-delà, l'effort porte sur les machines, les agents et la mesure.


## Annexe B — Modèle de politique d'accès

> **1. Objet.** Cette politique fixe les règles d'accès aux systèmes et aux informations. Elle s'applique à toute personne et à tout programme.
>
> **2. Principes.** Tout accès est rattaché à une identité unique, justifié par un besoin, limité à ce besoin, tracé et révocable à tout moment.
>
> **3. Identités.** Les ressources humaines font autorité pour les salariés. Tout externe a un parrain salarié et une date de fin qui ne dépasse pas son contrat. Les comptes partagés sont interdits, sauf dérogation écrite.
>
> **4. Authentification.** Plusieurs facteurs sont exigés pour tous. Une méthode résistante à l'hameçonnage est exigée pour l'administration, la finance et la direction. Une solution sans téléphone personnel est toujours proposée.
>
> **5. Droits.** Les droits découlent du rôle. Tout accès supplémentaire est demandé, approuvé par le propriétaire de la ressource et limité à [trois] mois, renouvelables.
>
> **6. Privilèges.** L'administration s'exerce avec un compte et un poste dédiés, par une élévation temporaire et motivée.
>
> **7. Mobilité et départ.** Les droits de l'ancien poste expirent sous [trente] jours. Les accès sont fermés le jour du départ, et immédiatement en cas de départ conflictuel.
>
> **8. Revues.** Les accès à privilèges sont revus chaque trimestre, les accès sensibles chaque semestre, les rôles chaque année. L'absence de réponse entraîne le retrait.
>
> **9. Comptes techniques et agents.** Chacun a un propriétaire, une finalité, une date de revue et un moyen d'arrêt.
>
> **10. Dérogations.** Elles sont écrites, motivées, limitées à [six] mois et recensées.
>
> **11. Contrôle.** Les journaux de connexion sont conservés [douze] mois pour la sécurité. Leur usage est décrit dans l'information remise aux salariés.

Les valeurs entre crochets sont à adapter.


## Annexe C — Fiche réflexe du support

> **Quelqu'un demande une réinitialisation, un nouveau téléphone ou une désactivation du second facteur.**
>
> 1. Prenez le nom et la demande. Ne confirmez aucune information.
> 2. Dites : « Je vous rappelle sur votre numéro enregistré. » Raccrochez.
> 3. Rappelez le numéro du **système des ressources humaines**. S'il a changé depuis moins de trente jours, passez au responsable.
> 4. Faites confirmer par le responsable, joint par un canal interne, en vidéo ou en personne.
> 5. Remettez un code temporaire d'une heure. Jamais de mot de passe par message.
> 6. Consignez. La personne reçoit un avis sur tous ses canaux.
>
> **Arrêtez et prévenez la sécurité si** l'appelant insiste, se dit pressé, cite un dirigeant, refuse le rappel, ou si le compte est à privilèges.
>
> **Vous avez toujours le droit de refuser.** La direction l'a signé.


## Annexe D — Fiche d'une identité non humaine

|Champ|À renseigner|
|-----|------------|
|Nom et type|Compte de service, clé, identité managée, agent|
|Propriétaire et suppléant|Deux personnes, jamais une équipe seule|
|Finalité|Une phrase compréhensible par un non-technicien|
|Ressources atteintes et droits|Lecture, écriture, administration|
|Origine autorisée|Machines, réseaux, dépôt, branche|
|Secret|Aucun, coffre, durée de vie|
|Conséquence d'un arrêt|Ce qui cesse de fonctionner, et qui appeler|
|Création, dernière utilisation, prochaine revue|Trois dates|
|Méthode de révocation|Et date du dernier test|


## Annexe E — Exercices et corrigés

**Exercice 1. Le stagiaire puissant.** Un stagiaire de l'atelier peut lire les fiches de paie. Aucune ligne de l'annuaire ne le mentionne. Par où cherchez-vous ?

*Corrigé.* Il faut raisonner en droits effectifs. On part de la ressource et non de la personne : quels groupes donnent accès au dossier de la paie, quels groupes contiennent-ils à leur tour ? On trouve souvent un groupe très large, « Utilisateurs du site », ajouté un jour de panne pour dépanner. La correction ne consiste pas à retirer le stagiaire, mais à retirer ce groupe.

**Exercice 2. Le compte coupé qui bouge encore.** À 10 h 05, vous désactivez un compte compromis. À 10 h 40, des fichiers sont toujours téléchargés en son nom. Expliquez.

*Corrigé.* Les jetons d'accès émis avant la coupure restent valables jusqu'à leur expiration, dans les applications qui ne vérifient pas en continu. Une application autorisée par l'utilisateur, ou un appareil frauduleux, peut aussi agir séparément. Il fallait révoquer les sessions, puis vérifier appareils et consentements.

**Exercice 3. La revue parfaite.** Une campagne se termine à 100 % dans les délais avec 0 retrait sur 9 000 lignes. Votre directeur vous félicite. Que répondez-vous ?

*Corrigé.* Que la campagne n'a rien contrôlé. Il est très improbable que 9 000 droits soient tous justes. On propose de retirer d'office les droits inutilisés depuis quatre-vingt-dix jours, de revoir les rôles plutôt que les personnes, et de ne présenter que les accès sensibles avec leur dernière utilisation.

**Exercice 4. Le connecteur pratique.** Le service marketing veut relier un outil d'IA à la messagerie de l'entreprise. L'éditeur demande « lecture et écriture de toutes les boîtes ». Que faites-vous ?

*Corrigé.* On cherche d'abord l'usage réel, qui concerne probablement une boîte partagée. On limite l'autorisation à celle-ci, en lecture si l'envoi peut rester humain. On nomme un propriétaire, on fixe une date de revue, on note comment révoquer, et l'on interroge l'éditeur sur la conservation des jetons. Si l'éditeur ne sait pas fonctionner avec moins, c'est une information sur l'éditeur.

**Exercice 5. Construire une règle.** Écrivez en une phrase une règle d'accès conditionnel pour la modification des coordonnées bancaires des fournisseurs.

*Corrigé.* Par exemple : « Seuls les membres du rôle *Référentiel fournisseurs*, depuis un appareil géré, avec une clé résistante présentée depuis moins de dix minutes, peuvent modifier un compte bancaire ; la modification prend effet après validation par une autre personne. » On y trouve l'identité, l'appareil, la fraîcheur de la preuve et la séparation des tâches.

**Exercice 6. Deux annuaires.** Un administrateur général du cloud est synchronisé depuis l'annuaire interne. Décrivez en trois étapes ce qu'un attaquant déjà administrateur du domaine peut faire, et la mesure qui l'arrête.

*Corrigé.* Il change le mot de passe local, attend la synchronisation, se connecte au cloud et enregistre sa propre méthode si aucune n'existe. La mesure décisive est d'utiliser des comptes d'administration créés dans le cloud, avec une clé physique déjà enregistrée.

**Exercice 7. Le certificat du dimanche.** Lundi matin, personne ne peut entrer dans l'application de paie. Les autres applications fonctionnent. Quelle est votre première hypothèse, et comment l'éviter à l'avenir ?

*Corrigé.* Le certificat de signature SAML de cette application a expiré ou vient d'être renouvelé d'un seul côté. On vérifie sa date dans la console, on importe le nouveau certificat chez l'éditeur, et l'on teste. Pour l'avenir, on tient la liste des échéances avec deux personnes prévenues à soixante et à trente jours, et l'on préfère les échanges de métadonnées automatiques quand l'application les accepte.

**Exercice 8. La fusion.** Votre entreprise rachète une société de 200 personnes. La direction veut un accès commun « lundi ». Que proposez-vous ?

*Corrigé.* Inviter les personnes concernées dans votre environnement collaboratif, avec authentification forte exigée et accès limité à un espace commun. Cela se fait en une journée et ne relie pas les réseaux. L'approbation entre annuaires attend un état des lieux : nombre d'administrateurs, comptes inactifs, sauvegardes, traces d'intrusion. On annonce une date pour la suite, afin que la solution provisoire ne soit pas contournée.


## Annexe F — Glossaire

- **ABAC** : autorisation fondée sur des attributs de la personne, de la ressource et du contexte.
- **Accès conditionnel** : décision d'accès prise à chaque demande en fonction de signaux.
- **Annuaire** : base qui conserve les identités, leurs attributs et leurs groupes.
- **Assertion** : attestation signée délivrée par un fournisseur d'identité, dans le vocabulaire SAML.
- **Attaquant du milieu** : relais placé entre la victime et le vrai service pour capter la session.
- **Bastion** : point de passage obligé et surveillé pour administrer des systèmes.
- **Bourrage d'identifiants** : essai automatique de couples volés sur d'autres services.
- **CAE** : évaluation continue de l'accès, qui coupe une session peu après un événement critique.
- **CIAM** : gestion des identités des clients et des usagers.
- **Clé d'accès** (*passkey*) : moyen d'authentification par paire de clés, propre à chaque site.
- **Code d'appareil** : procédure OAuth pour appareils sans clavier, détournée par l'hameçonnage.
- **Compte de service** : compte utilisé par un programme.
- **DBSC** : mécanisme liant une session web à la puce de l'appareil.
- **DPoP** : preuve de possession d'une clé, jointe à chaque requête OAuth.
- **Droits effectifs** : droits réellement exercés après prise en compte de tous les héritages.
- **eIDAS** : règlement européen sur l'identification électronique et les services de confiance.
- **Fédération** : confiance accordée à l'authentification faite par une autre organisation.
- **FIDO2, WebAuthn** : normes d'authentification par clés cryptographiques.
- **Fournisseur d'identité** (*IdP*) : service qui authentifie et délivre des attestations.
- **IGA** : gouvernance et administration des identités.
- **ITDR** : détection et réponse aux menaces visant les identités.
- **JIT** (*just in time*) : octroi d'un droit au moment du besoin, pour une durée courte.
- **JML** : arrivées, mobilités et départs.
- **JWT** : jeton au format JSON signé, lisible par celui qui le détient.
- **Kerberoasting** : cassage hors ligne du mot de passe d'un compte de service à partir d'un ticket.
- **Kerberos** : protocole d'authentification par tickets d'Active Directory.
- **LAPS** : renouvellement automatique du mot de passe administrateur local.
- **MFA** : authentification à plusieurs facteurs de natures différentes.
- **NHI** : identité non humaine.
- **OAuth 2.0** : cadre de délégation d'accès entre applications.
- **OpenID Connect** : couche d'authentification bâtie sur OAuth.
- **PAM** : gestion des accès à privilèges.
- **PKCE** : protection de l'échange du code d'autorisation OAuth.
- **Pulvérisation** : essai d'un mot de passe courant sur de nombreux comptes.
- **RBAC** : autorisation fondée sur des rôles.
- **ReBAC** : autorisation fondée sur des relations entre objets.
- **Recertification** : revue périodique des droits.
- **SAML** : norme d'échange d'attestations fondée sur XML.
- **SCIM** : norme de création et de suppression automatiques de comptes.
- **Séparation des tâches** : interdiction de cumuler des droits incompatibles.
- **SPIFFE** : norme d'identité pour les services logiciels.
- **SSO** : connexion unique.
- **Tiering** : cloisonnement de l'administration par niveaux de sensibilité.
- **Zero standing privilege** : absence de droit d'administration permanent.
- **Zero trust** : modèle sans confiance implicite liée au réseau.

<<fin>>


## Annexe G — Pour aller plus loin

Le guide de l'**ANSSI** sur l'administration sécurisée d'Active Directory et celui sur l'authentification multifacteur constituent la meilleure base en français. La série **NIST SP 800-63** est gratuite, précise et moins aride qu'on ne le croit ; on commence par le volume B. La documentation d'**OpenID** et le **RFC 9700** s'adressent à ceux qui raccordent des applications. Pour pratiquer, **Keycloak** s'installe en une heure et permet d'observer de vrais jetons, et **BloodHound** montre, dans un laboratoire, à quoi ressemble un annuaire vu par un attaquant.

Dans la Bibliothèque, [Active Directory](../../../it/active-directory/active-directory/index.md), [Certificats numériques et PKI en entreprise](../../cryptographie/certificats-numeriques-et-pki-en-entreprise/index.md), [Cloud — briques, flux et rattachement](../../../it/infrastructure/cloud-briques-flux-et-rattachement/index.md), [Analyste SOC](../../detection/analyste-soc/index.md), [Réponse à incident](../../detection/reponse-a-incident/index.md) et [IA et sécurité](../../ia/ia-et-securite/index.md) prolongent directement ce cours, de même que les fiches [Moindre privilège](../../notions/moindre-privilege.md), [Zero Trust](../../notions/zero-trust.md) et [MFA](../../notions/mfa.md).


## Annexe H — Deux ateliers à faire soi-même

Ces deux programmes utilisent uniquement la bibliothèque standard de Python. Ils ne se connectent à rien et ne modifient rien.

### Atelier 1 : croiser le personnel et l'annuaire

Le premier reproduit le geste d'Inès au chapitre 3. Il lit deux exports au format CSV, l'un des ressources humaines, l'autre de l'annuaire, et signale les écarts. On crée d'abord deux petits fichiers d'essai.

```text
personnel.csv
matricule;nom;fin
1001;Inès Caradec;
1002;Paul Renaud;2026-09-30
1003;Lina Morel;2027-03-31

comptes.csv
compte;matricule;actif;derniere_connexion
i.caradec;1001;oui;2026-12-30
p.renaud;1002;oui;2026-12-12
l.morel;1003;oui;2026-08-02
svc-etiquettes;;oui;2026-12-31
t.essai;;oui;
a.ancien;0990;non;2024-01-10
```


```python
import csv
from datetime import date, datetime

AUJOURDHUI = date(2026, 12, 31)      # en production : date.today()
INACTIF_APRES = 90                   # jours

def lire(chemin):
    with open(chemin, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f, delimiter=";"))

def jour(texte):
    return datetime.strptime(texte, "%Y-%m-%d").date() if texte else None

def constats(personnel, comptes):
    connus = {p["matricule"]: p for p in personnel}
    for c in comptes:
        if c["actif"] != "oui":
            continue
        personne = connus.get(c["matricule"])
        if personne is None:
            yield "sans titulaire", c["compte"], "aucune fiche correspondante"
        else:
            fin = jour(personne["fin"])
            if fin and fin < AUJOURDHUI:
                retard = (AUJOURDHUI - fin).days
                yield "départ non traité", c["compte"], f"{retard} jours après la fin"
        vu = jour(c["derniere_connexion"])
        if vu is None:
            yield "jamais utilisé", c["compte"], "aucune connexion"
        elif (AUJOURDHUI - vu).days > INACTIF_APRES:
            yield "inactif", c["compte"], f"{(AUJOURDHUI - vu).days} jours"

if __name__ == "__main__":
    for motif, compte, detail in sorted(constats(lire("personnel.csv"), lire("comptes.csv"))):
        print(f"{motif:<18} {compte:<18} {detail}")
```


Le résultat se lit ligne par ligne :

```text
départ non traité  p.renaud           92 jours après la fin
inactif            l.morel            151 jours
jamais utilisé     t.essai            aucune connexion
sans titulaire     svc-etiquettes     aucune fiche correspondante
sans titulaire     t.essai            aucune fiche correspondante
```


La première ligne est la plus grave, et un détail devrait vous faire réagir : Paul Renaud est parti le 30 septembre, et son compte s'est connecté **le 12 décembre**. Ce n'est plus de l'hygiène, c'est un incident à examiner. Pour prolonger l'exercice, ajoutez cette règle au programme : une connexion postérieure à la date de fin doit apparaître en tête.

Avec de vraies données, travaillez dans un dossier protégé et supprimez les exports ensuite. Ce sont des données personnelles.

### Atelier 2 : pourquoi une application doit tout vérifier

Le second fabrique des jetons et montre ce qui se passe quand on les altère. Il utilise une clé partagée, plus simple à lire que la paire de clés employée en réalité.

```python
import base64
import hashlib
import hmac
import json
import time

CLE = b"cle-de-demonstration-uniquement"

def coder(donnees):
    return base64.urlsafe_b64encode(donnees).rstrip(b"=").decode()

def decoder(texte):
    return base64.urlsafe_b64decode(texte + "=" * (-len(texte) % 4))

def emettre(contenu):
    corps = ".".join(coder(json.dumps(x).encode()) for x in ({"alg": "HS256", "typ": "JWT"}, contenu))
    return corps + "." + coder(hmac.new(CLE, corps.encode(), hashlib.sha256).digest())

def verifier(jeton, emetteur, destinataire):
    entete, contenu, signature = jeton.split(".")
    if json.loads(decoder(entete)).get("alg") != "HS256":
        return "refusé : algorithme inattendu"
    attendu = hmac.new(CLE, f"{entete}.{contenu}".encode(), hashlib.sha256).digest()
    if not hmac.compare_digest(attendu, decoder(signature)):
        return "refusé : signature invalide"
    c = json.loads(decoder(contenu))
    if c.get("iss") != emetteur:
        return "refusé : émetteur inconnu"
    if c.get("aud") != destinataire:
        return "refusé : jeton destiné à une autre application"
    if c.get("exp", 0) <= time.time():
        return "refusé : jeton périmé"
    return f"accepté : {c['sub']}"

if __name__ == "__main__":
    base = {"iss": "https://identite.exemple.fr", "aud": "conges",
            "sub": "u-1001", "role": "salarie", "exp": int(time.time()) + 300}
    bon = emettre(base)
    e, _, s = bon.split(".")
    trafique = ".".join([e, coder(json.dumps({**base, "role": "admin"}).encode()), s])
    sans = ".".join([coder(b'{"alg":"none"}'), bon.split(".")[1], ""])
    essais = {"jeton normal": bon,
              "rôle modifié": trafique,
              "sans signature": sans,
              "autre application": emettre({**base, "aud": "paie"}),
              "périmé": emettre({**base, "exp": int(time.time()) - 1})}
    print("lisible sans clé :", json.loads(decoder(bon.split(".")[1]))["role"])
    for nom, jeton in essais.items():
        print(f"{nom:<18}", verifier(jeton, "https://identite.exemple.fr", "conges"))
```


Il affiche :

```text
lisible sans clé : salarie
jeton normal       accepté : u-1001
rôle modifié       refusé : signature invalide
sans signature     refusé : algorithme inattendu
autre application  refusé : jeton destiné à une autre application
périmé             refusé : jeton périmé
```


La première ligne rappelle qu'un jeton est lisible par tous. Pour bien comprendre les suivantes, supprimez les vérifications une à une et relancez. Sans le contrôle du destinataire, un jeton obtenu pour l'application des congés ouvre celle de la paie. Sans le contrôle de l'algorithme, certaines bibliothèques anciennes acceptaient un jeton sans signature du tout. Dans un vrai projet, ces contrôles sont confiés à une bibliothèque reconnue. L'atelier sert à savoir ce qu'on lui demande.
