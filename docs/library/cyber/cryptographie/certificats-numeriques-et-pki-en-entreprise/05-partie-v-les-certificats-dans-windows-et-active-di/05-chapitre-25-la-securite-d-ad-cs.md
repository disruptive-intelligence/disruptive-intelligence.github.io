---
title: Chapitre 25 — La sécurité d'AD CS
source: Cyber/03 Cryptographie/Certificats numériques et PKI en entreprise.md
note: Certificats numériques et PKI en entreprise
up:
- - Certificats numériques et PKI en entreprise
  - ../index.md
- - Partie V — Les certificats dans Windows et active directory
  - index.md
---

La configuration des modèles et des autorités est un enjeu majeur de cybersécurité. En 2021, des chercheurs de SpecterOps ont publié une étude (*Certified Pre-Owned*) qui a montré que des réglages courants d'AD CS permettent à un simple utilisateur du domaine d'obtenir un certificat au nom d'un administrateur. Ces mauvaises configurations sont numérotées **ESC1, ESC2…** et sont devenues un classique des audits Active Directory (voir aussi [Active Directory](../../../../it/active-directory/active-directory/index.md)).

## Pourquoi un certificat est-il si précieux pour un attaquant ?

- Un certificat d'authentification permet d'**obtenir un ticket Kerberos** (PKINIT) pour le compte qu'il désigne, sans connaître son mot de passe.
- Il **survit au changement de mot de passe** : réinitialiser le mot de passe d'un compte compromis ne révoque pas ses certificats.
- Il reste valable **toute sa durée de vie** (souvent un an) s'il n'est pas révoqué.
- Il passe souvent inaperçu : peu d'équipes surveillent les demandes de certificats.

C'est pourquoi l'**AC d'entreprise est un actif de niveau 0** (*Tier 0*), au même titre qu'un contrôleur de domaine : qui contrôle l'AC (ou vole sa clé privée) peut fabriquer un certificat valide pour n'importe quel compte, y compris l'administrateur du domaine. On parle alors de *Golden Certificate*. Protéger la clé de l'AC par un HSM et restreindre l'administration de l'AC aux seuls administrateurs de niveau 0 sont les deux premières mesures.

## Les principales mauvaises configurations

| Réf. | Mauvaise configuration | Risque | Correction |
|---|---|---|---|
| ESC1 | Modèle où **le demandeur fournit le nom du sujet (SAN)**, avec un EKU d'authentification, ouvert à des utilisateurs ordinaires, sans approbation | Un utilisateur demande un certificat au nom d'un administrateur | Nom du sujet « construit à partir d'AD » ; sinon approbation d'un gestionnaire et inscription restreinte |
| ESC2 | Modèle **sans EKU** ou *Any Purpose*, ouvert largement | Certificat utilisable pour tous les usages, y compris comme agent d'inscription | EKU précis et limité |
| ESC3 | Modèle **Agent d'inscription** ouvert largement | L'utilisateur peut ensuite demander des certificats au nom des autres | Réserver aux opérateurs du bureau d'enrôlement ; restrictions d'agents sur l'AC |
| ESC4 | **Droits d'écriture** sur un modèle accordés à des comptes non administrateurs | Le compte modifie le modèle pour le rendre vulnérable (ESC1) | Seuls les administrateurs PKI peuvent modifier les modèles |
| ESC5 | Droits excessifs sur les **objets PKI** d'AD (conteneurs, serveur de l'AC) | Prise de contrôle de la PKI | Revoir les ACL de `CN=Public Key Services` et du serveur de l'AC |
| ESC6 | Option **`EDITF_ATTRIBUTESUBJECTALTNAME2`** activée sur l'AC | N'importe quelle demande peut imposer un SAN, sur tous les modèles | Désactiver l'option |
| ESC7 | Droits **ManageCA / ManageCertificates** sur l'AC accordés trop largement | Modification de la configuration de l'AC, approbation de ses propres demandes | Restreindre aux administrateurs de niveau 0 |
| ESC8 | **Inscription web en HTTP** avec authentification NTLM | Relais NTLM vers `/certsrv` pour obtenir un certificat au nom d'un serveur, voire d'un contrôleur de domaine | HTTPS + protection étendue de l'authentification (EPA), désactiver NTLM, ou retirer le rôle s'il est inutile |
| ESC9 / ESC10 | **Mapping faible** des certificats aux comptes | Un certificat est associé au mauvais compte | Mapping fort en mode « application complète » (ci-dessous) |
| ESC11 | Interface RPC de l'AC sans exigence de chiffrement | Relais NTLM vers l'AC | Exiger le chiffrement des requêtes RPC (`IF_ENFORCEENCRYPTICERTREQUEST`) |
| ESC13 | Stratégie d'émission **liée à un groupe** AD privilégié | Le certificat donne les droits du groupe | Vérifier les liens entre stratégies d'émission et groupes |
| ESC15 | Modèles de **version 1** qui acceptent des stratégies d'application dans la demande (CVE-2024-49019) | Ajout d'un EKU non prévu par le modèle | Correctif de novembre 2024 ; dupliquer les modèles v1 en versions récentes |

Le point commun : **qui peut demander quoi, au nom de qui**. Un audit AD CS commence par lister, pour chaque modèle publié, qui a le droit de s'y inscrire, d'où vient le nom du sujet, quels EKU il porte et si une approbation est exigée. Des outils d'audit défensif comme **Locksmith** ou **PSPKIAudit** automatisent ce relevé ; `pkiview.msc` et `certtmpl.msc` permettent de le faire à la main.

## Le mapping fort des certificats (KB5014754)

Pour l'ouverture de session par certificat, le contrôleur de domaine doit associer le certificat à un compte : c'est le **mapping**. Historiquement, une simple correspondance de nom (l'UPN du SAN) suffisait. Un attaquant capable de renommer un compte pouvait alors faire correspondre un certificat au compte d'un autre (CVE-2022-26923, « Certifried »).

Depuis la mise à jour **KB5014754** (2022), AD CS ajoute dans chaque certificat une **extension contenant le SID** du compte (OID `1.3.6.1.4.1.311.25.2`), et le contrôleur de domaine exige une liaison forte. Le mode **application complète** (*Full Enforcement*) est actif par défaut depuis février 2025, et le retour au mode de compatibilité n'est plus possible depuis septembre 2025.

| Mapping | Exemple (`altSecurityIdentities`) | Force |
|---|---|---|
| Extension SID dans le certificat | Ajoutée automatiquement par AD CS | Fort |
| Émetteur + numéro de série | `X509:<I>…<SR>…` | Fort |
| Identifiant de la clé du sujet (SKI) | `X509:<SKI>…` | Fort |
| Empreinte SHA-1 de la clé publique | `X509:<SHA1-PUKEY>…` | Fort |
| Émetteur + sujet | `X509:<I>…<S>…` | Faible |
| Sujet seul, adresse mail | `X509:<S>…`, `X509:<RFC822>…` | Faible |

Les certificats délivrés par une PKI tierce (cartes à puce d'un autre ministère, par exemple), qui ne contiennent pas l'extension SID, doivent recevoir un mapping fort explicite dans `altSecurityIdentities`, sinon l'ouverture de session échoue.

## Détecter les abus

L'audit de l'AC n'est **pas actif par défaut** : il faut activer la sous-catégorie *Audit des services de certification* (stratégie d'audit avancée) **et** le filtre d'audit de l'AC (onglet *Audit* des propriétés de l'AC). Les événements sont alors écrits dans le journal **Security** du serveur de l'AC :

| Event ID | Événement | Intérêt |
|---|---|---|
| 4886 | L'AC a reçu une demande de certificat | Qui demande, quel modèle |
| 4887 | L'AC a approuvé une demande et délivré un certificat | Le SAN demandé : un SAN différent du demandeur est suspect |
| 4888 | L'AC a refusé une demande | Tentatives sur un modèle non autorisé |
| 4889 | Demande mise en attente | Modèles avec approbation |
| 4870 | Un certificat a été révoqué | Suivi des révocations |
| 4890 / 4891 | Paramètres de l'AC modifiés | Changement de configuration (ESC6, ESC7) |
| 4898 | Modèle chargé par l'AC | Inventaire des modèles actifs |
| 4899 | Un modèle a été mis à jour | Modification suspecte d'un modèle (ESC4) |
| 4900 | La sécurité d'un modèle a été mise à jour | Changement de permissions |

Côté contrôleur de domaine :

| Journal | Event ID | Intérêt |
|---|---|---|
| Security | 4768 | Demande de TGT : les champs *Certificate Issuer Name*, *Serial Number* et *Thumbprint* sont remplis quand l'authentification se fait par certificat (PKINIT) |
| System (Kdcsvc) | 39 | Certificat valide mais **sans mapping fort** au compte |
| System (Kdcsvc) | 40 | Certificat émis **avant la création** du compte |
| System (Kdcsvc) | 41 | Le SID du certificat **ne correspond pas** au compte |

Une authentification par certificat est rare dans beaucoup d'entreprises : une 4768 avec certificat pour un compte d'administrateur qui n'utilise jamais de carte à puce mérite une investigation.

## Durcissement en résumé

- [ ] L'AC d'entreprise est traitée comme un actif de niveau 0 ; sa clé est dans un HSM ; la racine est hors ligne.
- [ ] Aucun modèle d'authentification ne laisse le demandeur fournir le sujet sans approbation.
- [ ] Les permissions d'inscription sont limitées aux groupes qui en ont besoin ; les modèles inutiles sont dépubliés.
- [ ] Seuls les administrateurs PKI peuvent modifier les modèles et l'AC.
- [ ] `EDITF_ATTRIBUTESUBJECTALTNAME2` est désactivé.
- [ ] L'inscription web est supprimée ou passe en HTTPS avec EPA ; NTLM est restreint.
- [ ] Le mapping fort est appliqué (mode *Full Enforcement*) et les mappings tiers sont forts.
- [ ] L'audit de l'AC est activé et ses journaux sont envoyés au SIEM.
- [ ] Les modèles et leurs ACL sont revus périodiquement.

Les mesures réseau associées (désactiver le relais NTLM, signature et liaison de canal LDAP) sont détaillées dans les fiches de durcissement Windows.

---
