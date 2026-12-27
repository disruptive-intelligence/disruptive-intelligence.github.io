---
title: Chapitre 7 — Mots de passe, gestionnaire, passkeys, MFA et SIM swap
source: Cyber/11 Concepts/Au quotidien/Cybersécurité du quotidien.md
note: Cybersécurité du quotidien
up:
- - Cybersécurité du quotidien
  - ../index.md
- - 'Partie II — Fondations : appareils, comptes et continuité'
  - index.md
---

## 7.1 Le vrai problème : la réutilisation

- Le risque principal n'est pas le mot de passe un peu faible, c'est le mot de passe **réutilisé**.
- Quand un service est piraté, les couples email + mot de passe sont essayés automatiquement partout ailleurs : c'est le **bourrage d'identifiants** (*credential stuffing*).
    - Exemple : la fuite LinkedIn de 2012, avec ses mots de passe mal protégés, a été revendue en 2016 et a servi à forcer d'autres comptes.[^q7-li]
- Toutes les fuites ne contiennent pas de mots de passe : beaucoup n'exposent « que » des identités et des adresses. Elles servent alors à personnaliser les arnaques.
- Vérifier : **Have I Been Pwned** (haveibeenpwned.com) indique si une adresse email figure dans une fuite connue.

## 7.2 Le gestionnaire de mots de passe

- La seule solution réaliste pour avoir un mot de passe unique partout : il génère, chiffre et remplit à votre place.
- **Lequel** : Bitwarden (gratuit, open source), 1Password (payant, ergonomique), KeePassXC (local, gratuit). Comparaison au Ch.28.
- **Un avantage oublié** : il ne remplit rien sur un faux site, parce que l'adresse ne correspond pas. S'il reste muet sur « votre banque », méfiance.
- **Le mot de passe maître** :
    - unique, jamais utilisé ailleurs ;
    - une **phrase de passe** faite de mots **tirés au hasard** (dés, générateur), pas choisis. La CNIL retient 7 mots minimum quand le mot de passe est la seule protection ;[^q7-cnil]
    - pas de citation, de paroles de chanson, d'année ni de prénom ;
    - ne reprendre aucun exemple lu dans un cours ou sur un site.
- **Inutile de le changer tous les 3 mois** : les recommandations actuelles demandent de changer un mot de passe en cas de compromission, pas à date fixe.[^q7-nist]
- La migration prend une heure ou deux. C'est l'investissement le plus rentable de tout ce cours.

## 7.3 Le MFA (authentification multi-facteurs)

Le MFA ajoute un second facteur : ce que l'on **possède** (téléphone, clé) ou ce que l'on **est** (empreinte), en plus de ce que l'on **connaît**.

| Méthode | Résiste à l'hameçonnage ? | Remarque |
|---|---|---|
| **Passkey (clé d'accès)** | Oui | Liée au vrai site : ne fonctionne pas sur une copie |
| **Clé physique** (YubiKey…) | Oui | La plus robuste ; en acheter deux |
| **Validation dans l'application** | En partie | Lire ce qu'on valide ; attention aux demandes répétées |
| **Code d'une application (TOTP)** | Non | Un faux site peut le relayer en direct |
| **SMS** | Non | Vulnérable aussi au SIM swap ; mieux que rien |

- **Applications de codes** :
    - Aegis et 2FAS : open source ;
    - Ente Auth : sauvegarde chiffrée de bout en bout ;
    - Proton Authenticator : multiplateforme ;
    - Google Authenticator : utilisable ;
    - Authy : pratique, mais des numéros de téléphone d’utilisateurs ont été exposés en 2024.[^q7-authy]
- **Codes dans le gestionnaire ou dans une application à part ?**
    - À part (ou clé physique) pour les comptes critiques : email maître, gestionnaire lui-même. Sinon, un seul coffre compromis livre les deux facteurs.
    - Dans le gestionnaire pour les comptes secondaires : acceptable, et souvent mieux que le SMS.
- **Banque** : en France, l'authentification forte passe par l'application bancaire ou un boîtier. Choisir le moyen le plus robuste proposé.
- **Passkeys** : une clé cryptographique remplace le mot de passe, déverrouillée par la biométrie ou le code de l'appareil.
    - Apple, Google et Microsoft les prennent en charge, comme de nombreux grands services.
    - Les activer quand c'est proposé, et vérifier qu'elles sont synchronisées ou enregistrées sur deux appareils.
- **Codes de récupération** : à imprimer ou ranger en lieu sûr, **pas uniquement dans le téléphone**.
- **Fatigue MFA** : l'attaquant envoie des dizaines de demandes jusqu'à ce que vous acceptiez.
    - Ne jamais valider une demande que vous n'avez pas déclenchée.
    - Une demande inattendue signifie souvent que **le mot de passe est déjà connu** : le changer.

![Deux clés de sécurité YubiKey, l'une au format USB-A, l'autre USB-C](../../../../assets/cybersecurite-du-quotidien-cle-securite.webp)

*Deux clés de sécurité, USB-A et USB-C. La clé vérifie elle-même l'adresse du site. Photo : [Tony Webster, recadrée par SUM1](https://commons.wikimedia.org/w/index.php?curid=185826756), [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/deed.fr).*

## 7.4 Le SMS comme second facteur, et l'attaque SIM swap

Le **SIM swap** consiste à faire transférer votre numéro sur la carte SIM de l'attaquant :

1. Il rassemble des informations sur vous (fuites, réseaux sociaux, hameçonnage).
2. Il contacte votre opérateur en se faisant passer pour vous (« j'ai perdu ma SIM »), pirate votre espace client, ou demande une portabilité vers un autre opérateur.
3. Il convainc le service client, ou un complice, de procéder au transfert.
4. Votre téléphone perd le réseau. Lui reçoit **tous** vos SMS, dont les codes.
5. Il réinitialise vos mots de passe et s'attaque à vos comptes.

L'**eSIM** ne change pas le problème : c'est le profil qui est transféré, parfois en quelques minutes.

![Une main tient une pile de cartes SIM de différents opérateurs](../../../../assets/cybersecurite-du-quotidien-cartes-sim.webp)

*Le numéro n'est pas dans la carte SIM : l'opérateur peut l'attribuer à une autre carte, et c'est ce que l'escroc obtient. Photo : [mroach](https://www.flickr.com/photos/73569497@N00/2836146903), [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0/deed.fr).*

**Signaux d'alerte** :

- perte soudaine et inexpliquée du réseau (« Pas de service », « SOS uniquement ») ;
- SMS ou email de l'opérateur annonçant une nouvelle SIM, une eSIM ou une portabilité que vous n'avez pas demandée ;
- notifications de connexion que vous n'avez pas déclenchées ;
- opérations bancaires inconnues.

**Réaction immédiate** :

1. Appeler l'opérateur **depuis un autre téléphone** pour bloquer la SIM frauduleuse et récupérer le numéro.
2. Prévenir la banque et faire vérifier les opérations récentes.
3. Changer les mots de passe critiques depuis un autre appareil.
4. Déposer plainte.

**Prévention** :

- **Préférer passkey, clé physique ou application de codes** au SMS pour les comptes critiques.
- **Protéger l'espace client de l'opérateur** : mot de passe unique et double authentification. C'est lui qui permet de commander une SIM ou de récupérer le code de portabilité (RIO).
- **Ne jamais communiquer son RIO** ni un code reçu de l'opérateur. Le RIO s'obtient en appelant le 3179, il sert à changer d'opérateur.
- **Demander à l'opérateur** quelles protections existent contre le changement de SIM et la portabilité : elles varient d'un opérateur à l'autre.
- **Mettre un code PIN sur la SIM** : il ne bloque pas le SIM swap, mais il empêche un voleur d'utiliser votre SIM dans un autre téléphone.
- **Limiter l'exposition publique du numéro**, surtout à côté du nom et de la date de naissance.

**À retenir** : un numéro de téléphone n'est pas une preuve d'identité fiable. À choisir, préférer une méthode qui n'en dépend pas.

[^q7-li]: Have I Been Pwned, [LinkedIn (2012)](https://haveibeenpwned.com/Breach/LinkedIn).
[^q7-cnil]: CNIL, [Mots de passe : recommandations pour maîtriser sa sécurité](https://www.cnil.fr/fr/mots-de-passe-recommandations-pour-maitriser-sa-securite).
[^q7-nist]: NIST, [SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html), 2025.
[^q7-authy]: Twilio, [Security Alert: Authy App](https://www.twilio.com/en-us/changelog/Security_Alert_Authy_App_Android_iOS), juillet 2024.

---

<a id="chapitre-8"></a>
