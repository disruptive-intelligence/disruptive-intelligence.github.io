---
title: Partie VII — S'entraîner et durer
source: Cyber/06 Détection & réponse/Détection & SOC/Traiter les alertes de sécurité au quotidien.md
note: Traiter les alertes de sécurité au quotidien
up:
- - Traiter les alertes de sécurité au quotidien
  - index.md
---

## Chapitre 42 — Cas n° 1 : la clé USB de l'accueil

> **14 h 05.** L'antivirus signale sur `PC-ACCUEIL` : `Worm:Win32/Exemple`, chemin `E:\Photos.lnk`, action « Bloqué ». L'hôtesse d'accueil a branché une clé qu'un visiteur lui a demandé d'imprimer. Le visiteur est encore là.

**À vous : quelles sont les trois premières actions ?**

??? success "Réponse"

    1. **Faire retirer la clé** sans la rendre tout de suite, et noter l'identité du visiteur : il a sans doute infecté d'autres postes.
    2. **Demander si le raccourci a été ouvert** : elle voulait imprimer, donc elle a probablement double-cliqué.
    3. **Regarder l'action** : « Bloqué » sur une clé signifie que les fichiers y sont toujours.

> **14 h 12.** Elle a double-cliqué sur `Photos`, « rien ne s'est passé », alors elle a recommencé. L'EDR montre `explorer.exe` → `cmd.exe` → un programme sur `E:\` arrêté par l'antivirus. Aucun autre enfant, aucune connexion.

**Verdict ? Isoler ou non ?**

??? success "Réponse"

    - **Vrai positif, avec tentative d'exécution.** Le ver a été lancé puis arrêté.
    - **Isolation brève justifiée** : le poste est utilisable par n'importe qui, et le contrôle prend une demi-heure.
    - À vérifier : fichiers créés à 14 h 05 ± 15 minutes, clés `Run`, tâches planifiées, **autres clés** branchées depuis sur ce poste.
    - Sur le parc : le numéro de série de la clé, et le hash.

> **14 h 50.** Rien d'autre. Le poste est propre.

??? example "Ticket de clôture"

    ```text
    TITRE      Ver USB bloqué au lancement, PC-ACCUEIL
    VERDICT    Vrai positif, contenu
    RÉSUMÉ     Clé d'un visiteur, raccourci piégé ouvert deux fois à 14:05.
               Lancement arrêté par l'antivirus. Aucune connexion, aucune persistance.
    PARC       Clé vue sur ce seul poste. Hash absent ailleurs sur 30 jours.
    ACTIONS    Analyse complète sans résultat, isolation levée à 14:55.
               Visiteur prévenu : son ordinateur est probablement infecté.
    SUITE      Impression des visiteurs : proposer une adresse mail dédiée
               ou une station blanche. Demande transmise.
    ```


**La leçon** : la suite utile n'est pas technique. Tant que l'accueil imprime depuis des clés, l'alerte reviendra.


## Chapitre 43 — Cas n° 2 : la facture en pièce jointe

> **09 h 20.** Une comptable transfère un message : « Facture en attente, pièce jointe `Facture_12-2026.html` ». Elle précise : « Je l'ai ouvert, ça m'a demandé de me reconnecter à ma messagerie, mais ça n'a pas marché. »

**Qu'est-ce qui s'est passé, et par quoi commencer ?**

??? success "Réponse"

    - Une pièce jointe HTML qui demande une connexion est une **fausse page**. « Ça n'a pas marché » veut dire que **le mot de passe est parti**.
    - On commence par **le compte**, pas par le fichier : révoquer les sessions, réinitialiser le mot de passe, contrôler la MFA.
    - Lui demander si elle a **validé une notification** ou saisi un code.

> **09 h 30.** Le compte est contenu. Le fichier lu en texte contient `atob("aHR0cHM6Ly9jb2xsZWN0ZS5leGFtcGxlL2EucGhw")`.

**Que faire de cette chaîne ?**

??? success "Réponse"
    La décoder, sans ouvrir la page. Ici, c'est du Base64 simple (texte UTF-8, pas UTF-16) :

    ```powershell
    [Text.Encoding]::UTF8.GetString([Convert]::FromBase64String('aHR0cHM6Ly9jb2xsZWN0ZS5leGFtcGxlL2EucGhw'))
    # https://collecte.example/a.php
    ```


    C'est l'adresse qui reçoit les mots de passe. On la bloque, et on cherche dans le proxy **qui d'autre** l'a contactée.

> **09 h 45.** Le proxy montre **trois** autres personnes. Les journaux de connexion montrent, à 09 h 16, une connexion réussie au compte de la comptable depuis un hébergeur étranger.

**Que cherche-t-on maintenant ?**

??? success "Réponse"

    - **Les trois autres comptes** : même traitement, sans attendre de les joindre.
    - Dans la boîte de la comptable, depuis 09 h 16 : règles, transferts, messages envoyés, applications (chapitre 37).
    - Les échanges contenant un **RIB**. La comptabilité est prévenue par téléphone : aucun changement de coordonnées bancaires sans rappel.
    - **Escalade** : quatre comptes, une connexion confirmée. Ce n'est plus une alerte isolée.

**La leçon** : la phrase « ça n'a pas marché » vaut une alerte critique.


## Chapitre 44 — Cas n° 3 : « prouvez que vous êtes humain »

> **16 h 40.** Alerte EDR sur `PC-117` : `explorer.exe` → `powershell.exe -w hidden -enc …`. Action : « Détecté ». L'utilisateur est commercial et travaille depuis chez lui.

**Que dit l'action, et que fait-on ?**

??? success "Réponse"

    - « Détecté » : l'EDR **n'a rien bloqué**.
    - `explorer.exe` → PowerShell caché : commande **collée par l'utilisateur**, donc ClickFix probable.
    - **Isoler tout de suite** par l'EDR. Le poste est à domicile, le câble n'est pas une option.

> **16 h 48.** Poste isolé. La commande décodée télécharge un fichier depuis `maj-verif[.]example`. L'EDR montre un second processus qui a lu `Login Data` et `Cookies` de Chrome, puis envoyé 2 Mo.

**Quel est le vrai périmètre ?**

??? success "Réponse"

    - **Infostealer** : le poste est secondaire, **les comptes** sont l'urgence.
    - Révoquer toutes les sessions, puis changer les mots de passe **depuis un autre appareil** : messagerie, VPN, CRM, et tout ce qui était enregistré dans Chrome.
    - Chrome est-il synchronisé avec un compte **personnel** ? Si oui, ses mots de passe privés sont aussi partis : le prévenir.
    - Le CRM contient des données clients : prévenir le délégué à la protection des données.

> **17 h 30.** Comptes traités. L'historique du navigateur montre que la fausse vérification venait du site d'un traiteur, visité à 16 h 36.

**Que reste-t-il avant de clore ?**

??? success "Réponse"

    - Chercher les autres visiteurs du site dans le proxy, bloquer l'URL et `maj-verif[.]example`.
    - Chercher des **connexions suspectes** aux comptes depuis 16 h 40, et les surveiller 30 jours.
    - **Réinstaller** le poste, après collecte.
    - Prévenir le traiteur : son site est piraté.
    - Envoyer un message court à tous, avec une capture : aucun site ne demande de coller une commande.

**La leçon** : huit minutes entre l'alerte et l'isolement, et les mots de passe étaient déjà partis. Avec un infostealer, c'est la révocation qui protège.


## Chapitre 45 — Tenir dans la durée

### Organiser la journée

| Moment | Action |
|---|---|
| **Début** | Alertes critiques de la nuit, puis agents muets et échecs de nettoyage |
| **En continu** | Traiter par gravité, puis par ancienneté. Une alerte ouverte à la fois. Si une alerte critique arrive, noter où l'on en est dans le ticket en cours, dire qui le reprend, puis basculer |
| **Avant de partir** | Aucun ticket sans note. Transmettre ce qui reste, avec la prochaine action |
| **Chaque semaine** | Les cinq alertes les plus fréquentes : corriger la **cause** |
| **Chaque mois** | Exclusions, comptes administrateurs, machines sans agent |

### Réduire le bruit à la source

| Alerte répétée | Cause à corriger |
|---|---|
| Même PUA sur vingt postes | Bloquer l'installation, proposer l'outil officiel |
| Clés USB infectées | Station blanche, contrôle des périphériques |
| Script d'exploitation signalé chaque nuit | Le signer, ajuster la règle sur ce script |
| Verrouillages de comptes | Procédure de changement de mot de passe, téléphones compris |
| Trojan qui revient chaque matin | Persistance non nettoyée |

### S'exercer sans risque

- **Fichier de test EICAR** : inoffensif, reconnu par tous les antivirus.[^c45-eicar] Le déposer sur un poste de test, avec l'accord de l'équipe, permet de voir l'alerte, l'action, le délai et les événements 1116 et 1117.
- **Relire un ancien ticket** et refaire l'enquête à partir du T0.
- **Exercice de dix minutes en équipe** : un cas de la partie IV, une question : « qui appelle-t-on ? ».

### Ce qu'il faut avoir préparé

- [ ] Liste des contacts, **imprimée**
- [ ] Droit d'isoler un poste, accordé **à l'avance** et par écrit
- [ ] Liste des outils d'accès distant et d'administration autorisés
- [ ] Liste des serveurs critiques et de leurs responsables
- [ ] Modèles de l'annexe C prêts à copier
- [ ] Contrat ou contact pour l'analyse approfondie

[^c45-eicar]: EICAR, [Download Anti Malware Testfile](https://www.eicar.org/download-anti-malware-testfile/)

---
