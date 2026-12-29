---
title: 'Chapitre 43 — Revente, don et réparation : effacer avant de céder'
source: Cyber/11 Concepts/Au quotidien/Cybersécurité du quotidien.md
note: Cybersécurité du quotidien
up:
- - Cybersécurité du quotidien
  - ../index.md
- - 'Partie VIII — Quand ça tourne mal : réagir et se reconstruire'
  - index.md
---

*Un appareil cédé sans précaution emporte des années de données personnelles. Ce chapitre traite la fin de vie numérique des appareils — un angle mort fréquent.*

## 43.1 Pourquoi c'est sérieux

Un téléphone, un ordinateur, ou un disque dur revendu sur Leboncoin ou Vinted contient potentiellement : photos, conversations, emails, mots de passe enregistrés, sessions ouvertes vers des comptes bancaires, documents administratifs, contacts. Sur un PC ancien, un formatage rapide n'y change rien : il efface l'index, pas les données, qui se récupèrent avec des outils gratuits.

Une étude de 2019 l'a mesuré sur **159 disques d'occasion** achetés sur eBay. Elle a retrouvé des données sur **42 %** d'entre eux, et des informations personnelles sur **15 %**. Tous les vendeurs affirmaient pourtant les avoir effacés.[^q43-ontrack]

Les appareils modernes suivent un autre principe, beaucoup plus efficace. Sur un appareil **chiffré**, effacer la clé suffit à rendre tout illisible, en quelques secondes. C'est ce que font les téléphones et les Mac récents. D'où l'intérêt de chiffrer **dès le premier jour**, et pas au moment de vendre.

![Intérieur d'un disque dur : plateaux et tête de lecture](../../../../assets/cybersecurite-du-quotidien-disque-dur-plateaux.webp)

*Dans un disque dur, les données restent sur les plateaux tant qu'elles ne sont pas réécrites. Photo : [Matthew Field](https://commons.wikimedia.org/wiki/File:Hard_disk_platters_and_head.jpg), [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.fr).*

## 43.2 Téléphone : la procédure correcte

L'ordre des étapes compte autant que les étapes elles-mêmes. Effacer un téléphone sans l'avoir détaché de son compte le rend inutilisable pour l'acheteur, et oublier l'application de codes peut vous fermer vos propres comptes. **Commencer donc par transférer l'application de codes MFA** sur le nouveau téléphone.

**iPhone**

1. Sauvegarder.
2. Dissocier l'Apple Watch si besoin.
3. Réglages > Général > Transférer ou réinitialiser l'iPhone > **Effacer contenu et réglages**. L'assistant déconnecte le compte Apple et désactive Localiser.
4. Vérifier l'écran « Bonjour » : pas de demande de l'ancien compte.
5. Retirer la SIM, supprimer l'eSIM.

**Android**

1. Sauvegarder.
2. **Supprimer le compte Google** : Paramètres > Mots de passe et comptes. Sinon, la protection après réinitialisation bloquera l'acheteur.
3. Paramètres > Système > Options de réinitialisation > **Effacer toutes les données**.
4. Retirer la SIM, l'eSIM et la **carte microSD**.

Les Android récents sont chiffrés par défaut. Sur un très vieux modèle, vérifier et activer le chiffrement **avant** la réinitialisation.

Une fois l'appareil effacé, le retirer aussi de la liste des appareils de son compte. Il continuerait sinon d'y apparaître, et l'on finirait par ne plus remarquer un vrai intrus dans la liste.

## 43.3 Ordinateur : la procédure correcte

**Windows** : la réinitialisation native de Windows (Paramètres > Système > Récupération > Réinitialiser ce PC) propose l'option **Supprimer tout**. Il faut ensuite modifier les paramètres et activer **Nettoyer les données**, qui écrase le contenu et rend la récupération beaucoup plus difficile.[^q43-win] Sur un **disque dur**, la commande `cipher /w:` écrase l'espace laissé libre par des fichiers déjà supprimés ; elle est peu utile sur un SSD.

**macOS** : Réglages Système > Général > Transférer ou réinitialiser > **Effacer contenu et réglages**.[^q43-mac] Sur les Mac Apple Silicon ou équipés d'une puce T2, l'opération est rapide et sûre : elle détruit la clé de chiffrement, et les données deviennent irrécupérables. Sur les Mac plus anciens, passer par l'Utilitaire de disque en mode récupération, puis réinstaller macOS.

**Pour un disque seul**, la bonne méthode dépend du support. C'est là que les vieux conseils induisent en erreur, car ce qui convient à un disque dur ne convient pas à un SSD :

| Support | Méthode |
|---|---|
| **Disque dur (HDD)** | Un écrasement complet suffit aujourd'hui ; DBAN convient |
| **SSD, NVMe** | Effacement sécurisé par l'outil du fabricant ou le BIOS. **Pas** DBAN ni d'écrasement : le SSD déplace les données ailleurs |
| **Disque chiffré** | Reformater et détruire la clé de récupération |
| **Disque en panne ou très sensible** | Destruction physique : percer les plateaux d'un HDD, broyer les **puces** d'un SSD |

On lit encore qu'il faut écraser un disque dur sept ou trente-cinq fois. Sur les disques actuels, un seul passage complet suffit. La référence en la matière est le guide NIST SP 800-88, révisé en 2025.[^q43-nist]

## 43.4 Le cas du SAV et de la réparation

Confier un téléphone, un ordinateur ou un disque à un réparateur, c'est donner accès à ses données à un inconnu, en général honnête, mais que l'on ne connaît pas.

Avant de l'envoyer : sauvegarder, et réinitialiser si la panne le permet, ce qui est souvent le cas pour un écran, une batterie ou un port. Sinon, activer le **mode réparation** (Pixel) ou le **mode maintenance** (Samsung Galaxy), qui laisse tester l'appareil sans montrer son contenu. Sur un ordinateur, un compte invité joue le même rôle. Retirer aussi la SIM et la carte mémoire, et se déconnecter des comptes sensibles.

Si le réparateur demande le mot de passe pour faire des tests, le remplacer par un mot de passe temporaire, et le changer ensuite.

Au retour, vérifier que rien n'a été ajouté (applications, profils de gestion, comptes liés), et refaire une réinitialisation en cas de doute.

## 43.5 Cartes SD, clés USB, NAS

**Cartes SD et clés USB** : un formatage rapide n'efface pas les données. Il faut écraser tout le support, par exemple avec la commande `dd if=/dev/zero` sous Linux ou macOS, en vérifiant **deux fois** le disque visé : elle ne demande pas de confirmation. Eraser et `sdelete` conviennent aux disques durs, moins aux mémoires flash. Une clé vaut quelques euros, et si elle a porté du sensible, le plus simple est de la détruire.

**NAS, anciens disques internes d'ordinateurs** : les retirer physiquement avant de céder un PC (ou les effacer rigoureusement comme indiqué plus haut). Une vente d'occasion d'un ordinateur avec disque non effacé est l'un des cas les plus fréquents de fuite de données personnelles.

**Imprimantes connectées et photocopieurs** : la mémoire interne peut contenir des copies des documents imprimés/scannés. Vérifier dans le manuel s'il existe une procédure de réinitialisation de la mémoire interne avant la cession.

On pense au téléphone et à l'ordinateur, et l'on oublie **le reste** : console de jeux, télévision connectée, liseuse, montre, assistant vocal. La **voiture** surtout, qui garde les contacts, les adresses et parfois la télécommande du garage. Se déconnecter et réinitialiser avant de la rendre ou de la vendre, y compris en fin de location.

Le **recyclage** obéit à la même règle. Un appareil jeté doit être effacé comme un appareil vendu, car on ne sait pas entre quelles mains il passera.

[^q43-ontrack]: Ontrack et Blancco, [42 % des disques d'occasion contiennent des données sensibles](https://www.ontrack.com/en-au/blog/42-drives-hold-sensitive-data), 2019.
[^q43-win]: Microsoft, [Réinitialiser votre PC](https://support.microsoft.com/fr-fr/windows/experience/backup-recovery/reset-your-pc).
[^q43-mac]: Apple, [Effacer le contenu de votre Mac](https://support.apple.com/fr-fr/102664).
[^q43-nist]: NIST, [SP 800-88 Rev. 2, Guidelines for Media Sanitization](https://csrc.nist.gov/pubs/sp/800/88/r2/final), septembre 2025.

---

<a id="chapitre-44"></a>
