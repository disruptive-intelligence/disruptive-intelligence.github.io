---
title: Chapitre 25 — Edge et calcul distribué
source: IT/09 Technologies & prospective/Frontières technologiques (vol. 2).md
note: Frontières technologiques (vol. 2)
up:
- - Frontières technologiques (vol. 2)
  - ../index.md
- - Partie II — Le grand atlas
  - index.md
---

> **Ce que ce chapitre ajoute.** Le chapitre 24 traitait du transport de l'information. Celui-ci traite d'une décision d'architecture : **où placer le calcul**.
>
> **Deux entrées seulement**, dont la première est une entrée comparative qui absorbe trois termes du marché — et qui est le support du lab 5.

---

## ◆◆◆ Edge, on-device et embarqué

**Niveau** — doctrine et capacité · **Couche** — calculer, relier

**En une phrase.** Trois termes qui désignent le fait de traiter l'information près de sa source plutôt que dans une infrastructure distante — et qui ne sont pas interchangeables.

**Pourquoi cette entrée est comparative.** Parce que ces trois mots circulent comme des synonymes, qu'ils se recouvrent largement, et que **la frontière entre eux détermine des choix de conception très différents**. C'est le cas le plus net de l'atlas où la distinction vaut plus que la description.

**Où passent les frontières.**

**Edge** désigne une **position dans une architecture** : le traitement s'effectue à la périphérie du réseau, entre l'objet et le centre de données. Cela peut être une passerelle industrielle, une armoire en pied d'antenne, un serveur local. **Le critère est la position réseau**, pas la nature de la machine.

**On-device** désigne une **exécution sur l'appareil de l'utilisateur final** — téléphone, ordinateur, véhicule. Le critère est la propriété de la machine, et la conséquence est que **la donnée ne quitte pas l'appareil**, ce qui est un argument de confidentialité autant que de latence.

**Embarqué** désigne une **contrainte de ressources et souvent de temps réel** : calculateur intégré à un équipement, avec une enveloppe de mémoire, d'énergie et de dissipation figée à la conception, et parfois une exigence de déterminisme.

**Les recouvrements.** Un modèle exécuté sur un téléphone est à la fois *on-device* et *embarqué*. Un calculateur de véhicule est *embarqué* et peut être considéré comme *edge* dans une architecture de flotte. Un serveur en pied d'antenne est *edge* sans être ni l'un ni l'autre. **Aucun des trois n'implique les deux autres.**

**Les quatre motifs de rapprocher le calcul**, et ils n'ont pas les mêmes conséquences. La **latence** — la borne physique du chapitre 24 ne se négocie pas, seul le rapprochement la réduit. Le **coût par appel** — un traitement local ne se facture pas. La **confidentialité** — la donnée qui ne part pas ne peut pas être interceptée en transit. L'**indépendance** — fonctionner sans liaison.

**Où vous rencontrerez le terme.** Un téléphone qui transcrit votre voix en mode avion, une caméra qui compte les passants sans enregistrer leur visage, une borne d'usine et un calculateur de frein en sont quatre exemples très différents.

**Ce que ça permet.** On réagit sans attendre le réseau, on évite de transmettre des données sensibles, on réduit une facture d'usage et l'on continue à fonctionner sans liaison.

**Ce qui bloque.** **La mise à jour.** Un modèle distant se corrige en une opération ; un modèle déployé sur un million d'appareils se corrige au rythme du parc, avec des versions hétérogènes en service simultanément. **C'est la dette de maintenance que le cadrage « edge » masque systématiquement.**

**Les ressources** : mémoire disponible avant puissance de calcul, comme l'a établi la couche *calculer*. **L'énergie**, sur un appareil alimenté par batterie. Et **l'observabilité** : un traitement local est plus difficile à superviser et à diagnostiquer.

**Ce que cela implique.** Le placement du calcul est un **arbitrage à quatre variables** — latence, coût, confidentialité, maintenabilité — et non une tendance. Les architectures qui réussissent combinent les deux : traitement local pour la réaction, traitement distant pour l'apprentissage et la mise à jour.

**Sûreté et sécurité.** Un appareil posé dans la rue peut être ouvert, copié ou remplacé. Le traitement local protège donc mieux la donnée en transit et moins bien le modèle ou les clés stockées. Il faut prévoir un démarrage vérifié, un stockage chiffré et la possibilité de révoquer un appareil volé.

**De quoi ça dépend.** Ces approches dépendent de puces sobres, d'une mémoire suffisante, de modèles réduits, d'un mécanisme de mise à jour signé et d'un moyen de savoir quelle version tourne sur chaque appareil.

**Cent caméras.** Une caméra produit environ 5 mégabits par seconde, soit 54 gigaoctets par jour. Cent caméras en produisent 5,4 téraoctets. Envoyer tout cela vers un centre distant coûte cher et occupe le réseau en permanence. Si une petite puce repère sur place les trente secondes intéressantes, on transmet quelques centaines de mégaoctets. Le traitement local n'est pas ici une question de mode : il divise le volume par plus de dix mille.

**La mise à jour qui échoue chez 2 %.** On corrige un modèle distant une fois. Sur un million d'appareils, une mise à jour qui réussit à 98 % laisse 20 000 appareils dans un état incertain : éteints, pleins, hors réseau, bloqués au redémarrage. Il faut donc prévoir la coexistence de plusieurs versions, un retour en arrière automatique et un support client. Le calcul local est bon marché ; le parc ne l'est pas.

**À ne pas confondre avec.** Le **cloud**, qui est également un modèle de déploiement et non une technologie. Les deux sont complémentaires, et l'opposition entre eux est un artefact de vocabulaire.

**Où en est-on à la fin de 2026.** L'architecture mixte est devenue le choix par défaut des grands systèmes. Apple, par exemple, fait fonctionner ses modèles sur l'appareil et, pour les demandes plus lourdes, dans une infrastructure distante conçue pour ne pas conserver les données.[^f25-apple] Google publie de son côté des modèles ouverts assez petits pour un téléphone.

La frontière technique s'est donc déplacée. La question n'est plus « peut-on faire tourner un modèle localement ? », mais « l'utilisateur sait-il quand sa demande quitte l'appareil ? ». Un bon produit le montre. Un produit médiocre l'écrit dans ses conditions d'utilisation.

> ⏱ **État au 30/12/2026** — 🏭 déployé. Exécution locale courante sur les appareils récents, architecture mixte par défaut chez les grands éditeurs ; la transparence sur le lieu du traitement devient un critère de choix.
>
> 🔄 **À revoir si** un mécanisme de mise à jour de modèles sur parc dispersé devient assez fiable pour supprimer la contrainte de maintenance.

**Renvois** — Couche : calculer, relier · Courant : edge AI (ch. 32) · Convergences : intelligence distribuée (38), énergie et calcul (40) · **Support du lab 5.**

---

## ◆◆ Continuum cloud-edge

**Niveau** — doctrine · **Couche** — calculer, relier

**En une phrase.** Traiter l'ensemble des ressources de calcul — appareil, périphérie, centre de données — comme un continuum sur lequel on place dynamiquement les traitements.

**Où vous rencontrerez le terme.** Vous rencontrerez l'expression dans les programmes de recherche européens, les offres des hébergeurs et les projets de villes ou d'usines connectées.

**Ce que ça permet.** On adapte le lieu du calcul aux conditions du moment, on continue ailleurs lorsque la liaison se dégrade et l'on déplace les tâches non urgentes vers le moment ou l'endroit le moins cher.

**Ce qui bloque.** **L'hétérogénéité.** Les ressources diffèrent par leur architecture, leur mémoire, leur système ; un traitement portable sur tout le continuum suppose une abstraction coûteuse. **La supervision** d'un système dont les composants s'exécutent en des lieux variables. Et **la donnée** : déplacer un traitement suppose de déplacer ou de répliquer ce sur quoi il travaille, ce qui coûte souvent plus que le traitement lui-même.

**Ce que cela implique.** Le continuum est **une ambition d'architecture plus qu'une réalité déployée**. Les systèmes existants placent les traitements à la conception et non dynamiquement — et la question du déplacement de la donnée reste le principal obstacle.

**De quoi ça dépend.** Il dépend de logiciels empaquetés de façon identique partout, d'une identité commune aux machines, d'une supervision centralisée et de règles sur l'endroit où une donnée a le droit d'aller.

**Déplacer le cuisinier ou déplacer la cuisine.** Un traitement pèse souvent quelques centaines de mégaoctets. Les données sur lesquelles il travaille en pèsent mille fois plus. Il est donc raisonnable d'envoyer le programme vers les données, et rarement l'inverse. Un système qui déplace un calcul « là où c'est moins cher » sans compter ce transfert peut payer davantage qu'il n'économise.

**Un exemple qui fonctionne.** Une entreprise recalcule chaque nuit ses prévisions de stock. Le délai importe peu : elle peut attendre l'heure où l'électricité est abondante, ou choisir un site moins chargé. Une caisse de magasin, elle, doit répondre tout de suite et rester sur place. Le continuum utile commence par ce tri entre ce qui peut attendre et ce qui ne le peut pas.

**Où en est-on à la fin de 2026.** La contrainte électrique du chapitre 23 donne une raison nouvelle de rendre certains calculs mobiles. Des centres de données acceptent de réduire leur consommation à la demande du réseau en échange d'un raccordement plus rapide. Les entraînements d'IA, qui tolèrent une pause, s'y prêtent mieux que les services en direct. Les règles de localisation des données limitent toutefois ce que l'on peut déplacer d'un pays à l'autre.

> ⏱ **État au 30/12/2026** — 🔬 émergent. Orchestration entre périphérie et centre disponible, placement dynamique en fonction des conditions encore limité.
>
> 🔄 **À revoir si** un déplacement automatique de traitement en fonction des conditions réseau devient une pratique courante en production.

**Renvois** — Couche : calculer, relier.

[^f25-apple]: Callstack, [l'IA sur l'appareil après la conférence d'Apple de juin 2026](https://callstack.com/blog/on-device-ai-after-wwdc-2026-whats-new), juin 2026.

---
