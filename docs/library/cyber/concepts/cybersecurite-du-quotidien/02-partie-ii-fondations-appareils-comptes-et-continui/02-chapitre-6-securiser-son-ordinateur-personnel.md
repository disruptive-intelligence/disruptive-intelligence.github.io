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

Un ordinateur personnel contient des années de documents, et surtout des dizaines de sessions déjà ouvertes. Ce chapitre commence par les réglages de base, que l'on fait une fois, puis décrit comment les logiciels malveillants arrivent réellement sur une machine.

## 6.1 Les fondations

Le **compte utilisateur** : utiliser un compte standard au quotidien, pas un compte administrateur. Un malware exécuté en admin a le contrôle total de la machine — il peut installer des logiciels, modifier la configuration, accéder à tous les fichiers. En compte standard, il reste dangereux, puisqu'il lit vos fichiers et vos sessions, mais il s'installe moins profondément. L'administrateur ne sert que pour les installations et les modifications système.

Les **mises à jour** : OS + navigateur + applications. Les mises à jour de l'OS seules ne suffisent pas — le navigateur est l'une des principales surfaces d'attaque (c'est par lui que passent les sites malveillants, les téléchargements, les extensions), et les applications tierces (lecteur PDF, suite bureautique, logiciel de visioconférence) ont aussi des vulnérabilités.

La question de la **fin de support** se pose aujourd'hui pour beaucoup de foyers. Windows 10 n'est plus maintenu depuis octobre 2025. Les correctifs prolongés pour les particuliers (ESU) courent jusqu'au **12 octobre 2027**, à condition de s'y inscrire.[^q6-esu] Ensuite, il faudra passer à Windows 11, changer de machine, ou installer une distribution Linux sur un PC encore bon. Ce délai sert à préparer la suite, pas à l'oublier.

La **protection locale** : Microsoft Defender, l'antivirus intégré à Windows, est suffisant pour un usage personnel — pas besoin d'acheter une suite de sécurité payante. Sur macOS, Gatekeeper (vérifie la signature des applications) et XProtect (qui détecte les logiciels malveillants connus) couvrent les bases. L'antivirus est un filet de sécurité, pas une protection absolue — il ne bloque pas tout et ne remplace pas les bons réflexes.

Le **chiffrement du disque** protège en cas de vol. Sans lui, il suffit de démarrer l'ordinateur sur une clé USB pour lire tous les fichiers, sans jamais connaître le mot de passe de session. Sur Windows Famille, l'option s'appelle **Chiffrement de l'appareil** (Paramètres > Confidentialité et sécurité), et elle est souvent déjà active.[^q6-enc] Sur Windows Pro, c'est BitLocker ; sur macOS, FileVault.

Une précaution va avec : **mettre la clé de récupération à l'abri**, sur papier ou dans le gestionnaire de mots de passe. Sans elle, une panne peut rendre le disque illisible pour vous aussi.

Le **verrouillage de session** se fait avec Win+L sur Windows, Ctrl+Cmd+Q sur macOS, à CHAQUE départ, même pour 2 minutes. Dans un café, une bibliothèque ou un bureau partagé, une session laissée ouverte donne accès à tout le reste, sans aucune compétence technique.

## 6.2 Les portes d'entrée des logiciels malveillants

Un ordinateur à jour ne s'infecte presque jamais tout seul. Il faut en général que quelqu'un télécharge, ouvre ou autorise quelque chose, et les attaquants soignent donc les occasions.

La première est ancienne et fonctionne toujours : les **cracks**, les logiciels piratés et les « versions gratuites » de logiciels payants. Le programme marche, ce qui rassure, et il installe en plus un voleur de mots de passe (*infostealer*). En quelques secondes, les mots de passe et les sessions du navigateur partent chez l'attaquant, sans que rien ne s'affiche.

La deuxième touche des personnes prudentes : les **fausses mises à jour et les faux logiciels** proposés par des publicités dans les moteurs de recherche. On cherche un lecteur vidéo bien connu, le premier résultat est une annonce, et la page est une copie parfaite. Il faut donc télécharger depuis le site de l'éditeur ou le magasin officiel, jamais depuis une annonce.

Les **macros Office** sont un vecteur classique. Ne JAMAIS « activer le contenu » d'un document reçu par email. Microsoft bloque désormais par défaut les macros des fichiers venus d'Internet, si bien qu'un message qui explique comment lever ce blocage est un piège.[^q6-macro]

Les **extensions de navigateur** peuvent souvent lire toutes les pages, y compris celles de la banque. Installer le minimum strict, vérifier les permissions, et supprimer celles qu'on n'utilise plus. Quant aux **clés USB trouvées**, elles sont traitées au Ch.12.

## 6.3 Le faux CAPTCHA qui vous fait exécuter la commande (ClickFix)

*La technique qui contourne l'antivirus en vous demandant de faire le travail vous-même.*

Les logiciels de protection surveillent les fichiers téléchargés. Les attaquants ont donc trouvé un détour simple : faire taper la commande par la victime elle-même. La mise en scène suit presque toujours les mêmes étapes :

1. Une page affiche « Prouvez que vous n'êtes pas un robot », une erreur ou une fausse mise à jour.
2. Le site copie en cachette une commande dans votre presse-papiers.
3. Il vous demande d'appuyer sur **Windows + R**, puis **Ctrl + V**, puis **Entrée** (sur Mac : ouvrir le Terminal et coller).
4. Vous venez de lancer vous-même le logiciel malveillant, le plus souvent un voleur de mots de passe et de sessions.[^q6-click]

Pris un par un, ces gestes n'ont rien d'inquiétant, et on les fait par habitude, comme on coche les images de feux rouges. C'est toute la force de la technique.

**La règle** : aucun vrai CAPTCHA, aucune vraie mise à jour ne demande de coller quoi que ce soit dans « Exécuter », un terminal ou PowerShell.

**Si c'est fait** : couper Internet, changer les mots de passe importants **depuis un autre appareil**, fermer toutes les sessions ouvertes, lancer une analyse complète, puis réinstaller le système en cas de doute (cf. Ch.41).

[^q6-esu]: Microsoft, [Windows 10 Consumer Extended Security Updates](https://support.microsoft.com/en-us/windows/windows-10-consumer-extended-security-updates-esu-program-33e17de9-36b3-43bb-874d-6c53d2e4bf42).
[^q6-enc]: Microsoft, [Chiffrement d'appareil dans Windows](https://support.microsoft.com/fr-fr/windows/chiffrement-d-appareil-dans-windows-cf7e2b6f-3e70-4882-9532-18633605b7df).
[^q6-macro]: Microsoft, [Macros from the internet are blocked by default in Office](https://learn.microsoft.com/en-us/microsoft-365-apps/security/internet-macros-blocked).
[^q6-click]: Malwarebytes, [Fake CAPTCHA websites hijack your clipboard](https://www.malwarebytes.com/blog/news/2025/03/fake-captcha-websites-hijack-your-clipboard-to-install-information-stealers), mars 2025.

---

<a id="chapitre-7"></a>
