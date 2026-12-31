---
title: Chapitre 35 — Voir une identité détournée
source: Cyber/05 Hardening/Identités & accès/Gestion des identités et des accès (IAM).md
note: Gestion des identités et des accès (IAM)
up:
- - Gestion des identités et des accès (IAM)
  - ../index.md
- - Partie IX — Détecter et répondre
  - index.md
---

Un programme malveillant laisse des fichiers. Une identité volée ne laisse que des connexions réussies. Toute la difficulté est de distinguer une action autorisée d'une action **voulue**.

## 35.1 Les journaux indispensables

On ne détecte que ce que l'on enregistre. Quatre sources forment le minimum : les **connexions** du fournisseur d'identité, y compris les connexions non interactives et celles des applications, que l'on oublie d'activer ; les **modifications** de l'annuaire et de la configuration ; les journaux de sécurité des **contrôleurs de domaine** ; et l'**activité** dans les applications sensibles. La durée par défaut chez les fournisseurs est souvent de trente jours, moins que le temps qu'un attaquant patient passe à l'intérieur. On les exporte et on les garde un an.

## 35.2 Ce qu'il faut chercher

Les signaux utiles suivent les étapes d'une attaque.

|Étape|Signal|Pourquoi il est intéressant|
|-----|------|--------------------------|
|Tentative|Un même mot de passe essayé sur des centaines de comptes|Pulvérisation, invisible compte par compte|
|Entrée|Connexion réussie depuis un hébergeur ou un service d'anonymisation|Un salarié se connecte rarement depuis un serveur loué|
|Entrée|Connexion par code d'appareil|Presque toujours anormale si elle n'est pas utilisée|
|Installation|Nouvelle méthode d'authentification ajoutée peu après une connexion à risque|L'attaquant s'assure de revenir|
|Installation|Appareil enregistré hors des heures habituelles, au nom inhabituel|Contourne le changement de mot de passe|
|Installation|Règle de messagerie qui supprime ou déplace des messages|Signature classique de la fraude au virement|
|Progression|Consentement accordé à une application inconnue|Accès qui survit à tout|
|Progression|Secret ajouté à une application existante|Persistance discrète et puissante|
|Progression|Activation d'un rôle jamais utilisé|Élévation|
|Annuaire|Demandes de tickets en rafale, réplication depuis une machine qui n'est pas un contrôleur|Kerberoasting, vol de la base|
|Sortie|Volume téléchargé sans rapport avec l'habitude|Exfiltration|

## 35.3 Deux exemples de requêtes

Le langage KQL sert à interroger les journaux dans l'environnement de Microsoft. La première requête recherche les connexions par code d'appareil, la seconde rapproche une connexion risquée de l'ajout d'une méthode d'authentification dans l'heure qui suit.

```kusto
SigninLogs
| where TimeGenerated > ago(30d)
| where AuthenticationProtocol == "deviceCode"
| where ResultType == 0
| summarize Connexions = count(),
            Pays = make_set(Location),
            Adresses = make_set(IPAddress)
        by UserPrincipalName, AppDisplayName
| order by Connexions asc
```


```kusto
let risque = SigninLogs
    | where TimeGenerated > ago(7d)
    | where ResultType == 0
    | where RiskLevelDuringSignIn in ("medium", "high")
    | project Utilisateur = tolower(UserPrincipalName),
              HeureConnexion = TimeGenerated, IPAddress;
AuditLogs
| where TimeGenerated > ago(7d)
| where OperationName has "security info"
| extend Utilisateur = tolower(tostring(TargetResources[0].userPrincipalName))
| join kind=inner risque on Utilisateur
| where TimeGenerated between (HeureConnexion .. HeureConnexion + 1h)
| project Utilisateur, HeureConnexion, AjoutMethode = TimeGenerated,
          OperationName, IPAddress
```


Ces requêtes sont un point de départ. Les noms de champs évoluent, et chaque organisation doit retirer ses propres cas normaux. Le cours [Analyste SOC](../../../detection/analyste-soc/index.md) explique comment transformer une recherche en règle de détection entretenue.

## 35.4 Les leurres

Une technique peu coûteuse mérite d'être mieux connue. On crée un compte au nom alléchant, `svc-sauvegarde-admin`, sans aucun droit réel et que personne n'utilise. **Toute** tentative de connexion ou demande de ticket à son sujet est suspecte par définition. Une fausse clé d'accès déposée dans un dépôt interne remplit le même office. Ces pièges produisent très peu d'alertes, et presque toutes méritent d'être lues.

## 35.5 Les outils spécialisés

La catégorie *ITDR* rassemble des produits qui surveillent l'annuaire et le fournisseur d'identité, repèrent les configurations dangereuses et détectent les attaques connues. Ils apportent une expertise prête à l'emploi. L'enquête du SANS rappelle cependant que les organisations équipées sont compromises elles aussi, et que l'écart se situe surtout **entre l'alerte et le geste**.[^sans-itdr-4] Avant d'acheter, on vérifie donc que quelqu'un lira l'alerte à deux heures du matin et aura le droit de couper le compte.

[^sans-itdr-4]: SANS Institute, [*2026 State of Identity Threat Detection and Response*](https://www.sans.org/research/identity-threat-detection-response-report), mars 2026. Enquête déclarative, répondants surtout américains.

---
