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

## 32.1 FranceConnect : la clé maîtresse de l'administration

**Ce que c'est**

- Un bouton de connexion commun à plus de 1 500 services, utilisé par environ 45 millions de personnes.
- **Pas un compte** : un mécanisme qui réutilise un compte existant, au choix. Il n'y a donc pas de « mot de passe FranceConnect » : on change celui du compte utilisé.
- **Comptes disponibles** fin 2026 : impots.gouv.fr, Ameli, L'Identité Numérique La Poste, MSA, France Identité, TrustMe, appli carte Vitale. YRIS a fermé le 1er juillet 2026.[^q32-fc]
- **FranceConnect+** : version renforcée pour les démarches sensibles, dont Mon Compte Formation. Elle n'accepte que La Poste et France Identité.

**Ce qu'un attaquant peut faire**

- Changer l'IBAN d'un remboursement ou d'une allocation.
- Lire avis d'imposition, attestations et documents sociaux, et s'en servir pour un crédit.
- Modifier l'adresse et détourner le courrier.
- Souscrire une formation ou une démarche à votre place.

**Les bonnes pratiques**

- **Mot de passe unique** sur **chaque** compte pivot, y compris ceux qu'on n'utilise jamais : le plus faible ouvre la porte.
- **Second facteur** :
    - impots.gouv.fr envoie un code par email. Il ne vaut que ce que vaut votre boîte email ;
    - Ameli envoie un code à usage unique.
- **Préférer France Identité** avec une carte d'identité au format carte bancaire (délivrée depuis 2021) : il faut la **carte**, le **code** et le **téléphone**. C'est le niveau de garantie élevé du règlement européen eIDAS.[^q32-fid]
- **Lire l'email de FranceConnect** envoyé à chaque connexion, et consulter l'historique dans son tableau de bord.
- **Couper** depuis ce tableau de bord les comptes qu'on n'utilise pas, quand c'est proposé.

## 32.2 Les services administratifs principaux

| Service | Ce qu'il contient | Le risque |
|---|---|---|
| **impots.gouv.fr** | Déclarations, avis, IBAN, comptes bancaires (FICOBA) | IBAN modifié, avis réutilisés pour un prêt |
| **Ameli** | Remboursements, attestations, IBAN | IBAN modifié, données médicales |
| **CAF** | Allocations, ressources | IBAN de versement modifié |
| **France Titres (ex-ANTS)** | Carte d'identité, passeport, permis, carte grise | Demande de titre en votre nom |
| **Mon Compte Formation** | Droits CPF | Droits siphonnés par de fausses formations |
| **France Travail** | Allocations, candidatures | Fraude aux allocations, données revendues |
| **Mon espace santé** | Dossier médical | cf. Ch.33 |
| **L'Identité Numérique La Poste** | Moyen d'identification, valable sur FranceConnect+ | À protéger comme une banque |

**Le contrôle annuel** : se connecter à chacun, vérifier l'**IBAN**, l'**email** et le **téléphone** enregistrés.

## 32.3 Phishing administratif : les pièges fréquents

| Le message | La réalité |
|---|---|
| « Remboursement d'impôt de X €, cliquez pour confirmer » | Les remboursements arrivent sur le compte déjà déclaré, sans confirmation |
| « Votre dossier Ameli est incomplet, 48 h pour agir » | Passer par ameli.fr ou l'application, jamais par le lien |
| « Votre carte Vitale expire » | Elle n'a pas de date d'expiration |
| « Votre CPF expire » | Mensonge récurrent, et le démarchage est interdit |
| « Votre carte grise / permis est en attente » | Démarches sur ants.gouv.fr uniquement |
| « Vous avez une amende impayée » | Paiement sur antai.gouv.fr ou amendes.gouv.fr uniquement |
| « Votre véhicule a franchi un péage » | Aller sur le site de l'exploitant, tapé à la main |

- **Les pics** : printemps (déclaration de revenus), rentrée (CAF), fin d'année (CPF).
- **La règle** : aucune administration ne demande un mot de passe, un code ou une carte par message.

## 32.3 bis — Abus autour des aides publiques

*(MaPrimeRénov', CPF, énergie, mutuelle)*

Le mécanisme : quelqu'un vous contacte pour vous « aider à ne pas perdre vos droits », contre des informations ou un paiement.

- **MaPrimeRénov'** : aucun organisme public ne démarche. Conseils gratuits sur france-renov.gouv.fr, artisans RGE dans l'annuaire officiel.
    - Arnaques : dossier monté à votre nom et prime détournée, travaux non éligibles.
- **CPF** : il ne se transfère pas et ne se retire pas en argent. Tout passe par moncompteformation.gouv.fr.
- **Chèque énergie** : envoyé automatiquement à une partie des foyers. Ceux qui y ont droit sans l'avoir reçu doivent le **demander** au guichet officiel (en 2026, du 1er avril au 31 décembre), sur chequeenergie.gouv.fr.
- **Mutuelle et complémentaire santé solidaire** : « votre mutuelle est résiliée », « vous avez droit à la mutuelle gratuite ». La vraie démarche se fait sur ameli.fr.
- **CAF** : jamais de RIB ni d'identifiant demandés par message. Démarches sur caf.fr et l'application officielle.

**Démarchage téléphonique : la règle a changé**

- Depuis le **11 août 2026**, une entreprise ne peut plus appeler un particulier pour lui vendre quelque chose **sans son consentement préalable**. Bloctel a disparu.[^q32-demarch]
- Un contrat conclu après un appel interdit n'est pas valable.
- Conséquence pratique : un appel commercial que vous n'avez pas demandé est **suspect par défaut**. Le signaler sur **SignalConso**.

**Le réflexe commun** :

1. Je n'ai rien demandé → arnaque.
2. Une aide publique se demande sur le site officiel, pas auprès de quelqu'un qui appelle.
3. Un vrai professionnel ne réclame ni numéro fiscal, ni RIB, ni pièce d'identité avant un devis ou un contrat.

## 32.4 Le réflexe administratif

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
