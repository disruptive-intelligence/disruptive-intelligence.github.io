---
title: Chapitre 26 — La bataille des normes
source: IT/09 Technologies & prospective/Géopolitique du numérique et souveraineté.md
note: Géopolitique du numérique et souveraineté
up:
- - Géopolitique du numérique et souveraineté
  - ../index.md
- - Partie VI — Les normes et les traités
  - index.md
---

## 26.1 Qu'est-ce qu'une norme ?

Une **norme technique** est un document qui décrit comment faire une chose pour qu'elle fonctionne avec le reste. Grâce à elle, un téléphone acheté à Lyon marche à Séoul et une prise entre dans un mur. Presque toutes sont d'application volontaire. On les suit parce que s'en écarter revient à vendre un objet qui ne se branche nulle part.

Il en existe de deux sortes. Les normes **officielles** naissent dans des organismes où siègent des experts. Les normes **de fait** s'imposent par l'usage : le format d'un logiciel de traitement de texte, l'environnement de programmation de Nvidia. Les secondes sont souvent les plus puissantes, puisqu'un seul propriétaire les contrôle.

## 26.2 Où elles s'écrivent

| Organisme | Domaine | Qui y siège |
|---|---|---|
| **3GPP** | Téléphonie mobile : 4G, 5G, 6G | Entreprises (équipementiers, opérateurs) |
| **IETF** | Protocoles d'Internet | Ingénieurs à titre individuel ; « consensus approximatif et code qui marche » |
| **ISO** et **IEC** | Presque tout : qualité, sécurité, électrotechnique | Organismes nationaux, dont l'AFNOR |
| **UIT** | Télécommunications, fréquences radio | États membres de l'ONU |
| **IEEE** | Wi-Fi, Ethernet | Ingénieurs et entreprises |
| **CEN, CENELEC, ETSI** | Normes européennes | Organismes et entreprises d'Europe |

La colonne de droite explique les préférences. Un pays où les entreprises sont fortes aime l'IETF ou le 3GPP. Un pays où l'État est fort préfère l'UIT, où chaque gouvernement a une voix.

## 26.3 Pourquoi cela rapporte

Imaginons qu'une norme de téléphonie exige une méthode précise pour éviter les erreurs de transmission, et que cette méthode soit brevetée. Tout fabricant devra payer une licence à son inventeur. On parle de **brevet essentiel à une norme**. Le titulaire s'engage en général à l'accorder à des conditions « équitables, raisonnables et non discriminatoires » (*FRAND*), ce qui laisse place à des procès interminables.

Ce mécanisme a fait la fortune de Qualcomm et finance Nokia ou Ericsson. Il explique une situation étonnante : Huawei, exclue de nombreux réseaux occidentaux, touche des redevances sur des appareils vendus dans ces mêmes pays. En octobre 2026, elle a annoncé avec l'américain Qualcomm un accord pluriannuel de licences de brevets couvrant la 5G, l'IA et les réseaux, sous réserve du feu vert des autorités[^c26-next-qualcomm]. Les juristes des deux pays se combattent pendant que les comptables s'entendent.

Le second bénéfice tient à l'avance prise : celui qui écrit la norme a déjà le produit.

## 26.4 La stratégie chinoise

La Chine a compris ce levier tôt. Au début des années 2000, elle essaie d'imposer ses propres standards et échoue, faute d'adhésion. Elle change de méthode : envoyer des experts nombreux, bien préparés, patients, dans les organismes existants. La réflexion connue sous le nom de *China Standards 2035* en a fait une politique.

Une partie des critiques occidentales vise des votes coordonnés entre entreprises chinoises. Une autre, plus honnête, constate que les Occidentaux ont réduit leurs équipes de normalisation pour faire des économies. Une place laissée vide se remplit.

La prochaine échéance est la **6G**. Le 3GPP doit en écrire la première version entre mars 2027 et mars 2029[^c26-comsoc-6g], et la conférence mondiale qui attribue les fréquences se tient à Shanghai du 18 octobre au 12 novembre 2027[^c26-itu-wrc]. Le scénario redouté serait celui de deux variantes, une par bloc, qui fendraient le marché mondial. Pour l'instant, tout le monde travaille sur la même.

## 26.5 RISC-V : une norme ouverte qui embarrasse tout le monde

Un processeur comprend un **jeu d'instructions**, le vocabulaire des ordres qu'il sait exécuter. Les deux grands vocabulaires appartiennent à des entreprises : x86 à Intel et AMD, Arm à la société du même nom. **RISC-V** est un vocabulaire ouvert, né à l'université de Berkeley, que chacun peut employer sans payer.

Son organisation s'est installée en Suisse en 2020 pour se tenir à l'écart des tensions. La Chine y voit une voie hors d'atteinte des sanctions et l'inscrit dans ses priorités ; l'Europe finance des projets de supercalculateurs et d'automobile ; des élus américains voudraient en restreindre l'accès, sans avoir trouvé comment interdire un document public[^c26-cset-riscv]. RISC-V donne le vocabulaire, pas l'usine ni le talent. Il enlève un goulet sur les dix du chapitre 5.

## 26.6 Ce qu'une organisation peut en tirer

Deux habitudes coûtent peu. **Exiger des formats et des interfaces normalisés** dans ses achats : c'est la meilleure garantie de pouvoir partir. Et **participer**, même modestement, à une commission de l'AFNOR qui touche son métier. Hélianthe y envoie une ingénieure deux jours par an pour la norme de sécurité des pompes connectées ; elle y apprend, dix-huit mois avant ses concurrents, ce qui deviendra obligatoire.

> **À retenir.** Une norme crée un marché, des redevances et une avance. Les entreprises dominent le 3GPP et l'IETF, les États l'UIT. La Chine a gagné de l'influence par la présence. La 6G se joue entre 2027 et 2029. Pour un acheteur, la norme ouverte est la première assurance de réversibilité.

[^c26-next-qualcomm]: [Next, « Huawei et Qualcomm font affaire malgré les restrictions américaines », octobre 2026](https://next.ink/brief-article/huawei-et-qualcomm-font-affaire-malgre-les-restrictions-americaines/).
[^c26-comsoc-6g]: [IEEE ComSoc Technology Blog, calendrier de la Release 21 du 3GPP, 16 juin 2026](https://techblog.comsoc.org/2026/06/16/3gpp-approves-timelines-for-release-21-which-will-specify-6g-ran-and-5g-advanced/).
[^c26-itu-wrc]: [Union internationale des télécommunications, conférence mondiale des radiocommunications de 2027](https://www.itu.int/fr/mediacentre/Pages/PR-2025-12-01-WRC27-Shanghai.aspx).
[^c26-cset-riscv]: [CSET, université de Georgetown, « RISC-V: What it is and why it matters »](https://cset.georgetown.edu/article/risc-v-what-it-is-and-why-it-matters/).

---
