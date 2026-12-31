---
title: Annexes
source: Cyber/08 Gouvernance & résilience/Résilience/Résilience au rançongiciel.md
note: Résilience au rançongiciel
up:
- - Résilience au rançongiciel
  - index.md
---

## Annexe A — Auto-évaluation en vingt questions

Compter un point par réponse positive que l'on saurait **démontrer** en moins d'une heure.

- [ ] Un administrateur du domaine ne peut pas supprimer toutes nos sauvegardes.
- [ ] Le serveur de sauvegarde n'est pas membre du domaine de production.
- [ ] Une copie de moins de sept jours est débranchée ou verrouillée par un tiers.
- [ ] La clé de chiffrement des sauvegardes existe sur papier, en deux lieux.
- [ ] La conservation dépasse trente jours pour les données.
- [ ] Les cartes de contrôle des serveurs sont isolées et leurs mots de passe changés.
- [ ] Aucun hôte de virtualisation n'est rattaché au domaine.
- [ ] La console de virtualisation exige un second facteur résistant à l'hameçonnage.
- [ ] Les hôtes refusent les programmes non signés, et ce réglage est verrouillé.
- [ ] Les journaux des hyperviseurs sont copiés ailleurs en temps réel.
- [ ] Un signal d'extinction en série réveille quelqu'un.
- [ ] La sauvegarde peut être isolée en moins de dix minutes, la nuit.
- [ ] L'état du système de deux contrôleurs est sauvegardé chaque jour, séparément.
- [ ] Le mot de passe DSRM a été essayé dans les six derniers mois.
- [ ] Une restauration de l'annuaire a été réalisée dans l'année.
- [ ] Le palier vital tient en une dizaine de lignes et la direction l'a signé.
- [ ] Une chaîne applicative complète a été remontée et chronométrée dans l'année.
- [ ] Chaque activité vitale possède un mode dégradé, essayé par ceux qui l'utiliseront.
- [ ] Le plan, les contacts et les fiches existent sur papier, datés.
- [ ] Nous savons sur quel matériel nous reconstruirions lundi.

Moins de six : les trente premiers jours du chapitre 35 sont la seule priorité. De six à treize : la reprise est probable, et sa durée inconnue. Au-delà de treize, l'effort porte sur les exercices et sur les délais.


## Annexe B — Fiche de reprise d'un service

> **Service :** [nom] — **Palier :** [0 à 3] — **Version de la fiche :** [date]
>
> **À quoi il sert, pour qui :** [une phrase]
>
> **Responsable métier :** [nom, téléphone] — **Responsable technique :** [nom, téléphone] — **Suppléant :** [nom, téléphone]
>
> **Interruption admissible :** [durée] — **Perte admissible :** [durée] — **Dernière durée mesurée :** [durée, date]
>
> **Dépend de :** [annuaire, base, certificat, licence, partenaire…]
>
> **Données :** [emplacement, volume, travail de sauvegarde, dépôt]
>
> **Programmes :** [emplacement de l'installateur dans le kit, version, clé de licence]
>
> **Comptes à recréer :** [noms, sans mot de passe ; emplacement de l'enveloppe]
>
> **Étapes :** [numérotées, dix au plus, chacune vérifiable]
>
> **Vérification :** [l'opération réelle à effectuer et le résultat attendu]
>
> **Feu vert :** [signature métier] [signature technique]
>
> **Mode dégradé en attendant :** [référence de la procédure]


## Annexe C — Fiche réflexe de la première heure

*À plastifier et à placer près du téléphone d'astreinte.*

1. **Noter l'heure.** Ouvrir la main courante, sur papier.
2. **Isoler la sauvegarde.** Bouton rouge. Ne demander l'avis de personne.
3. **Couper Internet et les liaisons entre sites**, VPN compris.
4. **Débrancher un contrôleur de domaine** qui semble sain. Ne plus le rallumer.
5. **Couper du réseau les hyperviseurs** qui fonctionnent encore. Ne pas les éteindre.
6. **Suspendre** les réplications, les rotations et les expirations de sauvegarde.
7. **Appeler** : responsable de crise, prestataire de réponse, direction.
8. **Passer sur le canal de secours.** Ne plus rien écrire dans la messagerie habituelle.
9. **Déclencher les modes dégradés** des activités vitales.
10. **Ne pas** redémarrer, nettoyer, restaurer ni répondre à la note de rançon.


## Annexe D — Atelier : restaurer une forêt en laboratoire

*Durée : une journée. À faire sur un ordinateur capable de porter trois machines virtuelles, sans aucun lien avec un réseau réel. Les commandes viennent de la documentation de Microsoft. L'enchaînement complet n'a pas été rejoué pour la rédaction de ce cours : on note les écarts.*

**Préparer.** Deux serveurs Windows en version d'évaluation, `DC1` et `DC2`, sur un réseau privé de l'hyperviseur. Créer la forêt `labo.test` sur le premier, promouvoir le second. Créer cinq utilisateurs et un groupe. Ajouter un second disque de 60 Go à `DC1`.

**Sauvegarder.** Installer l'outil, copier l'état du système et noter l'heure.

```powershell
Install-WindowsFeature Windows-Server-Backup
wbadmin start systemstatebackup -backupTarget:E: -quiet
wbadmin get versions -backupTarget:E:
```


**Vivre après la sauvegarde.** Créer un utilisateur `Tardif`, lui donner des droits sur un dossier. Il illustrera la réserve d'identifiants.

**Détruire.** Éteindre `DC2` et supprimer sa machine virtuelle. Débrancher la carte réseau de `DC1`.

**Restaurer.** Redémarrer `DC1` en mode de restauration, avec `bcdedit /set safeboot dsrepair` puis un redémarrage. Ouvrir la session avec le compte `.\Administrator` et le mot de passe DSRM. Restaurer avec `-authsysvol`. Annuler ensuite le mode sans échec, `bcdedit /deletevalue safeboot`, et redémarrer.

**Reconstruire l'autorité.** S'approprier les cinq rôles. Supprimer l'objet `DC2` et ses enregistrements de noms. Augmenter et invalider la réserve de RID. Changer deux fois le mot de passe de l'ordinateur puis celui de `krbtgt`.

**Constater.** `Tardif` a disparu. Le dossier montre un identifiant numérique orphelin, sans nom. Créer un nouvel utilisateur et comparer son numéro à celui de l'orphelin : il doit être très supérieur.

**Finir.** Lancer `dcdiag`, faire une sauvegarde, installer un `DC3` neuf et le promouvoir. Écrire les durées.

**Pour aller plus loin.** Recommencer sans regarder ses notes, puis en les confiant à quelqu'un d'autre.


## Annexe E — Atelier : jusqu'où tient l'immuabilité ?

*Durée : une heure. Sur une machine virtuelle Linux jetable, avec un disque au format ext4 ou XFS. Non rejoué pour la rédaction.*

Créer un compte `sauvegarde`, qui jouera le serveur de sauvegarde compromis, et un fichier protégé par le système.

```bash
sudo useradd -m sauvegarde
sudo mkdir -p /depot && sudo chown sauvegarde /depot
sudo -u sauvegarde sh -c 'head -c 5M /dev/urandom > /depot/lundi.bak'
sudo chattr +i /depot/lundi.bak
lsattr /depot/lundi.bak
```


Essayer de le détruire avec le compte qui l'a créé. Les deux commandes doivent être refusées.

```bash
sudo -u sauvegarde rm /depot/lundi.bak
sudo -u sauvegarde sh -c 'echo rien > /depot/lundi.bak'
```


Recommencer en administrateur. La première commande est encore refusée. Les deux suivantes réussissent.

```bash
sudo rm /depot/lundi.bak
sudo chattr -i /depot/lundi.bak
sudo rm /depot/lundi.bak
```


L'attribut arrête donc un compte ordinaire, même propriétaire du fichier, et n'arrête pas l'administrateur du système. **Questions :** où est conservé le mot de passe administrateur de votre dépôt ? Qui peut démarrer cette machine sur une clé USB, ou par sa carte de contrôle ? Quel compte de l'hyperviseur peut effacer son disque virtuel ?


## Annexe F — Exercices et corrigés

**1.** Une entreprise réplique en continu ses machines virtuelles vers une seconde salle, à trente kilomètres. Elle s'estime protégée contre un rançongiciel. Que lui répondre ?

*Corrigé.* La réplication copie le chiffrement en quelques secondes. Les deux salles partagent en général la console et les comptes d'administration. Elle est protégée contre l'incendie. Il lui manque une copie historisée, hors du domaine, et inatteignable.

**2.** Relire 60 To avec un débit utile de 250 Mo/s. Combien de temps ? Que devient ce chiffre avec deux flux parallèles qui se partagent le même stockage ?

*Corrigé.* 60 000 000 / 250 = 240 000 secondes, soit environ 67 heures. Si le stockage est le frein, deux flux n'y changent rien : ils se partagent le même débit. Il faut identifier le maillon lent avant d'investir.

**3.** Le serveur de sauvegarde n'est pas dans le domaine. C'est une machine virtuelle sur la grappe de production. Quel chemin reste ouvert ?

*Corrigé.* L'hyperviseur. Celui qui contrôle la console supprime le disque du serveur, et celui du dépôt s'il est virtuel aussi. Il faut un serveur physique ou une grappe distincte, avec d'autres comptes.

**4.** Un stockage objet est annoncé comme immuable, en mode gouvernance, dans le même compte cloud que la production. Est-ce suffisant ?

*Corrigé.* Non. En mode gouvernance, un compte disposant du droit adéquat peut lever la protection, et un administrateur du compte peut s'attribuer ce droit. On demande le mode conformité et un compte séparé, avec d'autres administrateurs.

**5.** L'intrusion remonte au 3 mars, le chiffrement au 2 avril. On possède des copies quotidiennes sur trente jours et des copies mensuelles. Que restaure-t-on pour un serveur de base de données ?

*Corrigé.* Le système est réinstallé, ou repris de la copie mensuelle de fin février. Les données viennent de la dernière copie saine avant le 2 avril, vérifiée hors réseau. On examine les procédures stockées et les comptes de la base.

**6.** Après une restauration de forêt, un nouvel employé accède à un dossier confidentiel dont personne ne lui a donné les droits. Expliquer.

*Corrigé.* La réserve d'identifiants n'a pas été augmentée. Il a reçu le numéro d'un compte créé après la sauvegarde, puis oublié par la restauration, et dont les droits étaient restés sur le dossier.

**7.** Pourquoi changer deux fois le mot de passe de `krbtgt` ? Pourquoi attendre entre les deux sur un domaine en service ?

*Corrigé.* L'annuaire accepte la valeur actuelle et la précédente. Un seul changement laisse l'ancienne valide. L'attente, dix heures au moins, laisse expirer les tickets légitimes signés avec l'ancienne clé et évite une panne générale.

**8.** Le directeur demande de remettre la paie en route le deuxième jour, avant l'annuaire, avec des comptes locaux provisoires. Quels arguments, et quelle solution ?

*Corrigé.* Des comptes provisoires échappent aux contrôles et survivent à la crise. On propose d'abord le mode dégradé : la banque peut renouveler les virements du mois précédent, à régulariser ensuite. Si l'échéance est impérative, on monte la paie dans une bulle isolée, avec une date de démontage écrite.


## Annexe G — Glossaire

| Terme | Sens |
|---|---|
| **BIA** | Analyse d'impact : ce que coûte l'arrêt d'une activité selon sa durée |
| **Carte de contrôle** (iDRAC, iLO, CIMC) | Petit ordinateur intégré au serveur, qui permet de le piloter même éteint |
| **Clean room, IRE** | Environnement isolé où l'on vérifie et reconstruit avant de rouvrir |
| **Console de gestion** | Logiciel qui pilote tous les hyperviseurs : vCenter, Prism |
| **Déni de reprise** (*recovery denial*) | Destruction de ce qui permettrait de restaurer sans payer |
| **DMIA / RTO** | Durée d'interruption maximale acceptée |
| **DSRM** | Mode de démarrage d'un contrôleur de domaine pour restaurer l'annuaire, avec son propre mot de passe |
| **E3R** | Endiguement, éviction, éradication, reconstruction |
| **Forêt** | Ensemble de domaines qui forme la vraie limite de sécurité d'Active Directory |
| **Hors ligne** | Physiquement débranché |
| **Îlot de sauvegarde** | Infrastructure de sauvegarde avec ses propres comptes et son propre réseau |
| **Immuable** | Qui ne peut être modifié ni supprimé avant une date, selon des garanties variables |
| **krbtgt** | Compte dont la clé signe les tickets Kerberos de tout un domaine |
| **PDMA / RPO** | Perte de données maximale acceptée |
| **Pivot** | Contrôleur de domaine intermédiaire, isolé, sur lequel on nettoie l'annuaire |
| **Réplication** | Copie continue ; elle reproduit aussi les destructions |
| **RID** | Numéro qui rend unique l'identifiant de chaque compte |
| **Tier 0** | Tout ce qui permet de contrôler l'annuaire, hyperviseurs compris |
| **WORM** | Support que l'on écrit une fois et que l'on relit autant que l'on veut |


## Annexe H — Pour aller plus loin

- ANSSI, [*Sauvegarde des systèmes d'information : les fondamentaux*](https://messervices.cyber.gouv.fr/documents-guides/anssi_fondamentaux_sauvegarde_systemes_dinformation_v1.1.pdf). Neuf pages, à lire en premier.
- ANSSI, [*Se préparer à la remédiation*](https://messervices.cyber.gouv.fr/documents-guides/preparation_remediation_fr-web.pdf). Des listes à cocher, issues du terrain.
- ANSSI, [*Piloter la remédiation d'un incident cyber*](https://cyber.gouv.fr/piloter-la-remediation-dun-incident-cyber), collection complète.
- Microsoft, [*Active Directory Forest Recovery Guide*](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/forest-recovery-guide/ad-forest-recovery-guide). À imprimer.
- Google Threat Intelligence Group, [*From Help Desk to Hypervisor*](https://cloud.google.com/blog/topics/threat-intelligence/defending-vsphere-from-unc3944/). L'attaque de la virtualisation racontée phase par phase, avec les traces à chercher.
- British Library, [*Learning Lessons from the Cyber-Attack*](https://cdn.sanity.io/files/v5dwkion/production/99206a2d1e9f07b35712b78f7d75fbb09560c08d.pdf). Le meilleur texte à donner à une direction.
- NCSC, [*Principles for ransomware-resistant cloud backups*](https://www.ncsc.gov.uk/guidance/principles-for-ransomware-resistant-cloud-backups). Cinq principes à opposer à un vendeur.
- CISA, [*#StopRansomware Guide*](https://www.cisa.gov/stopransomware/ransomware-guide).

Dans la Bibliothèque : [Réponse à incident](../../detection/reponse-a-incident/index.md), [Active Directory](../../../it/active-directory/active-directory/index.md), [Virtualisation, conteneurs et automatisation](../../../it/conteneurs/virtualisation-conteneurs-et-automatisation/index.md), [Architecture des systèmes d'information](../../../it/infrastructure/architecture-des-systemes-d-information/index.md), [Gouvernance, risques et conformité (GRC)](../gouvernance-risques-et-conformite-grc/index.md), [Sauvegardes et reprise d'activité](../sauvegardes-et-reprise-d-activite/index.md).
