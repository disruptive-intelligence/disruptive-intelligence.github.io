---
title: Chapitre 36 — Comment les clouds sont attaqués
source: IT/06 Infrastructure & architecture/Cloud/Cloud — briques, flux et rattachement.md
note: Cloud — briques, flux et rattachement
up:
- - Cloud — briques, flux et rattachement
  - ../index.md
- - Partie VI — Sécuriser
  - index.md
---

## 36.1 Ce que montrent les enquêtes

Dans les incidents traités par Google au second semestre 2025, l'identité jouait un rôle dans la grande majorité des compromissions. L'exploitation de logiciels vulnérables est devenue la première porte d'entrée, devant les identifiants faibles ou absents. Le délai entre la publication d'une faille et son exploitation massive se compte désormais en *jours*[^c36-gth].

Il n'est donc pas nécessaire d'imaginer un pirate qui perce l'hyperviseur. Les intrus entrent par une application oubliée ou avec une vraie clé.

## 36.2 Le déroulement habituel

```mermaid
flowchart TB
  A["Entrée<br/>clé volée, application vulnérable,<br/>jeton d'un prestataire, appel trompeur"] --> B["Se repérer<br/>qui suis-je, que puis-je faire ?"]
  B --> C["S'élever<br/>rôle trop large, politique modifiable"]
  C --> D["S'installer<br/>nouvelle clé, nouvelle application,<br/>nouvelle fédération"]
  D --> E["Se cacher<br/>couper ou réduire les journaux"]
  E --> F1["Voler des données"]
  E --> F2["Détruire les sauvegardes<br/>et faire chanter"]
  E --> F3["Miner de la cryptomonnaie<br/>à vos frais"]
```


Chaque étape passe par l'API et laisse donc une ligne dans le journal d'audit. C'est une chance que les réseaux traditionnels n'offrent pas.

## 36.3 Six affaires, six leçons

**Capital One, 2019.** Une application mal configurée a permis de lire les métadonnées d'une machine et d'obtenir son identité, qui avait trop de droits. *Leçon : la taille du rôle décide de la taille du dégât.*

**Snowflake, 2024.** Des mots de passe volés sur des postes et une absence de second facteur. *Leçon : ce qui est facultatif ne sera pas activé.*

**Codefinger, 2025.** Des clés trouvées, puis un chiffrement par une fonction légitime. *Leçon : la détection d'un logiciel malveillant ne sert à rien quand il n'y en a pas.*

**Salesloft Drift, août 2025.** Des intrus ont volé les jetons d'un assistant de discussion relié aux outils de vente de centaines d'entreprises, et ont ainsi lu leurs données sans jamais voir de mot de passe[^c36-drift]. *Leçon : chaque application connectée est un compte de plus.*

**Storm-0501, 2025.** Un passage de l'annuaire interne vers le cloud, puis la destruction des sauvegardes. *Leçon : le pont entre les deux mondes est une cible.*

**Les mineurs de cryptomonnaie, chaque semaine.** Une clé publiée par erreur dans un dépôt de code, des machines puissantes créées dans des régions inutilisées, une facture de plusieurs dizaines de milliers d'euros. *Leçon : interdire les régions dont on ne se sert pas et poser une alerte de budget.*

## 36.4 Une intrusion heure par heure

Ce récit est fictif, mais chacune de ses étapes vient de cas publics.

*Mardi, 9 h 12.* Un développeur reçoit un appel d'un prétendu support, qui l'aide à « réenregistrer son second facteur ». Il lit un code à voix haute.

*9 h 20.* L'intrus ouvre une session dans l'annuaire et voit la liste des applications. Il ouvre l'outil de documentation et cherche « mot de passe », « clé » et « production ».

*9 h 41.* Une vieille page contient une clé d'accès pour un compte de sauvegarde. Elle fonctionne encore.

*9 h 55.* L'intrus demande à l'API qui il est, puis quels rôles il peut endosser. L'un d'eux a été créé « temporairement » en 2024 avec tous les droits.

*10 h 30.* Il crée une clé pour un autre compte et ajoute une application avec un nom banal, « SyncHelper ». Il a désormais trois entrées indépendantes.

*13 h 10.* Il partage l'instantané d'une base avec un compte extérieur. Aucun gros volume ne traverse le réseau de HELIOMED, et aucune alarme de débit ne sonne.

*Nuit suivante.* Il supprime les sauvegardes du compte. Celles du compte séparé résistent.

*Mercredi, 7 h 50.* Un message arrive par la messagerie interne, depuis le compte d'un collègue.

## 36.5 Où pouvait-on l'arrêter ?

| Moment | Ce qui l'aurait arrêté ou révélé |
|---|---|
| L'appel | Second facteur impossible à dicter ; procédure de rappel du support |
| La page de documentation | Recherche régulière de secrets ; clé expirée depuis longtemps |
| Le rôle de 2024 | Date de fin ; revue trimestrielle |
| La création de clé | Alerte immédiate, traitée en quelques minutes |
| Le partage d'instantané | Règle d'organisation qui l'interdit |
| La suppression | Verrouillage, qui a fonctionné |

Aucune de ces mesures n'est coûteuse. Aucune ne demande un produit nouveau. L'attaque a réussi dans *l'intervalle* entre des réglages que chacun croyait en place.

[^c36-gth]: Help Net Security, *Software vulnerabilities push credential abuse aside in cloud intrusions*, d'après le rapport Google Cloud Threat Horizons H1 2026, mars 2026. https://www.helpnetsecurity.com/2026/03/11/google-cloud-environments-cyber-threats-report/
[^c36-drift]: Google Threat Intelligence, *Widespread Data Theft Targets Salesforce Instances via Salesloft Drift*, août 2025. https://cloud.google.com/blog/topics/threat-intelligence/data-theft-salesforce-instances-via-salesloft-drift
