---
title: Chapitre 8 — Contenu manipulé et IA générative
source: Cyber/01 CTI & renseignement/Influence & intelligence économique/Guerre informationnelle et opérations d'influence (L2I).md
note: Guerre informationnelle et opérations d'influence (L2I)
up:
- - Guerre informationnelle et opérations d'influence (L2I)
  - ../index.md
- - Partie II — Modes opératoires
  - index.md
---

## 8.1 Taxonomie du contenu manipulé

Le contenu manipulé recouvre trois catégories distinctes qui ne posent pas les mêmes problèmes de détection.

Le **contenu fabriqué** est créé de toutes pièces : reportages inventés, faux documents officiels, deepfakes, sites entiers. Deux familles de faux sites :

- **Clone** (*typosquatting*) : copie de la charte d'un vrai média sur une adresse voisine. C'est Doppelgänger, avec *Le Monde*, *Der Spiegel* ou *The Guardian*. L'article est **inventé**, la mise en page et les liens autour sont vrais.
- **Faux média local** : titre inventé mais plausible, rempli d'articles réécrits par IA pour noyer quelques faux. C'est CopyCop.

Le **contenu manipulé** est un contenu réel qui a été modifié : images retouchées, vidéos montées pour modifier le sens, citations tronquées ou sorties de leur contexte, données statistiques présentées avec des échelles trompeuses. Cette catégorie est plus difficile à détecter car elle s'appuie sur un substrat réel — la modification est souvent subtile et nécessite une comparaison avec l'original.

Le **contenu détourné** est un contenu authentique, non modifié, mais placé dans un contexte faux. Une photographie réelle d'un événement ancien présentée comme illustrant un événement récent, un document officiel réel cité dans un contexte qui en altère le sens, une statistique réelle interprétée de manière trompeuse. C'est la forme la plus difficile à qualifier car le contenu lui-même n'est pas faux — c'est l'usage qui est manipulateur.

## 8.2 Deepfakes vidéo : état de l'art fin 2026

Le seuil de crédibilité est franchi pour les formats courts, vus sur téléphone. Trois familles à distinguer :

- **Échange ou réanimation de visage** : on plaque un visage ou on fait parler une personne à partir d'une vraie vidéo. Reste la méthode la plus crédible pour imiter quelqu'un de connu.
- **Génération complète** à partir d'un texte, avec son synchronisé (modèles comme Veo, Sora ou Kling, et leurs équivalents ouverts). Reste reconnaissable sur la durée, les mains, les foules et la physique des objets.
- **Avatar parlant** : un présentateur fictif lit un script dans n'importe quelle langue. Peu coûteux, très utilisé pour de faux journaux télévisés.

Meta constate en 2026 que la vidéo générée sert désormais autant aux acteurs étatiques qu'aux prestataires, avec des personnages **cohérents d'une vidéo à l'autre**[^metah2-5].

Dans les opérations d'influence :

- **Mars 2022** : faux Volodymyr Zelensky appelant à déposer les armes. Grossier, démenti en quelques minutes, parce que l'Ukraine avait **prévenu à l'avance** qu'un tel faux viendrait.
- **Depuis 2023** : Storm-1516 mélange de vrais **acteurs payés** et des visages générés pour ses faux témoins.
- **2025-2026** : Matriochka reprend la voix et le logo de vrais médias pour leur faire dire autre chose. Pendant les municipales françaises, sept opérations ont usurpé notamment *20 Minutes*, BFM TV, RTL, *Le Monde* et Euronews[^muni-2].

> **Le plus courant n'est pas le deepfake de dirigeant**, mais la fausse vidéo de presse : images d'archives réelles, voix synthétique, habillage volé. On la démonte en cherchant l'original **chez le média**, pas en analysant les pixels.

La recherche de VIGINUM souligne une nuance importante : des contenus manipulés de faible sophistication (*cheapfakes* — montages simples, décontextualisation, légendes trompeuses) peuvent être aussi nuisibles que des deepfakes sophistiqués. Le coût de production d'un cheapfake est quasi nul, sa diffusion est identique, et son impact émotionnel peut être supérieur car il repose sur des images réelles (et donc plus crédibles) décontextualisées.

## 8.3 Deepfakes audio et voice cloning

Le clonage vocal est probablement la menace technique la plus sous-estimée. Quelques secondes d'échantillon suffisent pour produire une voix difficile à distinguer de l'originale. Les usages politiques sont documentés : faux appels de Joe Biden aux électeurs du New Hampshire (janvier 2024), faux enregistrement d'un chef de parti slovaque deux jours avant le scrutin (septembre 2023). Storm-1516 a diffusé en août 2024 un enregistrement audio présenté comme un appel entre Barack Obama et David Axelrod, incluant trois fichiers audio probablement générés artificiellement.

L'analyse spectrale permet de détecter certains artefacts de synthèse vocale, mais les détecteurs automatiques restent incertains — le rapport VIGINUM sur Storm-1516 illustre cette difficulté avec un cas où l'analyse humaine experte a identifié des artefacts spectraux confirmant la synthèse, mais le détecteur automatique donnait un résultat « incertain ».

Le deepfake audio est particulièrement dangereux dans les opérations d'influence car : la vérification est plus difficile qu'en vidéo (pas de repères visuels), la diffusion via des plateformes audio (podcasts, messages vocaux WhatsApp) est difficile à tracer, et l'impact émotionnel d'une « voix réelle » est supérieur à celui d'un texte.

## 8.4 Textes AI-generated : production de masse

Le réseau **CopyCop**, animé par John Mark Dougan, ancien policier américain installé à Moscou, est le cas le mieux décrit :

- Réécriture automatique d'articles de presse avec une consigne d'orientation, puis publication sur des centaines de faux sites locaux.
- Passage probable, en 2025, de services commerciaux à des modèles **ouverts et hébergés par l'opérateur** (variantes non censurées de Llama 3). Conséquence : plus aucun fournisseur ne peut bannir le compte[^copycop].
- Appui du Centre d'expertise géopolitique et du GRU selon Recorded Future et le Trésor américain. L'intéressé conteste. L'UE l'a sanctionné en décembre 2025.
- En France, plus de 100 domaines en `.fr` imitant la presse locale ont été enregistrés à partir de février 2025 ; l'Afnic en a suspendu la plupart, faute d'identité vérifiable du titulaire[^muni-2].

L'IA permet trois usages distincts en production textuelle : la **génération** de contenus originaux à partir de consignes (articles, commentaires, posts), la **traduction** idiomatique permettant de cibler des audiences multilingues avec un coût marginal quasi nul, et la **reformulation** permettant de produire des milliers de variantes d'un même message pour contourner la détection de duplications. La reformulation rend peu à peu obsolète la recherche de copier-coller. Il faut comparer le **sens** (plongements sémantiques), ce que fait l'outil D3lta de VIGINUM (Ch.14).

## 8.5 Images AI-generated

Les générateurs d'images IA sont utilisés à deux niveaux dans les opérations d'influence : la création de photos de profil pour les faux comptes (usage massif, documenté dans pratiquement toutes les opérations récentes) et la création de fausses scènes ou de faux documents (usage plus ciblé mais en croissance).

![Image générée par IA montrant les lettres Hollywood entourées de flammes](../../../../assets/guerre-informationnelle-et-operations-d-influence-l2i-faux-incendie-hollywood.webp)

*Une fausse image, générée par IA pendant les incendies de Los Angeles en janvier 2025. Les lettres n’ont jamais brûlé. Image : auteur inconnu, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:AI-generated_deepfake_hoax_image_of_the_Hollywood_sign_during_the_2025_California_wildfires.jpg), domaine public.*

La transition des GANs vers les modèles de diffusion (Midjourney, DALL-E, Stable Diffusion) a amélioré la qualité des images générées et réduit les artefacts caractéristiques qui facilitaient la détection. VIGINUM a développé en interne des capacités de détection d'images « probablement artificielles » mais insiste sur le fait que cette détection produit des signaux, pas des certitudes.

## 8.6 Détection : état des lieux et principes

**Ce que valent les outils, fin 2026 :**

**Détecteurs de texte** (GPTZero, Originality.ai, méthode Binoculars) :

- médiocres sur les textes courts, donc sur les réseaux sociaux ;
- trompés par une simple reformulation ;
- faux positifs plus fréquents sur les textes de personnes qui n'écrivent pas dans leur langue maternelle.

Ne jamais accuser quelqu'un sur cette seule base.

**Détecteurs d'images et de vidéo** : leur score dépend du modèle générateur et de la compression. Un classificateur entraîné sur les générateurs de 2024 peut rater ceux de 2026. L'analyse du niveau d'erreur (ELA) réagit à toute recompression : elle donne beaucoup de faux positifs sur des images déjà passées par un réseau social.

**Provenance et tatouage** répondent à la question inverse : non pas « est-ce faux ? » mais « d'où cela vient-il ? ».

- **C2PA / Content Credentials** : métadonnées signées qui décrivent l'origine et les modifications. Portées par Adobe, Microsoft, la BBC et des fabricants d'appareils. Limites : beaucoup de plateformes les effacent à l'envoi, et une capture d'écran les supprime.
- **Tatouage invisible** (SynthID chez Google) : inséré dans le contenu lui-même, il résiste mieux à la compression, mais seul son éditeur sait bien le lire.
- **Obligation légale** : le règlement européen sur l'IA impose un marquage lisible par une machine depuis le 2 août 2026, et depuis le 2 décembre 2026 pour les systèmes plus anciens[^aiact-2].

> **Lecture correcte.** Un marqueur présent est une information forte. Un marqueur **absent ne prouve rien** : un opérateur hostile utilise un modèle ouvert ou retire la marque.

**Principe fondamental.** La détection automatique est un signal exploratoire, jamais une preuve. La corroboration multi-méthode est obligatoire : un détecteur automatique produit une hypothèse qui doit être corroborée par l'analyse manuelle, la vérification contextuelle, l'analyse de la chaîne de diffusion et d'autres éléments convergents. Ce principe est un fil conducteur de l'ensemble du cours (voir aussi Ch.15 et le cours OSINT Mastery Ch.14).

[^metah2-5]: Meta, [Adversarial Threat Report, second semestre 2026](https://transparency.meta.com/sr/H2-2026-adversarial-threat-report/), août 2026.
[^muni-2]: VIGINUM et réseau de coordination et de protection des élections, [Ingérences numériques étrangères : élections municipales 2026](https://www.vie-publique.fr/files/rapport/pdf/303672.pdf), 11 juin 2026.
[^copycop]: Recorded Future (Insikt Group), [CopyCop Deepens Its Playbook with New Websites and Targets](https://www.recordedfuture.com/research/copycop-deepens-its-playbook-with-new-websites-and-targets), septembre 2025.
[^aiact-2]: [État des obligations du règlement sur l'IA après l'omnibus 2026/1744](https://www.actuia.com/en/news/ai-act-obligations-in-force-and-delays-under-omnibus-2026-1744/), ActuIA, 2026.

---
