---
title: Chapitre 36 — La sécurité d'AD CS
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
| ESC9 | Modèle qui **n'ajoute pas l'extension SID** (option *No Security Extension*) | Le lien fort avec le compte disparaît pour ce modèle | Retirer l'option ; mode « application complète » (ci-dessous) |
| ESC10 | **Mapping faible** encore accepté par un contrôleur de domaine ou par Schannel (LDAPS, IIS) | Un certificat est associé au mauvais compte par simple nom | Application complète ; valeur par défaut de `CertificateMappingMethods` |
| ESC11 | Interface RPC de l'AC sans exigence de chiffrement | Relais NTLM vers l'AC | Exiger le chiffrement des requêtes RPC (`IF_ENFORCEENCRYPTICERTREQUEST`) |
| ESC12 | Clé de l'AC dans un **HSM mal cloisonné** : le secret d'accès est lisible sur le serveur | Qui a une session sur l'AC peut faire signer sa clé | Restreindre les sessions sur l'AC ; suivre les avis du fabricant du HSM |
| ESC13 | Stratégie d'émission **liée à un groupe** AD privilégié | Le certificat donne les droits du groupe | Vérifier les liens entre stratégies d'émission et groupes |
| ESC14 | **Mapping explicite** faible, ou droit d'écrire `altSecurityIdentities` sur un autre compte | L'attaquant rattache son propre certificat au compte visé | Formats forts seulement ; contrôler qui peut écrire cet attribut |
| ESC15 | Modèles de **version 1** qui acceptent des stratégies d'application dans la demande (CVE-2024-49019) | Ajout d'un EKU non prévu par le modèle | Correctif de novembre 2024 ; dupliquer les modèles v1 en versions récentes |
| ESC16 | L'**AC entière** est réglée pour ne plus ajouter l'extension SID | Équivaut à ESC9 sur tous les modèles à la fois | Retirer l'OID `1.3.6.1.4.1.311.25.2` de la liste des extensions désactivées |
| ESC17 | Modèle d'authentification **serveur** où le demandeur choisit le nom, ouvert largement | Faux serveur interne approuvé par tous les postes (interception, fausse mise à jour) | Inscription restreinte et approbation, comme pour ESC1 |

Le point commun : **qui peut demander quoi, au nom de qui**. Un audit AD CS commence par lister, pour chaque modèle publié, qui a le droit de s'y inscrire, d'où vient le nom du sujet, quels EKU il porte et si une approbation est exigée.

- [**Locksmith**](https://github.com/jakehildreth/Locksmith) et [**PSPKIAudit**](https://github.com/GhostPack/PSPKIAudit) automatisent ce relevé côté défense ; `pkiview.msc` et `certtmpl.msc` permettent de le faire à la main.
- **Microsoft Defender for Identity** évalue en continu une partie des ESC : 1, 2, 3, 4, 6, 7, 8, 11 et 15.[^mdi] Les autres, dont ESC16 et ESC17, sont à contrôler autrement.
- **ESC16 est souvent un reste de dépannage** : lors du passage au mapping fort, on a désactivé l'extension « en attendant », et personne ne l'a remise.
- **ESC17** est la famille la plus récente (janvier 2026). Beaucoup d'audits l'ignorent, parce que le modèle « serveur web » n'authentifie personne et paraît inoffensif.[^esc-catalog]

## Certighost (CVE-2026-54121) : quand la configuration ne suffit plus

Les ESC sont presque tous des erreurs de réglage. **Certighost** est un défaut du logiciel, corrigé le **14 juillet 2026** : il touche même une AC bien configurée.

- **Le défaut** : pour vérifier l'identité d'un demandeur, l'AC pouvait suivre le nom de contrôleur de domaine **fourni dans la demande**, sans s'assurer que c'en était un. Un attaquant répondait à la place de l'annuaire.
- **Le résultat** : un simple compte du domaine obtenait un certificat au nom d'une machine, y compris d'un contrôleur de domaine, donc le contrôle du domaine.
- **La gravité** : 8,8 sur 10. Microsoft ne signalait aucune exploitation à la publication ;[^msrc-54121] un code de démonstration public est sorti dix jours plus tard.[^csa-certighost] La faille ne figure pas au catalogue KEV de la CISA au 23 décembre 2026.

À faire :

- [ ] Vérifier que **chaque serveur AD CS** a la mise à jour de juillet 2026 ou une plus récente. Les mises à jour d'août et de septembre corrigent deux autres failles d'AD CS, dont une exécution de code à distance (CVE-2026-62818).[^msrc-62818]
- [ ] Si la mise à jour doit attendre, désactiver l'option d'AC `EDITF_ENABLECHASECLIENTDC`, contournement donné par Microsoft mais peu éprouvé : tester l'inscription ensuite.
- [ ] Réduire `ms-DS-MachineAccountQuota` à 0, pour qu'un utilisateur ne puisse plus créer de compte de machine.
- [ ] Interdire à l'AC de contacter autre chose que les vrais contrôleurs de domaine (LDAP, SMB) : une AC qui se connecte à un poste de travail est un signal fort.
- [ ] Rechercher les certificats de contrôleur de domaine émis **avant** le correctif et que personne n'a demandés : la mise à jour ne les révoque pas.

## Un cas réel : du faux support au contrôle du domaine

En octobre 2026, Microsoft a décrit deux intrusions où AD CS a servi d'accélérateur.[^ms-esc]

1. **Entrée** : un faux technicien contacte l'utilisateur sur Teams et obtient une session *Quick Assist*. Aucune faille logicielle.
2. **Découverte** : un script cherche les modèles et les services d'inscription vulnérables.
3. **Élévation, premier cas** : un modèle ESC1 donne des certificats au nom de comptes privilégiés. La copie des secrets du domaine (*DCSync*) est tentée **quelques secondes** après.
4. **Élévation, second cas** : un contrôleur de domaine est forcé à s'authentifier, et cette authentification est relayée vers l'inscription web (ESC8).

Ce qu'il faut en retenir :

- **Le délai de réaction se compte en secondes** : une alerte lue le lendemain ne sert à rien. La correction du modèle, elle, aurait suffi.
- Une seconde vague est arrivée environ 90 minutes après la première. Bloquer les comptes sans fermer le modèle laisse la porte ouverte.
- Un compte **exclu** de la réponse automatique a servi à la suite de l'attaque. Chaque exclusion doit avoir une procédure manuelle.
- Changer le mot de passe ou réinstaller le poste **ne révoque pas** le certificat obtenu.

## Le mapping fort des certificats (KB5014754)

Pour l'ouverture de session par certificat, le contrôleur de domaine doit associer le certificat à un compte : c'est le **mapping**. Historiquement, une simple correspondance de nom (l'UPN du SAN) suffisait. Un attaquant capable de renommer un compte pouvait alors faire correspondre un certificat au compte d'un autre (CVE-2022-26923, « Certifried »).

Depuis la mise à jour **KB5014754** (mai 2022), AD CS ajoute dans chaque certificat une **extension contenant le SID** du compte (OID `1.3.6.1.4.1.311.25.2`), et le contrôleur de domaine exige une liaison forte :

| Date | Étape |
|---|---|
| Mai 2022 | Mode compatibilité : l'absence de lien fort est journalisée, pas bloquée |
| Février 2025 | *Application complète* (*Full Enforcement*) par défaut |
| 9 septembre 2025 | Le retour en mode compatibilité n'est plus possible |

Le calendrier et les formats de mapping sont dans la note de Microsoft.[^kb5014754]

| Mapping | Exemple (`altSecurityIdentities`) | Force |
|---|---|---|
| Extension SID dans le certificat | Ajoutée automatiquement par AD CS | Fort |
| Émetteur + numéro de série | `X509:<I>…<SR>…` | Fort |
| Identifiant de la clé du sujet (SKI) | `X509:<SKI>…` | Fort |
| Empreinte SHA-1 de la clé publique | `X509:<SHA1-PUKEY>…` | Fort |
| Émetteur + sujet | `X509:<I>…<S>…` | Faible |
| Sujet seul, adresse mail | `X509:<S>…`, `X509:<RFC822>…` | Faible |

Les certificats délivrés par une PKI tierce (cartes à puce d'une autre organisation, par exemple), qui ne contiennent pas l'extension SID, doivent recevoir un mapping fort explicite dans `altSecurityIdentities`, sinon l'ouverture de session échoue.

**Seconde exigence, moins connue : l'AC doit être dans NTAuth.** La mise à jour **KB5057784** (CVE-2025-26647) oblige le contrôleur de domaine à vérifier que l'AC émettrice figure dans le conteneur *NTAuth* de l'annuaire, même quand le compte est relié par l'identifiant de clé (SKI). Le blocage est actif depuis juillet 2025 et n'est plus contournable depuis octobre 2025.[^kb5057784]

- Une AC oubliée dans NTAuth (PKI tierce, ancienne AC, cartes d'une autre organisation) provoque donc des refus, avec l'événement 21, là où tout marchait auparavant.
- Les certificats autosignés de Windows Hello (*Key Trust*) et des comptes de machine sont un cas à part : Microsoft indique que les événements 45 qu'ils produisent peuvent être ignorés.
- NTAuth est une liste **très sensible** : y ajouter une AC, c'est lui permettre de créer n'importe quelle identité du domaine. Une AC qui n'émet que des certificats de serveurs n'a rien à y faire.

## Détecter les abus

L'audit de l'AC n'est **pas actif par défaut** : il faut activer la sous-catégorie *Audit des services de certification* (stratégie d'audit avancée) **et** le filtre d'audit de l'AC (onglet *Audit* des propriétés de l'AC). Les événements sont alors écrits dans le journal **Security** du serveur de l'AC :

| Event ID | Événement | Intérêt |
|---|---|---|
| 4886 | L'AC a reçu une demande de certificat | Qui demande, quel modèle |
| 4887 | L'AC a approuvé une demande et délivré un certificat | Numéro de demande, demandeur, sujet ; à rapprocher du SAN réel (ci-dessous) |
| 4888 | L'AC a refusé une demande | Tentatives sur un modèle non autorisé |
| 4889 | Demande mise en attente | Modèles avec approbation |
| 4870 | Un certificat a été révoqué | Suivi des révocations |
| 4890 / 4891 | Paramètres de l'AC modifiés | Changement de configuration (ESC6, ESC7) |
| 4898 | Modèle chargé par l'AC | Inventaire des modèles actifs |
| 4899 | Un modèle a été mis à jour | Modification suspecte d'un modèle (ESC4) ; noté par l'AC quand elle recharge le modèle, pas au moment du changement |
| 4900 | La sécurité d'un modèle a été mise à jour | Changement de permissions |

**Le piège du SAN.** Quand le nom est inscrit dans la CSR elle-même, les anciennes versions de ces événements ne l'affichent pas : elles montrent le demandeur, pas l'identité obtenue. Pour repérer un ESC1, il faut :

- comparer, dans la **base de l'AC** (`certsrv.msc`, *Certificats délivrés*), le *Nom du demandeur* et le SAN du certificat ;
- ou exploiter le champ dédié au SAN quand la version de Windows et l'outil de collecte le fournissent, comme le fait la règle d'Elastic contre Certighost.[^elastic-certighost]

Pour un modèle modifié, l'événement **5136** du contrôleur de domaine (modification d'un objet AD) donne l'auteur et l'heure exacte, si l'audit des objets est configuré.

Côté contrôleur de domaine :

| Journal | Event ID | Intérêt |
|---|---|---|
| Security | 4768 | Demande de TGT : les champs *Certificate Issuer Name*, *Serial Number* et *Thumbprint* sont remplis quand l'authentification se fait par certificat (PKINIT) |
| System (Kdcsvc) | 39 | Certificat valide mais **sans mapping fort** au compte |
| System (Kdcsvc) | 40 | Certificat émis **avant la création** du compte |
| System (Kdcsvc) | 41 | Le SID du certificat **ne correspond pas** au compte |
| System (Kdcsvc) | 45, puis 21 | L'AC émettrice **n'est pas dans NTAuth** (KB5057784) ; le 21 accompagne le refus |

Trois signaux méritent une investigation :

- une **4768 avec certificat** pour un compte d'administrateur qui n'utilise jamais de carte à puce ;
- la **même empreinte de certificat** utilisée depuis plusieurs adresses, alors que la clé est censée être dans un TPM ;
- une **connexion sortante de l'AC** vers une machine qui n'est pas un contrôleur de domaine.

Côté poste, l'événement **1007** du journal *CertificateServicesClient-Lifecycle-System* signale l'export d'un certificat, clé comprise si elle est exportable. Une règle Sigma publique l'utilise.[^sigma-1007]

## Réagir à un certificat frauduleux

1. **Identifier** : numéro de demande, numéro de série, empreinte, modèle, compte demandeur, identité obtenue.
2. **Désactiver** les comptes concernés, demandeur **et** identité usurpée : c'est l'action la plus rapide.
3. **Révoquer** le certificat, publier la CRL et vérifier qu'elle est téléchargeable.
4. **Fermer la porte** : dépublier le modèle ou couper le service d'inscription en cause, avant de rétablir les comptes.
5. **Traiter les tickets et les sessions** déjà obtenus : la révocation ne les annule pas.
6. **Chercher les autres** : tous les certificats émis par ce modèle, par ce demandeur, depuis ce poste.
7. **Conserver les preuves** : base et journaux de l'AC, journaux IIS de l'inscription web, 4768 des contrôleurs de domaine.

Si un compte de contrôleur de domaine ou d'administrateur a été usurpé, il faut considérer le **domaine entier** comme compromis : les condensats de tous les comptes, `krbtgt` compris, ont pu être copiés.

**Si c'est la clé de l'AC qui a été volée**, la procédure change. L'attaquant fabrique des certificats que l'AC n'a jamais vus : aucun événement 4886, aucune ligne dans la base, donc **aucun numéro de série à révoquer**. Il faut révoquer le certificat de l'AC elle-même, la retirer de NTAuth et reconstruire.

## Durcissement en résumé

- [ ] L'AC d'entreprise est traitée comme un actif de niveau 0 ; sa clé est dans un HSM ; la racine est hors ligne.
- [ ] Aucun modèle d'authentification ne laisse le demandeur fournir le sujet sans approbation.
- [ ] Les permissions d'inscription sont limitées aux groupes qui en ont besoin ; les modèles inutiles sont dépubliés.
- [ ] Seuls les administrateurs PKI peuvent modifier les modèles et l'AC.
- [ ] `EDITF_ATTRIBUTESUBJECTALTNAME2` est désactivé.
- [ ] L'inscription web est supprimée ou passe en HTTPS avec EPA ; NTLM est restreint.
- [ ] Le mapping fort est appliqué (mode *Full Enforcement*) et les mappings tiers sont forts.
- [ ] Aucune AC n'omet l'extension SID (ESC16), et NTAuth ne contient que les AC d'ouverture de session.
- [ ] Les modèles **serveur** où le demandeur choisit le nom sont eux aussi restreints (ESC17).
- [ ] Toutes les AC ont les correctifs de juillet à septembre 2026 ; `ms-DS-MachineAccountQuota` vaut 0.
- [ ] Aucune AC n'a de clé P-256, et aucun modèle n'en émet.
- [ ] L'audit de l'AC est activé et ses journaux sont envoyés au SIEM.
- [ ] Les modèles et leurs ACL sont revus périodiquement.

Les mesures réseau associées (désactiver le relais NTLM, signature et liaison de canal LDAP) sont détaillées dans les fiches de durcissement Windows.

[^mdi]: Microsoft Learn, [Defender for Identity : évaluations des certificats](https://learn.microsoft.com/en-us/defender-for-identity/security-posture-assessments/certificates).
[^esc-catalog]: SecureW2, [AD CS ESC Escalation Catalog](https://securew2.com/blog/ad-cs-esc-escalation-catalog), 2026.
[^msrc-54121]: Microsoft, [CVE-2026-54121](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-54121), 14 juillet 2026.
[^csa-certighost]: Cloud Security Alliance, [Certighost: AD CS Domain Controller Impersonation](https://labs.cloudsecurityalliance.org/research/csa-research-note-certighost-adcs-domain-controller-imperson/), 2026.
[^msrc-62818]: Microsoft, [CVE-2026-62818](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-62818), 11 août 2026, et [CVE-2026-62810](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-62810), 8 septembre 2026.
[^ms-esc]: Microsoft, [Help desk impersonation to AD CS abuse](https://www.microsoft.com/en-us/security/blog/2026/10/30/help-desk-impersonation-ad-cs-abuse-investigating-esc1-esc8-intrusion-paths/), 30 octobre 2026.
[^kb5014754]: Microsoft, [KB5014754 : authentification par certificat sur les contrôleurs de domaine](https://support.microsoft.com/en-us/help/5014754).
[^kb5057784]: Microsoft, [KB5057784 : protections contre CVE-2025-26647](https://support.microsoft.com/en-us/help/5057784).
[^elastic-certighost]: Elastic, [Potential CertiGhost AD CS Machine Identity Mismatch](https://www.elastic.co/docs/reference/security/prebuilt-rules/rules/windows/credential_access_adcs_certificate_identity_transposition).
[^sigma-1007]: SigmaHQ, [Certificate Exported From Local Certificate Store](https://github.com/SigmaHQ/sigma/blob/master/rules/windows/builtin/certificate_services_client_lifecycle_system/win_certificateservicesclient_lifecycle_system_cert_exported.yml).

---
