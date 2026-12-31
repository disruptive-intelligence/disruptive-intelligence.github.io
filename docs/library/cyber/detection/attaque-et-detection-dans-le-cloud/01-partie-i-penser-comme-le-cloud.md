---
title: Partie I — Penser comme le cloud
source: Cyber/06 Détection & réponse/Détection & SOC/Attaque et détection dans le cloud.md
note: Attaque et détection dans le cloud
up:
- - Attaque et détection dans le cloud
  - index.md
---

## Chapitre 1 — Trois idées à désapprendre

### 1.1 Le réseau n'est plus la frontière

Dans un réseau d'entreprise, on protège un périmètre. Pour voler une base de données, il faut entrer, se déplacer, atteindre le serveur. Dans le cloud, la base s'administre par une interface accessible depuis Internet. Ce qui en protège l'accès n'est pas une distance, mais une **identité** et ses droits.

Une clé d'accès volée fonctionne donc depuis n'importe où. L'attaquant n'a pas besoin d'approcher.

### 1.2 Deux plans

Il faut distinguer deux façons d'agir sur une ressource.

Le **plan de contrôle** (*control plane*) sert à administrer : créer une machine, changer un droit, copier un disque. Le **plan de données** (*data plane*) sert à utiliser : lire un fichier, interroger une base, se connecter à une machine.

La distinction commande toute la surveillance. Les actions du plan de contrôle sont en général journalisées par défaut. Celles du plan de données ne le sont en général **pas**. On sait donc qui a créé un espace de stockage, et l'on ignore qui en a lu le contenu, sauf si l'on a demandé cet enregistrement et accepté son coût.

Kubernetes ajoute un troisième plan, avec sa propre interface, ses propres identités et son propre journal, à l'intérieur du premier.

### 1.3 Tout est programmable, y compris l'attaque

Créer cent machines prend une ligne. Effacer cent bases aussi. Une attaque qui demanderait des semaines dans un réseau classique se déroule en minutes. Google rapporte un cas de 2025 où un attaquant est passé d'un paquet npm piégé sur le poste d'un développeur à la destruction d'environnements de production en moins de soixante-douze heures.[^cth1]

La bonne nouvelle est symétrique : la défense est programmable elle aussi. Une réponse peut se déclencher en secondes, à condition d'avoir été écrite.

### 1.4 Les correspondances

| Notion | AWS | Microsoft Azure | Google Cloud |
|---|---|---|---|
| Compartiment d'isolement | Compte | Abonnement | Projet |
| Regroupement | Organisation | Groupe d'administration, locataire Entra | Organisation, dossiers |
| Identité de machine | Rôle IAM | Identité managée, principal de service | Compte de service |
| Garde-fou global | SCP, RCP | Azure Policy, verrous | Politiques d'organisation |
| Journal du plan de contrôle | CloudTrail | Journal d'activité, journaux Entra | Cloud Audit Logs |
| Détection native | GuardDuty | Defender for Cloud | Security Command Center |
| Kubernetes géré | EKS | AKS | GKE |

[^cth1]: Google Cloud, [*Cloud Threat Horizons Report, H1 2026*](https://services.google.com/fh/files/misc/cloud_threat_horizons_report_h12026.pdf), étude de cas UNC6426.

---


## Chapitre 2 — Par où l'on entre

### 2.1 Ce que montrent les chiffres

Google publie deux fois par an la répartition des accès initiaux observés sur sa plateforme. Au second semestre 2025, l'exploitation de **logiciels tiers non corrigés** est passée en tête, avec 44,5 % des cas contre 2,9 % six mois plus tôt. Les identifiants faibles ou absents ont reculé de 47,1 à 27,2 %, les erreurs de configuration à 21 %.[^cth2]

Les enquêtes de Mandiant, qui couvrent plusieurs fournisseurs et les services en ligne, donnent une autre image : un problème d'identité a servi d'accès initial dans 83 % des incidents.

Ces chiffres ne se contredisent pas. Les premiers décrivent des serveurs exposés, attaqués en masse par des robots. Les seconds décrivent des intrusions assez graves pour qu'on appelle une équipe d'enquête. On retient qu'il faut fermer les deux portes.

### 2.2 Cinq portes

- **La clé qui traîne** : dans un dépôt, un journal, une image, un ancien ordinateur. Le chapitre 5 lui est consacré.
- **L'application vulnérable** : une faille web donne l'exécution de code dans un conteneur, donc l'accès à l'identité de ce conteneur.
- **La personne** : appel au support, jeton de session volé, application malveillante à qui l'on accorde un accès.
- **Le tiers** : prestataire, outil de déploiement, service connecté. Le vol de jetons d'un service relié à Salesforce a touché des centaines d'entreprises en 2025.
- **La porte ouverte** : stockage public, tableau de bord sans mot de passe, port d'administration exposé.

### 2.3 La vitesse

Après la publication de la faille React2Shell (CVE-2025-55182), le 3 décembre 2025, Unit 42 a observé des attaques contre des services cloud dans les deux jours.[^u2] Google a vu des mineurs de cryptomonnaie installés en quarante-huit heures environ. Une politique de correction mensuelle ne répond pas à cette vitesse. Il faut une parade temporaire, comme une règle de pare-feu applicatif, disponible le jour même.

[^cth2]: Google Cloud, [*Cloud Threat Horizons Report, H1 2026*](https://services.google.com/fh/files/misc/cloud_threat_horizons_report_h12026.pdf), pages 6 à 9.
[^u2]: Unit 42, [*Understanding Current Threats to Kubernetes Environments*](https://unit42.paloaltonetworks.com/modern-kubernetes-threats/), 2026.

---


## Chapitre 3 — Quatre affaires pour comprendre

### 3.1 Crimson Collective : la clé oubliée

En septembre 2025, Rapid7 observe un groupe qui se nomme lui-même Crimson Collective.[^r7] Il part de **clés permanentes** divulguées, qu'il vérifie avec TruffleHog, un outil libre de recherche de secrets. Le nom de l'outil apparaît en clair dans les journaux.

La suite est presque scolaire. Créer un utilisateur. Lui donner un mot de passe et une clé. Lui attacher la politique d'administrateur. Dresser l'inventaire. Changer le mot de passe principal d'une base, en faire une copie, l'exporter vers un espace de stockage. Copier des disques et les rattacher à une machine neuve, dont le pare-feu est grand ouvert. Puis envoyer la demande de rançon, avec le service de messagerie de la victime.

Sur les comptes qui n'avaient pas le droit de créer un utilisateur, le groupe abandonnait le plus souvent.

### 3.2 Storm-0501 : du domaine au nuage

Ce groupe suivi par Microsoft attaquait des réseaux classiques. En 2025, il est décrit passant du réseau local au cloud, jusqu'à la destruction.[^st]

Il contrôle déjà l'annuaire local d'une grande entreprise. Il tente de se connecter à des comptes privilégiés d'Entra ID et se heurte au second facteur et à l'accès conditionnel. Il continue, d'un domaine à l'autre, et trouve enfin un compte **non humain**, synchronisé, administrateur général, **sans second facteur enregistré**. Il change son mot de passe dans l'annuaire local. La synchronisation le recopie dans le cloud. À la première connexion, le service lui propose poliment d'enregistrer un second facteur. Il enregistre le sien.

Il s'attribue ensuite tous les droits sur les abonnements, expose les stockages, copie les données, puis supprime les ressources et les sauvegardes. La demande de rançon arrive par messagerie d'entreprise.

Un seul compte oublié a annulé une politique de sécurité par ailleurs correcte.

### 3.3 UNC4899 : du développeur au coffre

Un développeur d'une entreprise de cryptomonnaie télécharge, sur son ordinateur personnel, une archive liée à un prétendu projet collaboratif. Il la transfère sur son poste de travail. Le programme qu'elle contient ouvre une porte à un groupe nord-coréen.[^cth3]

Avec les sessions déjà ouvertes du développeur, les attaquants entrent dans le cloud, puis dans Kubernetes. Ils modifient une configuration pour qu'elle écrive des jetons dans les journaux et obtiennent celui de l'outil de déploiement. Ils sortent d'un conteneur privilégié. Ils lisent le mot de passe d'une base de données dans les variables d'environnement d'un pod. Ils réinitialisent des comptes de clients et retirent plusieurs millions de dollars.

### 3.4 UNC6426 : la confiance déléguée

Un paquet npm piégé vole le jeton GitHub d'un développeur. L'attaquant l'utilise pour lancer un workflow qui, grâce à la fédération d'identité, obtient un rôle AWS. Ce rôle servait à déployer de l'infrastructure. Il avait donc le droit de créer des rôles. L'attaquant en crée un, administrateur.

Personne n'avait écrit de clé nulle part. La fédération fonctionnait comme prévu. Le rôle auquel elle menait était simplement trop puissant. Le cours [Chaîne logicielle et CI-CD](../../hardening/chaine-logicielle-et-ci-cd/index.md) traite la première moitié de cette histoire.

### 3.5 Le dessin commun

```mermaid
flowchart LR
    A["Identité<br/>volée ou trompée"] --> B["Reconnaissance<br/>qui suis-je, que puis-je ?"]
    B --> C["Élévation<br/>par un droit mal compris"]
    C --> D["Persistance<br/>compte, clé, confiance"]
    D --> E["Collecte<br/>copies, exports, partages"]
    E --> F["Impact<br/>vol, destruction, facture"]
    C -.-> G["Aveuglement<br/>des journaux"]
```


Aucune étape n'exige de faille au sens habituel. À chacune, une **autorisation existante** est utilisée pour un but que personne n'avait imaginé.

[^r7]: Rapid7, [*Crimson Collective: A New Threat Group Observed Operating in the Cloud*](https://www.rapid7.com/blog/post/tr-crimson-collective-a-new-threat-group-observed-operating-in-the-cloud/), octobre 2025.
[^st]: Microsoft, [*Storm-0501's evolving techniques lead to cloud-based ransomware*](https://www.microsoft.com/en-us/security/blog/2025/08/27/storm-0501s-evolving-techniques-lead-to-cloud-based-ransomware/), 27 août 2025.
[^cth3]: Google Cloud, [*Cloud Threat Horizons Report, H1 2026*](https://services.google.com/fh/files/misc/cloud_threat_horizons_report_h12026.pdf), études de cas UNC4899 et UNC6426.

---


## Chapitre 4 — La carte des techniques

MITRE tient une matrice consacrée au cloud, qui couvre les plateformes d'infrastructure, les fournisseurs d'identité, les suites bureautiques et les services en ligne.[^mitre] Les versions récentes ont scindé l'ancienne tactique « évasion des défenses » en deux : la **discrétion** (*Stealth*) et l'**affaiblissement des défenses** (*Defense Impairment*). La nuance est utile. Se connecter depuis un pays plausible relève de la première. Éteindre la journalisation relève de la seconde, et devrait toujours réveiller quelqu'un.

| Étape | Ce que fait l'attaquant | Où cela se voit |
|---|---|---|
| Accès initial | Utilise un compte valide | Journal de connexion, premier appel d'une clé |
| Découverte | Énumère comptes, rôles, stockages | Rafale d'appels en lecture, refus nombreux |
| Élévation | Change une politique, crée un rôle, endosse une identité | Journal du plan de contrôle |
| Persistance | Ajoute clé, compte, application, fédération | Journal du plan de contrôle, journal d'annuaire |
| Affaiblissement | Coupe un journal, exclut une source | Événement rare et explicite |
| Collecte | Copie un disque, exporte une base | Plan de contrôle |
| Exfiltration | Lit les objets, partage une copie | Plan de **données**, souvent absent |
| Impact | Supprime, chiffre, mine | Plan de contrôle, facture |

On utilise ce tableau pour un exercice instructif. Pour chaque ligne, on se demande : *si cela arrivait cette nuit, où est-ce que je le lirais ?* Les réponses « nulle part » forment le programme des semaines suivantes.

[^mitre]: MITRE ATT&CK, [matrice Cloud](https://attack.mitre.org/matrices/enterprise/cloud/).

---
