---
title: Chapitre 23 — Mobile forensics
source: Cyber/04 Forensic/Investigation numérique (forensic).md
note: Investigation numérique (forensic)
up:
- - Investigation numérique (forensic)
  - ../index.md
- - Partie VI — Forensic spécialisé
  - index.md
---

Le smartphone est un terminal d'une richesse informationnelle exceptionnelle : appels, SMS, emails, localisation GPS continue, photos géolocalisées, applications de messagerie, historique de navigation, credentials stockés. Mais les protections modernes (chiffrement intégral, Secure Enclave/TEE, verrouillage biométrique) rendent l'acquisition complexe.[^nist-800-101]

**L'état du téléphone est le premier facteur.** Les clés de chiffrement ne deviennent disponibles qu'après le premier déverrouillage : un même appareil peut donc être presque muet ou très bavard.

| État | Signification | Ce qui est accessible |
|---|---|---|
| **BFU** (*Before First Unlock*) | Redémarré, jamais déverrouillé depuis | Très peu : la plupart des clés n'existent pas encore |
| **AFU** (*After First Unlock*) | Déverrouillé au moins une fois depuis le démarrage | Beaucoup plus, avec un outil spécialisé |
| **Déverrouillé, code connu** | Le cas normal en entreprise | L'extraction la plus complète |

**Le temps joue contre l'enquêteur.** Un iPhone sous iOS 18.1 ou plus redémarre seul après 72 heures sans déverrouillage, et repasse en BFU.[^fo-iosreboot] Sur Android, un redémarrage équivalent après trois jours est arrivé en 2025 par les services Google Play, selon l'appareil et le réglage.[^fo-androidreboot] En octobre 2026, la presse a décrit un outil commercial qui empêcherait ce redémarrage sur iPhone.[^fo-graykey] Rien n'est acquis : chaque mise à jour déplace la limite.

**Saisir un téléphone allumé :**

1. Ne pas l'éteindre, ne pas le laisser se décharger.
2. Couper les réseaux sans le verrouiller si possible (mode avion), et le placer dans une **pochette de Faraday** : un effacement à distance reste possible.
3. L'alimenter dans la pochette. Privé de réseau, il cherche une antenne et vide sa batterie.
4. Noter l'état exact, l'heure, la version du système, la SIM et l'IMEI.
5. L'amener au laboratoire **le jour même**.

![Téléphone allumé à moitié glissé dans une pochette noire souple](../../../../assets/investigation-numerique-forensic-pochette-faraday.webp)

*Une pochette de Faraday. Le téléphone reste allumé mais ne reçoit plus rien, donc plus d’ordre d’effacement. Image : MIC85, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:MissionDarkness_FaradayBag_phone.jpg), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.fr).*

**iOS.** Plusieurs niveaux d'extraction existent, du plus simple au plus complet. La **sauvegarde locale chiffrée** (Finder, iTunes, libimobiledevice) est accessible à tous. On choisit toujours « chiffrer », car elle contient alors plus de données, dont les mots de passe et Santé. L'**extraction complète du système de fichiers** demande un agent ou un exploit. L'exploit matériel `checkm8` ne concerne que les puces A5 à A11, jusqu'à l'iPhone X ; pour les modèles récents, tout dépend de la version exacte.

Deux sources complètent ces méthodes. L'**archive sysdiagnose**, produite par le téléphone lui-même, garde des journaux utiles pour chercher un logiciel espion. **iCloud** s'obtient avec les identifiants ou par réquisition ; si la protection avancée des données est active, Apple n'a pas les clés de la plupart des catégories.

> **Un message effacé peut survivre ailleurs.** En avril 2026, on a appris que le FBI avait récupéré des messages Signal supprimés dans la base des **notifications** d'un iPhone, qui en gardait le texte affiché. Apple a corrigé ce défaut peu après.[^fo-signal] La leçon vaut pour toute enquête : la base de l'application n'est qu'un endroit parmi d'autres.

**Android.** La diversité des modèles commande la méthode. Avec **ADB**, si le débogage est activé et l'ordinateur autorisé, on obtient une extraction logique, partielle. L'**extraction complète** passe par un exploit ou un accès propre au fabricant, selon la puce et le niveau de correctif.

Le **mode EDL** (Qualcomm), le **JTAG** et le **chip-off** restent utiles sur d'anciens appareils. Depuis la généralisation du chiffrement par fichier, dessouder la mémoire ne donne plus que des données chiffrées. La **sauvegarde Google** et les données du compte sont, à l'inverse, souvent plus riches que l'appareil.

![Main tenant un fer à souder au-dessus d’une petite puce fixée dans un étau de précision](../../../../assets/investigation-numerique-forensic-chip-off.webp)

*Travail sur la puce d’un appareil saisi, au laboratoire du service de sécurité diplomatique américain. Efficace autrefois, inutile seul face au chiffrement. Image : Diplomatic Security Service, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Computer_Investigations_and_Analysis_Division_%2839033998171%29.jpg), domaine public.*

**Outils :** Cellebrite et Magnet GrayKey (forces de l'ordre et laboratoires), Magnet AXIOM, Elcomsoft, **iLEAPP / ALEAPP** (open source, analyse des artefacts iOS et Android), **MVT** d'Amnesty International (recherche de logiciels espions).

**Artefacts clés.** Les **messageries** viennent en premier : WhatsApp (`msgstore.db`), Signal, Telegram (`cache4.db`) et SMS. L'**usage des applications** se lit dans `knowledgeC.db` puis **Biome** sur iOS, dans *Digital Wellbeing* sur Android. C'est là qu'on lit si l'écran était allumé à 23 h 12.

Les **lieux** se déduisent des photos (EXIF), des réseaux Wi-Fi connus et des historiques de localisation. Le nombre de satellites et la précision comptent, car une position peut être fausse de plusieurs centaines de mètres. Les **notifications**, les miniatures et la corbeille des photos, enfin, sont des copies que l'utilisateur oublie.

**Chercher un logiciel espion** sur l'iPhone d'un dirigeant : faire un `sysdiagnose` **avant** toute mise à jour ou redémarrage, puis une sauvegarde chiffrée, et analyser avec MVT. Le fichier `shutdown.log`, l'une des traces utiles, a été effacé à chaque redémarrage par les premières versions d'iOS 26, puis rétabli en 26.2.[^fo-shutdown] Une analyse négative ne prouve pas l'absence d'infection.

**En entreprise**, commencer par ce qui ne touche pas au téléphone : console de gestion (MDM), journaux Entra ID, passerelle de messagerie. Et vérifier à qui appartient l'appareil et ce que dit la charte (voir 2.8).

[^nist-800-101]: NIST, [SP 800-101 Rev. 1](https://csrc.nist.gov/pubs/sp/800/101/r1/final), *Guidelines on Mobile Device Forensics*, mai 2014.
[^fo-iosreboot]: Magnet Forensics, [iOS 18 inactivity reboot](https://www.magnetforensics.com/blog/understanding-the-security-impacts-of-ios-18s-inactivity-reboot/).
[^fo-androidreboot]: 9to5Google, [Android auto-restart](https://9to5google.com/2025/04/14/android-auto-restart-security/) ; Android Authority, [une option selon l'appareil](https://www.androidauthority.com/android-auto-reboot-optional-3545366).
[^fo-graykey]: Bruce Schneier, [Possible vulnerability in Apple's automatic reboot](https://www.schneier.com/blog/archives/2026/10/possible-vulnerability-in-apples-automatic-reboot.html), octobre 2026.
[^fo-signal]: 9to5Mac, [FBI used iPhone notification data](https://9to5mac.com/2026/04/09/fbi-used-iphone-notification-data-to-retrieve-deleted-signal-messages/) ; TechCrunch, [le correctif d'Apple](https://techcrunch.com/2026/04/22/apple-fixes-bug-that-cops-used-to-extract-deleted-chat-messages-from-iphones/), avril 2026.
[^fo-shutdown]: iVerify, [iOS 26.2 et shutdown.log](https://iverify.io/blog/with-ios-26.2-release-apple-reverses-course-on-shutdown.log).

---
