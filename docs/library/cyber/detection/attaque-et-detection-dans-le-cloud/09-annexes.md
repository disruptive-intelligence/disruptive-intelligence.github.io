---
title: Annexes
source: Cyber/06 Détection & réponse/Détection & SOC/Attaque et détection dans le cloud.md
note: Attaque et détection dans le cloud
up:
- - Attaque et détection dans le cloud
  - index.md
---

## Annexe A — Auto-évaluation en vingt questions

- [ ] La détection native est active dans tous les comptes et toutes les régions.
- [ ] Les journaux de gestion sont conservés un an dans un compte séparé.
- [ ] Personne ne peut les supprimer, administrateurs compris.
- [ ] Les accès aux données sensibles sont journalisés.
- [ ] L'audit de Kubernetes est actif et quelqu'un le consulte.
- [ ] Aucun humain n'utilise de clé permanente.
- [ ] Chaque clé restante a un propriétaire et une restriction d'origine.
- [ ] Aucun compte privilégié n'est sans second facteur résistant.
- [ ] Les comptes d'administration du cloud ne sont pas synchronisés depuis l'annuaire local.
- [ ] Les utilisateurs ne peuvent pas autoriser seuls une application.
- [ ] Nous connaissons la liste des identités qui peuvent devenir administratrices.
- [ ] La seconde version du service de métadonnées est obligatoire.
- [ ] L'accès public aux stockages est bloqué pour l'organisation.
- [ ] Le partage de copies vers l'extérieur est interdit.
- [ ] Les pods qui n'en ont pas besoin n'ont pas de jeton.
- [ ] Aucun conteneur applicatif n'est privilégié.
- [ ] Une politique réseau par défaut refuse le trafic dans les espaces sensibles.
- [ ] Au moins un leurre est en place, et il a été essayé.
- [ ] Nous savons révoquer une session, et l'avons fait en exercice.
- [ ] Une dépense anormale déclenche une alerte le jour même.

Moins de sept : le premier mois du chapitre 28. De sept à quatorze : le premier semestre. Au-delà : simuler, mesurer, automatiser.


## Annexe B — Fiche réflexe : une clé cloud a fuité

1. Noter l'heure et l'identifiant de la clé.
2. La **désactiver**, sans la supprimer.
3. Révoquer les sessions qu'elle a ouvertes, et celles des rôles qu'elle a endossés.
4. Chercher tous ses appels, toutes régions, depuis la date probable de la fuite.
5. Lister ce qu'elle a **créé**. Pour chaque identité, recommencer à l'étape 2.
6. Vérifier les partages de copies et les suppressions programmées de clés de chiffrement.
7. Exporter et verrouiller les journaux.
8. Contacter le support du fournisseur.
9. Établir ce qui a été lu. Prévenir les personnes chargées des notifications.
10. Trouver où la clé se trouvait, et la remplacer par une identité temporaire.


## Annexe C — Atelier : un cluster d'essai

*Durée : une demi-journée. Avec un cluster local (kind ou minikube) sur sa propre machine, sans compte cloud. Non rejoué pour la rédaction.*

**Regarder le jeton.** Créer un pod ordinaire, y ouvrir une commande, afficher le contenu de `/var/run/secrets/kubernetes.io/serviceaccount/`. Puis ajouter `automountServiceAccountToken: false` et recommencer.

**Mesurer un droit.** Avec `kubectl auth can-i --list --as=system:serviceaccount:default:default`, lister les droits du compte par défaut. Lui accorder `list` sur les secrets et constater que leur contenu est lisible.

**Fermer la porte.** Étiqueter un espace de noms avec le profil *baseline*. Essayer d'y créer un pod privilégié. Lire le message de refus.

**Vérifier le réseau.** Appliquer la politique qui refuse tout. Constater si le trafic s'arrête réellement. Avec l'extension réseau par défaut de certains clusters locaux, il ne s'arrête pas : c'est la leçon de l'exercice.

**Lire l'audit.** Démarrer le cluster avec la politique du chapitre 19, refaire les étapes précédentes et retrouver chacune dans le journal.


## Annexe D — Exercices et corrigés

**1.** Une entreprise dit : « Nos journaux AWS sont activés, nous pourrons savoir quels fichiers ont été lus. » Que vérifier ?

*Corrigé.* Les événements de données. Les journaux de gestion, actifs par défaut, n'enregistrent pas la lecture d'objets.

**2.** Un rôle d'intégration peut créer des fonctions et leur confier n'importe quel rôle. Il n'a aucun autre droit. Est-il dangereux ?

*Corrigé.* Oui. Il crée une fonction, lui confie un rôle administrateur et lui fait exécuter ce qu'il veut. On limite les rôles qu'il peut confier, par leur nom ou leur chemin.

**3.** Une clé compromise a été désactivée à 10 h. À 11 h, des actions continuent sous un rôle. Pourquoi ?

*Corrigé.* La clé avait servi à endosser ce rôle. La session temporaire survit à la clé. Il faut refuser les sessions du rôle antérieures à maintenant.

**4.** Modifier `sequence.py` pour qu'une identité créée par une autre hérite de son histoire. Quels champs utiliser ?

*Corrigé.* Dans l'événement `CreateUser`, le nom du nouvel utilisateur figure dans les paramètres de la requête. On tient un dictionnaire « créature vers créateur » et l'on regroupe les événements sous l'identité d'origine. Même principe pour `AssumeRole`, avec le nom de session.

**5.** Dans le journal de Kubernetes, un compte de service crée un `selfsubjectrulesreviews`. Pourquoi est-ce suspect ?

*Corrigé.* Cette requête demande « quels sont mes droits ? ». Une application connaît les siens. Un intrus qui vient de trouver un jeton commence par là. Quelques outils d'administration le font aussi : on les écarte par leur nom.

**6.** L'agent de supervision demande `get` sur `nodes/proxy`. Le fournisseur assure que c'est de la lecture. Que répondre ?

*Corrigé.* La documentation de Kubernetes indique le contraire : ce droit ouvre l'interface des nœuds, y compris l'exécution de commandes, sans passer par l'audit. On demande une configuration avec des droits plus fins.

**7.** Pourquoi une copie de disque partagée à l'extérieur échappe-t-elle à la surveillance réseau ?

*Corrigé.* Le partage est une modification de droits. Les données restent chez le fournisseur et sont copiées par lui vers l'autre compte. Aucun octet ne traverse votre réseau.

**8.** On vous propose d'isoler une machine compromise en la supprimant, « puisqu'elle se recrée toute seule ». Vos objections ?

*Corrigé.* On perd la mémoire et les fichiers, donc l'explication. La machine recréée aura la même faille. Et si son rôle a été volé, l'attaquant continue sans elle.


## Annexe E — Glossaire

| Terme | Sens |
|---|---|
| **Compte de service** | Identité d'un programme (Google, Kubernetes) |
| **Contrôleur d'admission** | Filtre des demandes à l'entrée d'un cluster |
| **Endosser un rôle** | Obtenir temporairement les droits d'un rôle |
| **Événement de données** | Trace d'une utilisation : lecture, écriture |
| **Événement de gestion** | Trace d'une administration |
| **Garde-fou** | Interdiction posée au niveau de l'organisation |
| **IMDS** | Service local qui fournit ses identifiants à une machine |
| **IRSA, Pod Identity, Workload Identity** | Identité cloud propre à une application du cluster |
| **PassRole** | Droit de confier un rôle à un service |
| **Plan de contrôle, plan de données** | Administrer ; utiliser |
| **Principal de service** | Identité d'une application dans Entra ID |
| **SCP** | Garde-fou des identités dans AWS Organizations |
| **Séquence d'attaque** | Alerte qui relie plusieurs signaux |
| **SSRF** | Faille qui fait envoyer une requête par le serveur |


## Annexe F — Pour aller plus loin

- Google Cloud, [*Cloud Threat Horizons Report*](https://cloud.google.com/security/report/resources/cloud-threat-horizons-report-h1-2026), semestriel. Les études de cas valent un cours à elles seules.
- MITRE ATT&CK, [matrice Cloud](https://attack.mitre.org/matrices/enterprise/cloud/).
- Unit 42, [*Understanding Current Threats to Kubernetes Environments*](https://unit42.paloaltonetworks.com/modern-kubernetes-threats/).
- Microsoft, [*Storm-0501*](https://www.microsoft.com/en-us/security/blog/2025/08/27/storm-0501s-evolving-techniques-lead-to-cloud-based-ransomware/).
- Kubernetes, [*RBAC Good Practices*](https://kubernetes.io/docs/concepts/security/rbac-good-practices/).
- Datadog, [*Stratus Red Team*](https://stratus-red-team.cloud/), simulations d'attaques cloud.
- Hacking the Cloud, [encyclopédie des techniques](https://hackingthe.cloud/), utile aux deux camps.

Dans la Bibliothèque : [Cloud — briques, flux et rattachement](../../../it/infrastructure/cloud-briques-flux-et-rattachement/index.md), [Gestion des identités et des accès (IAM)](../../hardening/gestion-des-identites-et-des-acces-iam/index.md), [Kubernetes](../../../it/conteneurs/kubernetes/index.md), [Chaîne logicielle et CI-CD](../../hardening/chaine-logicielle-et-ci-cd/index.md), [Résilience au rançongiciel](../../gouvernance/resilience-au-rancongiciel/index.md), [Analyste SOC](../analyste-soc/index.md), [Réponse à incident](../reponse-a-incident/index.md).
