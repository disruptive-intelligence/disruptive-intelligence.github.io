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

*Un appareil cédé sans précaution emporte des années de données personnelles.*

## 43.1 Pourquoi c'est sérieux

- Un téléphone, un ordinateur ou un disque revendu peut contenir photos, emails, mots de passe, sessions bancaires et documents.
- Un formatage rapide efface l'index, pas les données.
- Une étude de 2019 sur **159 disques d'occasion** achetés sur eBay a retrouvé des données sur **42 %** d'entre eux, et des informations personnelles sur **15 %**, alors que tous les vendeurs affirmaient les avoir effacés.[^q43-ontrack]

**Le principe moderne** : sur un appareil **chiffré**, effacer la clé suffit à rendre tout illisible, en quelques secondes. C'est ce que font les téléphones et les Mac récents. D'où l'intérêt de chiffrer **dès le premier jour**.

![Intérieur d'un disque dur : plateaux et tête de lecture](../../../../assets/cybersecurite-du-quotidien-disque-dur-plateaux.webp)

*Dans un disque dur, les données restent sur les plateaux tant qu'elles ne sont pas réécrites. Photo : [Matthew Field](https://commons.wikimedia.org/wiki/File:Hard_disk_platters_and_head.jpg), [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.fr).*

## 43.2 Téléphone : la procédure correcte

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

**Dans les deux cas** : retirer ensuite l'appareil de la liste de son compte, et transférer d'abord l'application de codes MFA.

## 43.3 Ordinateur : la procédure correcte

**Windows**

- Paramètres > Système > Récupération > Réinitialiser ce PC > **Supprimer tout**, puis modifier les paramètres et activer **Nettoyer les données**.[^q43-win]
- `cipher /w:` écrase l'espace libre d'un **disque dur** après suppression. Peu utile sur un SSD.

**macOS**

- Réglages Système > Général > Transférer ou réinitialiser > **Effacer contenu et réglages** (Mac Apple Silicon ou puce T2).[^q43-mac]
- Mac plus anciens : Utilitaire de disque en mode récupération, puis réinstallation.

**Disques seuls**

| Support | Méthode |
|---|---|
| **Disque dur (HDD)** | Un écrasement complet suffit aujourd'hui ; DBAN convient |
| **SSD, NVMe** | Effacement sécurisé par l'outil du fabricant ou le BIOS. **Pas** DBAN ni d'écrasement : le SSD déplace les données ailleurs |
| **Disque chiffré** | Reformater et détruire la clé de récupération |
| **Disque en panne ou très sensible** | Destruction physique : percer les plateaux d'un HDD, broyer les **puces** d'un SSD |

La référence en la matière est le guide NIST SP 800-88, révisé en 2025.[^q43-nist]

## 43.4 Le cas du SAV et de la réparation

- **Avant** :
    - sauvegarder ;
    - réinitialiser si la panne le permet (écran, batterie, port) ;
    - sinon : **mode réparation** (Pixel) ou **mode maintenance** (Samsung Galaxy), ou compte invité sur un ordinateur ;
    - se déconnecter des comptes sensibles, retirer SIM et carte mémoire.
- **Mot de passe demandé** : en mettre un temporaire, puis le changer au retour.
- **Au retour** : vérifier applications, profils et comptes ajoutés. En cas de doute, réinitialiser.

## 43.5 Cartes SD, clés USB, NAS

- **Cartes SD et clés USB** : le formatage rapide n'efface pas. Écraser tout le support (`dd if=/dev/zero` sous Linux ou macOS, en vérifiant **deux fois** le disque visé). Eraser et `sdelete` conviennent aux disques durs, moins aux mémoires flash. Une clé vaut quelques euros : si elle a porté du sensible, la détruire.
- **PC et NAS** : retirer ou effacer les disques avant de céder.
- **Imprimantes et photocopieurs** : chercher dans le manuel l'effacement de la mémoire interne.
- **Les oubliés** : console de jeux, télévision connectée, liseuse, montre, assistant vocal, **voiture** (contacts, adresses, télécommande de garage). Se déconnecter et réinitialiser.
- **Recyclage** : un appareil jeté doit être effacé comme un appareil vendu.

[^q43-ontrack]: Ontrack et Blancco, [42 % des disques d'occasion contiennent des données sensibles](https://www.ontrack.com/en-au/blog/42-drives-hold-sensitive-data), 2019.
[^q43-win]: Microsoft, [Réinitialiser votre PC](https://support.microsoft.com/fr-fr/windows/experience/backup-recovery/reset-your-pc).
[^q43-mac]: Apple, [Effacer le contenu de votre Mac](https://support.apple.com/fr-fr/102664).
[^q43-nist]: NIST, [SP 800-88 Rev. 2, Guidelines for Media Sanitization](https://csrc.nist.gov/pubs/sp/800/88/r2/final), septembre 2025.

---

<a id="chapitre-44"></a>
