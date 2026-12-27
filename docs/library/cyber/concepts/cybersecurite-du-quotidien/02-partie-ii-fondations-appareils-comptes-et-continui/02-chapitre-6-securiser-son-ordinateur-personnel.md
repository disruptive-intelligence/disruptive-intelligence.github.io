---
title: Chapitre 6 — Sécuriser son ordinateur personnel
source: Cyber/11 Concepts/Au quotidien/Cybersécurité du quotidien.md
note: Cybersécurité du quotidien
up:
- - Cybersécurité du quotidien
  - ../index.md
- - 'Partie II — Fondations : appareils, comptes et continuité'
  - index.md
---

## 6.1 Les fondations

- **Compte utilisateur** : un compte **standard** au quotidien, l'administrateur pour les installations.
    - En administrateur, un logiciel malveillant contrôle toute la machine.
    - En standard, il reste dangereux (il lit vos fichiers et vos sessions), mais il s'installe moins profondément.
- **Mises à jour** : le système, **et** le navigateur, **et** les applications (lecteur PDF, bureautique, visio).
- **Fin de support** :
    - Windows 10 n'est plus maintenu depuis octobre 2025. Les correctifs prolongés pour les particuliers (ESU) courent jusqu'au **12 octobre 2027**, à condition de s'y inscrire.[^q6-esu]
    - Ensuite : passer à Windows 11, changer de machine, ou installer une distribution Linux sur un PC encore bon.
- **Protection locale** :
    - Windows : l'antivirus intégré Microsoft Defender suffit pour un usage personnel.
    - macOS : Gatekeeper contrôle l'origine des applications, XProtect détecte les logiciels malveillants connus.
    - Un antivirus est un filet, pas une garantie.
- **Chiffrement du disque** : sans lui, il suffit d'un démarrage sur clé USB pour lire vos fichiers.
    - Windows Famille : **Chiffrement de l'appareil** (Paramètres > Confidentialité et sécurité), souvent déjà actif.[^q6-enc]
    - Windows Pro : BitLocker. macOS : FileVault.
    - **Mettre la clé de récupération à l'abri** (papier ou gestionnaire) : sans elle, une panne peut rendre le disque illisible pour vous aussi.
- **Verrouillage** : Win+L ou Ctrl+Cmd+Q à **chaque** départ, même pour 2 minutes.

## 6.2 Les portes d'entrée des logiciels malveillants

- **Cracks et « versions gratuites » de logiciels payants** : le programme fonctionne, et il installe en plus un voleur de mots de passe (*infostealer*).
- **Fausses mises à jour et faux logiciels** proposés par des publicités dans les moteurs de recherche. Télécharger depuis le site de l'éditeur ou le magasin officiel, jamais depuis une annonce.
- **Macros Office** : ne jamais « activer le contenu » d'un document reçu. Microsoft bloque désormais par défaut les macros des fichiers venus d'Internet : un message qui explique comment lever ce blocage est un piège.[^q6-macro]
- **Extensions de navigateur** : beaucoup peuvent lire toutes les pages, y compris la banque. En garder le minimum.
- **Clés USB trouvées** : cf. Ch.12.

## 6.3 Le faux CAPTCHA qui vous fait exécuter la commande (ClickFix)

*La technique qui contourne l'antivirus en vous demandant de faire le travail vous-même.*

1. Une page affiche « Prouvez que vous n'êtes pas un robot », une erreur ou une fausse mise à jour.
2. Le site copie en cachette une commande dans votre presse-papiers.
3. Il vous demande d'appuyer sur **Windows + R**, puis **Ctrl + V**, puis **Entrée** (sur Mac : ouvrir le Terminal et coller).
4. Vous venez de lancer vous-même le logiciel malveillant, le plus souvent un voleur de mots de passe et de sessions.[^q6-click]

**La règle** : aucun vrai CAPTCHA, aucune vraie mise à jour ne demande de coller quoi que ce soit dans « Exécuter », un terminal ou PowerShell.

**Si c'est fait** : couper Internet, changer les mots de passe importants **depuis un autre appareil**, fermer toutes les sessions ouvertes, lancer une analyse complète, puis réinstaller le système en cas de doute (cf. Ch.41).

[^q6-esu]: Microsoft, [Windows 10 Consumer Extended Security Updates](https://support.microsoft.com/en-us/windows/windows-10-consumer-extended-security-updates-esu-program-33e17de9-36b3-43bb-874d-6c53d2e4bf42).
[^q6-enc]: Microsoft, [Chiffrement d'appareil dans Windows](https://support.microsoft.com/fr-fr/windows/chiffrement-d-appareil-dans-windows-cf7e2b6f-3e70-4882-9532-18633605b7df).
[^q6-macro]: Microsoft, [Macros from the internet are blocked by default in Office](https://learn.microsoft.com/en-us/microsoft-365-apps/security/internet-macros-blocked).
[^q6-click]: Malwarebytes, [Fake CAPTCHA websites hijack your clipboard](https://www.malwarebytes.com/blog/news/2025/03/fake-captcha-websites-hijack-your-clipboard-to-install-information-stealers), mars 2025.

---

<a id="chapitre-7"></a>
