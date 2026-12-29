---
title: 'Chapitre 5 — Sécuriser son téléphone : le maillon central'
source: Cyber/11 Concepts/Au quotidien/Cybersécurité du quotidien.md
note: Cybersécurité du quotidien
up:
- - Cybersécurité du quotidien
  - ../index.md
- - 'Partie II — Fondations : appareils, comptes et continuité'
  - index.md
---

Le téléphone est le point central de la vie numérique. Il contient l'email, la banque, le MFA, les messageries, les photos, la localisation. Le perdre sans préparation est l'un des pires scénarios du quotidien, et c'est donc le premier appareil à sécuriser. La bonne nouvelle est que les protections existent déjà toutes dans l'appareil : il suffit de les activer.

## 5.1 Verrouiller, chiffrer, mettre à jour

Tout repose sur le **code**. Six chiffres sont un minimum, et un code alphanumérique est encore meilleur : un code à 4 chiffres n'a que 10 000 combinaisons et se lit par-dessus l'épaule en deux secondes, un code à 6 chiffres en a 1 million. Ne jamais utiliser un code trivial (000000, 123456, date de naissance).

La **biométrie** (Face ID, Touch ID, empreinte digitale) est un complément, pas un remplacement. Le code reste le vrai verrou, car c'est lui qui déchiffre le téléphone au démarrage. Elle a en revanche un avantage que l'on oublie : elle évite de taper ce code en public, devant tout le monde.

Le **chiffrement** est activé par défaut sur iOS et sur les Android récents, mais il dépend du code : pas de code, pas de protection réelle. Quelqu'un qui récupère le téléphone pourrait alors lire son contenu.

Les **mises à jour** doivent être automatiques, parce que les correctifs de sécurité réparent des failles déjà exploitées. Un téléphone qui n'en reçoit plus (Android en fin de support, iPhone trop ancien) est à remplacer à moyen terme, même s'il fonctionne encore très bien. En attendant, on évite au moins d'y laisser la banque et l'email principal.

Dernier réglage, souvent négligé : l'**écran verrouillé**. Un code MFA, un message ou un SMS bancaire affiché en clair se lit sans déverrouiller le téléphone. Masquer l'aperçu des notifications pour les messageries, les SMS et la banque règle le problème en une minute.

## 5.2 Se préparer au vol

Le scénario à craindre n'est plus seulement la perte. Le voleur **observe le code** dans un bar ou dans le métro, arrache le téléphone, puis change les mots de passe dans les minutes qui suivent. Il ne cherche plus à revendre l'appareil, mais à vider les comptes. Apple et Google ont répondu par des protections qui exigent autre chose que le code.

Sur **iPhone**, il s'agit de la **Protection en cas de vol de l'appareil**. Loin des lieux familiers, les actions sensibles exigent Face ID ou Touch ID **sans repli sur le code**, et changer le mot de passe du compte Apple impose un **délai d'une heure**. Ce délai paraît long, mais c'est lui qui laisse le temps de réagir. La protection peut déjà être active : à vérifier dans Réglages > Face ID et code.[^q5-sdp]

Sur **Android (10 et plus)**, la **Protection contre le vol** verrouille automatiquement l'écran si le téléphone est arraché, ou s'il reste longtemps hors connexion. Elle permet aussi un **verrouillage à distance avec le seul numéro**, sur android.com/lock, sans avoir à retrouver son mot de passe Google dans la panique.[^q5-theft] À partir d'Android 15, le **contrôle d'identité** exige en plus la biométrie pour les réglages sensibles, hors des lieux de confiance.

Reste la **localisation et l'effacement à distance** : *Localiser* sur iPhone, *Localiser* (Find Hub, ex-« Find My Device ») sur Android.[^q5-hub] Ces services permettent de localiser le téléphone, de le verrouiller avec un message, et de l'effacer si nécessaire. Ils sont à activer MAINTENANT, pas le jour de la perte.

## 5.3 Applications et permissions

Chaque application demande des permissions : micro, caméra, localisation, contacts, photos, fichiers. Le réflexe est d'accorder uniquement ce qui est nécessaire à sa fonction. Une lampe torche n'a besoin d'accéder ni aux contacts ni au micro. Pour la localisation, préférer « Lorsque l'app est active » à « Toujours » ; pour les photos, une sélection plutôt que l'accès complet.

Ces choix se révisent de temps en temps, dans Réglages > Confidentialité et sécurité sur iOS, ou dans Paramètres > Sécurité et confidentialité > Gestionnaire d'autorisations sur Android. On y découvre presque toujours une application oubliée qui connaît encore notre position.

Une autorisation mérite une méfiance particulière sur Android : l'**Accessibilité**. Conçue pour les personnes en situation de handicap, elle permet de lire l'écran et de cliquer à votre place. C'est pour cette raison la préférée des chevaux de Troie bancaires, qui s'en servent pour valider des virements pendant que vous regardez ailleurs.

Les **magasins officiels** (App Store, Google Play) sont la seule source à utiliser. Ne jamais installer une application envoyée par SMS, téléchargée depuis un site ou dictée au téléphone. Des applications malveillantes passent parfois sur les magasins officiels, mais elles y sont nettement moins fréquentes et retirées plus rapidement.

Le root (Android) et le jailbreak (iOS) **désactivent les protections de sécurité** du système d'exploitation. Ne pas le faire sur un appareil du quotidien. L'argument « je veux personnaliser mon téléphone » ne vaut pas la perte du cloisonnement entre les applications et d'une partie des mises à jour.

## 5.4 Ce que votre téléphone sait de vous

Un téléphone partage beaucoup de choses sans que vous le réalisiez. Il ne s'agit pas forcément d'attaques : la plupart de ces collectes sont légales, et simplement mal connues.

L'**historique de localisation** montre vos déplacements sur des mois ou des années. Sur iPhone, il s'appelle « Lieux importants », il est chiffré et peut être désactivé. Chez Google, *Vos trajets* est désormais enregistré **sur l'appareil** et non plus dans le compte ; on peut l'effacer ou le couper.[^q5-tl] Quelqu'un qui tient votre téléphone déverrouillé peut donc savoir où vous dormez, où vous travaillez et chez qui vous allez.

Les **permissions abusives** alimentent un vrai marché. Un jeu gratuit qui demande l'accès aux contacts et au micro pour « améliorer l'expérience » collecte des données qu'il pourra revendre. Quand une application est gratuite et réclame beaucoup, il est utile de se demander ce qu'elle vend.

Le **pistage publicitaire** repose sur un identifiant unique, qui relie votre activité entre les applications. Il se coupe facilement : sur iOS, Réglages > Confidentialité et sécurité > Suivi, puis refuser les demandes ; sur Android, Paramètres > Google > Annonces, puis supprimer l'identifiant publicitaire.

Le **presse-papiers**, enfin, est partagé entre les applications. Un mot de passe copié peut être lu par une autre application pendant quelques instants. iOS demande une autorisation depuis la version 16. Le plus simple reste de laisser le gestionnaire remplir le mot de passe lui-même : rien n'est copié, donc rien n'est lu.

[^q5-sdp]: Apple, [À propos de la protection en cas de vol de l'appareil](https://support.apple.com/fr-fr/120340).
[^q5-theft]: Google, [Protéger ses données personnelles contre le vol](https://support.google.com/android/answer/15146908?hl=fr).
[^q5-hub]: Google, [Localiser, sécuriser ou effacer un appareil perdu](https://support.google.com/android/answer/6160491?hl=fr).
[^q5-tl]: Google, [Gérer vos trajets Google Maps](https://support.google.com/accounts/answer/3118687?hl=fr).

---

<a id="chapitre-6"></a>
