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

Le risque le plus structurant n'est pas le mot de passe faible — c'est le mot de passe réutilisé. Quand un service est piraté, les couples email et mot de passe sont essayés automatiquement sur des dizaines d'autres services : c'est le **bourrage d'identifiants** (*credential stuffing*). La fuite LinkedIn de 2012 en est l'exemple le plus connu : ses mots de passe, mal protégés, ont été revendus en 2016 et ont servi à forcer d'autres comptes.[^q7-li] Si le même mot de passe est utilisé sur Netflix ET sur la banque, la fuite du premier ouvre aussi la seconde.

Personne ne tape ces essais à la main. Des programmes parcourent des millions de couples et notent ceux qui s'ouvrent. C'est pourquoi l'argument « mon compte n'intéresse personne » ne tient pas : personne ne vous a choisi.

Toutes les fuites ne contiennent pas de mots de passe. Beaucoup n'exposent « que » des identités et des adresses, qui servent alors à personnaliser les arnaques. Le site **Have I Been Pwned** (haveibeenpwned.com) indique gratuitement si une adresse email figure dans une fuite connue.

## 7.2 Le gestionnaire de mots de passe

La seule solution réaliste pour avoir des mots de passe uniques partout : un gestionnaire de mots de passe (Bitwarden — gratuit et open source, 1Password — payant et très ergonomique, KeePassXC — local et gratuit). Le gestionnaire génère un mot de passe unique et aléatoire pour chaque compte, le stocke de manière chiffrée, et le remplit automatiquement.

L'utilisateur ne retient qu'un seul mot de passe : le mot de passe maître. Ce mot de passe maître doit être long, mémorisable, et UNIQUE — ne jamais l'utiliser ailleurs. La comparaison détaillée est au Ch.28. La migration vers le gestionnaire prend une heure ou deux — c'est l'investissement le plus rentable de toute la cybersécurité personnelle.

Le gestionnaire a un avantage que l'on oublie : il ne remplit **rien sur un faux site**, parce que l'adresse ne correspond pas. Là où l'œil se laisse tromper par un logo, lui compare des caractères. S'il reste muet sur la page de « votre banque », c'est un avertissement à prendre au sérieux.

Pour le mot de passe maître, le plus sûr est une **phrase de passe** faite de mots **tirés au hasard**, avec des dés ou un générateur. Ils ne doivent pas être choisis, car nos choix sont prévisibles : une citation, des paroles de chanson, une année ou un prénom se devinent. La CNIL retient 7 mots minimum quand le mot de passe est la seule protection.[^q7-cnil] Et l'on ne reprend aucun exemple lu dans un cours ou sur un site : une fois publié, il figure dans les listes des attaquants.

Il est en revanche **inutile de le changer tous les trois mois**. Les recommandations actuelles demandent de changer un mot de passe en cas de compromission, pas à date fixe.[^q7-nist] Le renouvellement imposé poussait surtout les gens à ajouter un chiffre à la fin.

## 7.3 Le MFA (authentification multi-facteurs)

Le MFA ajoute un second facteur : quelque chose que l'on **possède** (un téléphone, une clé physique) ou que l'on **est** (une empreinte), en plus de ce que l'on **connaît** (le mot de passe). Un mot de passe volé ne suffit alors plus. Toutes les méthodes ne se valent pas pour autant, et la différence se joue surtout face à un faux site :

| Méthode | Résiste à l'hameçonnage ? | Remarque |
|---|---|---|
| **Passkey (clé d'accès)** | Oui | Liée au vrai site : ne fonctionne pas sur une copie |
| **Clé physique** (YubiKey…) | Oui | La plus robuste ; en acheter deux |
| **Validation dans l'application** | En partie | Lire ce qu'on valide ; attention aux demandes répétées |
| **Code d'une application (TOTP)** | Non | Un faux site peut le relayer en direct |
| **SMS** | Non | Vulnérable aussi au SIM swap ; mieux que rien |

Parmi les **applications de codes**, Aegis et 2FAS sont open source, Ente Auth propose une sauvegarde chiffrée de bout en bout, et Proton Authenticator convient à un usage sur plusieurs plateformes. Google Authenticator reste utilisable. Authy est pratique, mais des numéros de téléphone d'utilisateurs ont été exposés en 2024.[^q7-authy]

**TOTP dans une app dédiée vs dans le gestionnaire** : la plupart des gestionnaires modernes (Bitwarden, 1Password, Proton Pass) intègrent un générateur TOTP. C'est pratique — tout est au même endroit, le remplissage est automatique. Le compromis : si le gestionnaire lui-même est compromis, l'attaquant obtient d'un coup le mot de passe ET le second facteur.

La règle de bon sens : pour les comptes vraiment critiques (email maître, gestionnaire lui-même), privilégier une application TOTP séparée ou une clé physique. Pour les comptes secondaires (réseaux sociaux, services en ligne courants), TOTP dans le gestionnaire est acceptable et souvent préférable au SMS. Pour la **banque** en France, l'authentification forte passe en pratique par l'application bancaire, Secure Key, ou la validation biométrique — le TOTP n'est généralement pas l'option proposée ; utiliser le moyen le plus robuste mis à disposition par l'établissement.

Les **passkeys**, ou clés d'accès, remplacent le mot de passe par une clé cryptographique conservée dans l'appareil et déverrouillée par la biométrie ou le code. Elles résistent à l'hameçonnage et au bourrage d'identifiants, parce qu'il n'y a plus rien à taper, donc plus rien à voler. Apple, Google et Microsoft les prennent en charge, comme de nombreux grands services. Quand on vous les propose, les activer, en vérifiant qu'elles sont synchronisées ou enregistrées sur deux appareils : une passkey unique sur un téléphone perdu vous mettrait dehors.

![Deux clés de sécurité YubiKey, l'une au format USB-A, l'autre USB-C](../../../../assets/cybersecurite-du-quotidien-cle-securite.webp)

*Deux clés de sécurité, USB-A et USB-C. La clé vérifie elle-même l'adresse du site. Photo : [Tony Webster, recadrée par SUM1](https://commons.wikimedia.org/w/index.php?curid=185826756), [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/deed.fr).*

Les **codes de récupération** : à chaque activation de MFA, le service fournit des codes de secours. Ces codes doivent être imprimés ou rangés dans un lieu sûr — PAS uniquement dans le téléphone (c'est le téléphone qu'on perd). Sans ces codes, perdre le téléphone revient à perdre l'accès aux comptes.

Il existe enfin une attaque qui ne demande aucune technique, la **fatigue MFA**. L'attaquant envoie des dizaines de demandes de validation, parfois en pleine nuit, jusqu'à ce que la victime accepte par épuisement. Ne JAMAIS valider une demande qu'on n'a pas déclenchée soi-même. Et si une demande inattendue arrive, elle signifie souvent que **le mot de passe est déjà connu** : il faut le changer.

## 7.4 Le SMS comme second facteur, et l'attaque SIM swap

Le **MFA par SMS** est mieux que rien mais il a une vulnérabilité majeure : le **SIM swap** (ou « port-out fraud »), qui consiste à faire transférer votre numéro sur la carte SIM de l'attaquant. Le mécanisme :

1. L'attaquant rassemble des informations personnelles sur la victime (fuites de données, réseaux sociaux, hameçonnage).
2. Il contacte l'opérateur en se faisant passer pour elle (« j'ai perdu ma carte SIM, j'aimerais la transférer sur une nouvelle SIM »), pirate son espace client, ou demande une portabilité du numéro vers un autre opérateur.
3. Avec les informations rassemblées (nom, date de naissance, adresse, parfois numéro d'abonné), il convainc le service client, ou un complice, de procéder au transfert.
4. Le téléphone de la victime perd son réseau (plus de signal, plus de SMS, plus d'appels). L'attaquant reçoit désormais TOUS les SMS — y compris les codes de connexion.
5. Il s'en sert pour réinitialiser les mots de passe et s'attaquer aux comptes, un par un.

L'**eSIM** ne change pas le problème : c'est le profil qui est transféré, parfois en quelques minutes. Les opérateurs ont renforcé leurs procédures, mais le risque reste réel, avec des pertes qui peuvent atteindre plusieurs dizaines de milliers d'euros.

![Une main tient une pile de cartes SIM de différents opérateurs](../../../../assets/cybersecurite-du-quotidien-cartes-sim.webp)

*Le numéro n'est pas dans la carte SIM : l'opérateur peut l'attribuer à une autre carte, et c'est ce que l'escroc obtient. Photo : [mroach](https://www.flickr.com/photos/73569497@N00/2836146903), [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0/deed.fr).*

**Signaux d'alerte** :

La perte de réseau est le signe le plus parlant, à condition de ne pas l'attribuer tout de suite à une panne. Regarder si un proche chez le même opérateur a du réseau suffit souvent à lever le doute :

- perte soudaine et inexpliquée du réseau (« Pas de service », « SOS uniquement ») ;
- SMS ou email de l'opérateur annonçant une nouvelle SIM, une eSIM ou une portabilité que vous n'avez pas demandée ;
- notifications de connexion que vous n'avez pas déclenchées ;
- opérations bancaires inconnues.

**Réaction immédiate** :

Chaque minute compte, et votre propre téléphone ne peut plus appeler :

1. Appeler l'opérateur **depuis un autre téléphone** pour bloquer la SIM frauduleuse et récupérer le numéro.
2. Prévenir la banque et faire vérifier les opérations récentes.
3. Changer les mots de passe critiques depuis un autre appareil.
4. Déposer plainte.

**Prévention** :

Aucune mesure ne supprime entièrement ce risque, qui dépend en partie de l'opérateur. On peut en revanche faire en sorte que le numéro, une fois volé, n'ouvre plus rien d'important :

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
