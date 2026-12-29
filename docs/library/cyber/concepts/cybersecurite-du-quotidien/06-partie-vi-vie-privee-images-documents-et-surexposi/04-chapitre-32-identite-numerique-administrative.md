---
title: Chapitre 32 — Identité numérique administrative
source: Cyber/11 Concepts/Au quotidien/Cybersécurité du quotidien.md
note: Cybersécurité du quotidien
up:
- - Cybersécurité du quotidien
  - ../index.md
- - Partie VI — VIE privée, images, documents et surexposition
  - index.md
---

FranceConnect, Ameli, impôts, CAF

*Beaucoup de gens protègent mieux leur banque que leur compte Ameli ou impôts. Pourtant, le potentiel d'usurpation est comparable.*

Impôts, santé, allocations, papiers d'identité, formation : presque toute la vie administrative passe désormais par quelques comptes en ligne. Et ces comptes se tiennent les uns les autres, puisque l'un d'eux suffit souvent à ouvrir les autres.

## 32.1 FranceConnect : la clé maîtresse de l'administration

**FranceConnect** est le système d'identification partagé de l'administration française : un bouton de connexion commun à plus de 1 500 services, utilisé par environ 45 millions de personnes.

FranceConnect n'est pas « un compte unique » avec un mot de passe propre — c'est un **mécanisme de fédération d'identité** qui permet de se connecter à un service public via un fournisseur d'identité partenaire au choix. Il n'existe donc pas de « mot de passe FranceConnect » : on change celui du compte utilisé (Ameli, impôts, La Poste, etc.), chez ce fournisseur.

Fin 2026, les **comptes disponibles** sont impots.gouv.fr, Ameli, L'Identité Numérique La Poste, MSA, France Identité, TrustMe et l'appli carte Vitale. YRIS a fermé le 1er juillet 2026.[^q32-fc] Cette liste évolue, et se vérifie sur franceconnect.gouv.fr. Si l'un des comptes que vous utilisez est compromis, tous les services accessibles par FranceConnect le sont aussi.

**FranceConnect+** est la version renforcée, exigée pour les démarches sensibles, dont Mon Compte Formation. Elle n'accepte que La Poste et France Identité.

Les **conséquences d'une compromission** sont concrètes et lourdes : modification de l'IBAN d'un remboursement ou d'une allocation (les fonds partent vers le compte de l'attaquant), accès à des documents administratifs, fiscaux, sociaux ou médicaux selon les services concernés (avis d'imposition, attestations, données CAF, dossier médical), qui serviront à monter un crédit frauduleux, modification de l'adresse fiscale (et donc détournement des courriers officiels), souscription d'une formation ou d'une démarche à votre place.

Les **bonnes pratiques** tiennent en quelques gestes, à faire une fois pour toutes :

- **Mot de passe unique et fort** sur **chaque** compte pivot (Ameli, impôts, etc.), y compris ceux qu'on n'utilise jamais : c'est le plus faible qui ouvre la porte.
- **Second facteur** sur les comptes pivots : Ameli envoie un code à usage unique, impots.gouv.fr un code par email. Ce dernier ne vaut que ce que vaut votre boîte email.
- **Préférer France Identité** quand c'est possible. L'application lit la puce de la carte d'identité au format carte bancaire (délivrée depuis 2021). Il faut la **carte**, le **code** et le **téléphone** : c'est le **niveau de garantie élevé** au sens du règlement européen eIDAS, le plus haut.[^q32-fid]
- **Lire l'email de FranceConnect** envoyé à chaque connexion, et consulter de temps en temps l'historique dans son tableau de bord. On peut aussi y **couper** les comptes qu'on n'utilise pas, quand c'est proposé.
- **Vigilance phishing** : les emails « Ameli », « impôts », « CAF », « ANTS » sont parmi les phishings les plus répandus (parfois en pic saisonnier — campagne de déclaration fiscale au printemps, rentrée scolaire pour la CAF). Aucune administration ne demande JAMAIS un mot de passe ou un code par email ou SMS. En cas de doute, accéder au site directement en tapant l'URL.

## 32.2 Les services administratifs principaux

**impots.gouv.fr** : compte fiscal personnel, déclarations, avis d'imposition, prélèvements à la source, espace particulier. Le compromettre permet de modifier l'IBAN de remboursement, falsifier des avis d'imposition (utilisables pour souscrire un prêt frauduleux), et consulter la liste de vos comptes bancaires (FICOBA). **Mot de passe unique, MFA actif.**

**Ameli (Assurance Maladie)** : remboursements, attestations, carte Vitale numérique, accès partiel à Mon espace santé. Le compromettre permet de modifier les coordonnées bancaires pour les remboursements et d'accéder à des éléments médicaux. **Mot de passe unique, code temporaire actif.**

**CAF** : aides sociales, allocations, déclarations de ressources, attestations. Conséquence d'une compromission : modification de l'IBAN de versement des aides, fraudes aux déclarations.

**France Titres (ex-ANTS)** : démarches de titres (carte d'identité, passeport, permis de conduire, carte grise). Un accès frauduleux permet de demander un titre au nom de la victime, et de récupérer des données d'état civil complètes.

**Mon Compte Formation (CPF)** : crédits formation, démarches de financement. Cible historique d'arnaques (« votre CPF expire » — il n'expire jamais ; « récupérez vos droits avant la fin de l'année » — c'est faux). De faux organismes de formation ont longtemps siphonné les droits des victimes avec des inscriptions fictives. Le service a été durci depuis, avec l'obligation de passer par FranceConnect+, mais la vigilance reste de mise.

**France Travail** (anciennement Pôle Emploi) : déclarations mensuelles, allocations chômage, candidatures. Le risque est double : la fraude aux allocations, et la revente de données très complètes sur votre parcours.

**Mon espace santé** : dossier médical numérique, carnet de santé, ordonnances, comptes-rendus. Sujet traité spécifiquement au Ch.33.

**La Poste Identité Numérique** : moyen d'identification alternatif (niveau Substantiel) basé sur la vérification physique en bureau de poste. Utilisable pour FranceConnect+ (les démarches les plus sensibles). Si activé, le sécuriser avec le même soin qu'un compte bancaire.

**Le contrôle annuel** prend une demi-heure : se connecter à chacun, et vérifier l'**IBAN**, l'**email** et le **téléphone** enregistrés. Ce sont les trois champs qu'un fraudeur modifie en premier, et ceux que l'on ne regarde jamais.

## 32.3 Phishing administratif : les pièges fréquents

Les phishings administratifs exploitent l'autorité institutionnelle et la crainte des conséquences fiscales/sociales. Quelques scénarios récurrents :

| Le message | La réalité |
|---|---|
| « Remboursement d'impôt de X €, cliquez pour confirmer » | Les remboursements arrivent sur le compte déjà déclaré, sans confirmation |
| « Votre dossier Ameli est incomplet, 48 h pour agir » | Passer par ameli.fr ou l'application, jamais par le lien |
| « Votre carte Vitale expire » | Elle n'a pas de date d'expiration |
| « Votre CPF expire » | Mensonge récurrent, et le démarchage est interdit |
| « Votre carte grise / permis est en attente » | Démarches sur ants.gouv.fr uniquement |
| « Vous avez une amende impayée » | Paiement sur antai.gouv.fr ou amendes.gouv.fr uniquement |
| « Votre véhicule a franchi un péage » | Aller sur le site de l'exploitant, tapé à la main |

Ces messages suivent le calendrier. Ils se multiplient au **printemps** avec la déclaration de revenus, à la **rentrée** pour la CAF, et en **fin d'année** pour le CPF. Un message qui tombe au bon moment paraît vrai pour cette seule raison.

Les amendes et les péages demandent une attention particulière, car les sommes sont faibles et la crainte d'une majoration pousse à payer vite. Les vrais paiements se font uniquement sur les sites officiels, où l'on entre soi-même le numéro de l'avis.

La règle générale ne connaît pas d'exception : aucune administration ne demande un mot de passe, un code ou une carte par message.

## 32.3 bis — Abus autour des aides publiques

*(MaPrimeRénov', CPF, énergie, mutuelle)*

Les aides publiques attirent les escrocs pour une raison simple : beaucoup de gens savent qu'elles existent, peu savent exactement comment elles fonctionnent. Le mécanisme classique : un démarchage (téléphone, SMS, email, réseau social, voire à domicile) propose d'aider la victime à « ne pas perdre ses droits » ou « récupérer une aide à laquelle elle a droit » — en échange d'informations personnelles ou d'un paiement.

**MaPrimeRénov'** et aides à la rénovation énergétique : aucun organisme public ne démarche pour MaPrimeRénov'. Les vrais conseils sont gratuits et accessibles via les Espaces Conseil France Rénov' (france-renov.gouv.fr). Les artisans agréés RGE (Reconnu Garant de l'Environnement) figurent sur l'annuaire officiel. Les arnaques : faux conseillers qui collectent RIB et avis d'imposition pour monter un dossier au nom de la victime puis détourner la prime, ou entreprises non RGE qui font signer des travaux non éligibles à l'aide promise.

**CPF (Compte Personnel de Formation)** : le CPF n'expire jamais, ne se transfère pas, et ne se retire pas en liquide. Toute communication qui annonce le contraire est une arnaque. Les formations CPF légitimes passent par le site officiel **moncompteformation.gouv.fr**, et seuls les organismes certifiés Qualiopi peuvent y être référencés. Le démarchage pour le CPF est interdit par la loi depuis décembre 2022.

**Chèque énergie** : il est envoyé automatiquement à une partie des foyers. Ceux qui y ont droit sans l'avoir reçu doivent le **demander** au guichet officiel, sur chequeenergie.gouv.fr (en 2026, du 1er avril au 31 décembre). Les arnaques : faux SMS « votre chèque énergie est disponible », faux site qui demande le numéro fiscal et un RIB.

**Mutuelle santé / complémentaire santé solidaire (CSS)** : démarchages frauduleux par téléphone (« votre mutuelle est résiliée », « vous avez droit à la mutuelle gratuite, communiquez-moi vos coordonnées »). La vraie démarche se fait sur ameli.fr. Aucun « conseiller mutuelle officiel » n'appelle de lui-même.

**Aides CAF et allocations** : la CAF ne demande jamais de saisir RIB ou identifiants par SMS ou email, ni de « débloquer » une aide via un lien. Les démarches passent par caf.fr et l'app Caf - Mon Compte officielle.

**Démarchage téléphonique : la règle a changé.** Depuis le **11 août 2026**, une entreprise ne peut plus appeler un particulier pour lui vendre quelque chose **sans son consentement préalable**. Bloctel a disparu.[^q32-demarch] Un contrat conclu après un appel interdit n'est pas valable. En pratique, un appel commercial que vous n'avez pas demandé est donc **suspect par défaut**, et se signale sur **SignalConso**.

Le réflexe commun à toutes ces aides : (1) si on n'a rien demandé, partir du principe que c'est une arnaque ; (2) les aides publiques se demandent depuis le site officiel, jamais via un intermédiaire qui démarche ; (3) un intermédiaire légitime (artisan RGE, organisme de formation Qualiopi) ne demande pas le numéro fiscal, le RIB, ou la copie de la CNI avant un devis ou un contrat ; (4) signaler les démarchages frauduleux via SignalConso (signal.conso.gouv.fr) en plus des canaux habituels.

## 32.4 Le réflexe administratif

Toutes ces arnaques se défont avec la même habitude, qui consiste à ne jamais entrer dans une administration par la porte que l'on vous tend :

- Taper l'adresse ou utiliser un favori. L'État utilise **.gouv.fr** ; ameli.fr, caf.fr et msa.fr sont des exceptions connues.
- Point d'entrée sûr : **service-public.gouv.fr** (nouvelle adresse de service-public.fr).
- Ne jamais cliquer dans un message « administratif ». Se connecter à son espace : si c'est vrai, l'information y est.
- Signaler : Signal Spam ou 33700.

> **🔵 Lina — Épisode 8 :** Lina reçoit un email « impots.gouv.fr — votre remboursement de 247 € est en attente de confirmation ». L'email est très bien fait : logo Marianne, mise en page officielle, ton administratif. Le lien pointe vers « impots-gouv-particuliers.fr » — domaine qui ressemble mais n'est PAS impots.gouv.fr (le vrai domaine n'a pas de « particuliers » dans le nom). Lina ne clique pas et va directement sur impots.gouv.fr en tapant l'URL : aucun remboursement en attente. Elle signale l'email à Signal Spam et le supprime. Réflexe : 30 secondes, zéro dégât.

[^q32-fc]: FranceConnect, [Comptes disponibles](https://franceconnect.gouv.fr/comptes-disponibles), consulté en décembre 2026.
[^q32-fid]: [France Identité](https://france-identite.gouv.fr/), application officielle d’identité numérique.
[^q32-demarch]: Service Public, [Démarchage téléphonique : ce qui change](https://www.service-public.gouv.fr/particuliers/actualites/A19003), 2026.

---

<a id="chapitre-33"></a>
