---
title: Chapitre 13 — Antennes, onduleurs, autobus
source: IT/09 Technologies & prospective/Géopolitique du numérique et souveraineté.md
note: Géopolitique du numérique et souveraineté
up:
- - Géopolitique du numérique et souveraineté
  - ../index.md
- - Partie III — Les réseaux
  - index.md
---

l'équipement qui reste relié à son fabricant

## 13.1 Un objet vendu qui n'est jamais tout à fait parti

Autrefois, vendre une machine terminait la relation. Aujourd'hui, l'appareil garde un lien avec son constructeur : il envoie des mesures, reçoit des corrections, accepte parfois des ordres. Ce lien est utile, puisqu'il répare les failles. Il crée aussi une question nouvelle : **qui, à l'autre bout, peut appuyer sur un bouton ?**

## 13.2 Le précédent : la 5G et Huawei

La **5G** est la cinquième génération de téléphonie mobile. Son réseau a deux parties. Le **cœur** gère les abonnés et aiguille le trafic ; les **antennes** (le *réseau d'accès radio*) relient les téléphones. À partir de 2018, plusieurs gouvernements, entraînés par Washington, estiment qu'un équipementier soumis au droit chinois ne doit pas s'y trouver. L'argument repose sur une loi chinoise de 2017 qui oblige toute organisation à coopérer avec les services de renseignement. Huawei affirme n'avoir jamais reçu de telle demande et qu'elle la refuserait.

Aucune preuve publique de porte dérobée volontaire n'a emporté l'adhésion générale. Le débat porte sur un **risque de contrainte futur** et non sur une faute constatée. C'est une forme de raisonnement importante : en géopolitique, on évalue une *capacité* et un *cadre juridique*, parce que l'intention peut changer en une nuit.

L'Europe a répondu en ordre dispersé. La « boîte à outils 5G » de 2020 recommandait sans obliger. La Suède a interdit, la France a limité la durée des autorisations, l'Allemagne a fixé un retrait des composants critiques du cœur de réseau pour fin 2026 et une seconde étape pour fin 2029[^c13-tnw-huawei].

## 13.3 De la 5G à tout le reste

**Les onduleurs solaires.** Un panneau produit un courant continu, le réseau transporte un courant alternatif ; l'**onduleur** fait la conversion et se règle souvent à distance. Les fabricants chinois en fournissent environ 80 % dans le monde[^c13-euronews-inverters]. Commander simultanément l'arrêt de millions d'onduleurs pourrait déséquilibrer un réseau électrique. En avril 2026, la Commission a exclu des financements européens les projets solaires et de stockage utilisant des onduleurs de fournisseurs à haut risque[^c13-spg-inverters]. Elle n'en interdit pas la vente.

![Boîtier d'onduleur solaire ouvert laissant voir son circuit électronique](../../../../assets/geopolitique-du-numerique-et-souverainete-13-onduleur.webp){ width="620" }

*L'intérieur d'un onduleur solaire. Les modèles récents y ajoutent une carte de communication reliée au fabricant. Crédit : Russell Neches, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Sunny_Boy_3000.jpg), CC BY 2.0.*

**Les autobus.** Fin 2025, l'opérateur de transport d'Oslo teste un bus chinois Yutong dans une mine, à l'abri des ondes. Il constate que le fabricant y accède à distance pour les mises à jour et le diagnostic, ce qui permettrait en théorie d'immobiliser le véhicule. Aucun usage malveillant n'est relevé, et le constructeur conteste[^c13-securityaffairs-yutong]. Un opérateur danois qui exploite 262 bus de la même marque note que le risque concerne tous les véhicules connectés, chinois ou non. Il a raison sur la technique. La nationalité ajoute la question du cadre juridique.

**Les routeurs domestiques et les drones.** Les États-Unis ont fermé leur marché aux nouveaux modèles de routeurs grand public fabriqués à l'étranger, avec des exemptions ; le chinois TP-Link n'en a pas obtenu[^c13-ars-tplink].

## 13.4 Vers une règle européenne

La révision du règlement européen sur la cybersécurité, proposée en janvier 2026, permettrait de désigner des **pays préoccupants** et des **fournisseurs à haut risque**, puis d'imposer leur retrait de certains réseaux critiques, en 36 mois au plus pour les réseaux de communication à compter de la publication de la liste[^c13-cms-csa2]. L'Allemagne et l'Espagne ont résisté, pour garder la main et par crainte d'une riposte chinoise. Le texte est toujours en négociation au 1er janvier 2027.

## 13.5 Évaluer un équipement connecté sans se tromper de question

Devant un appareil relié à son fabricant, cinq questions valent mieux qu'un drapeau :

1. Peut-il fonctionner sans connexion ? Pendant combien de temps ?
2. Qui peut lui envoyer une mise à jour, et pouvons-nous la refuser ou la retarder ?
3. Par où passe le lien (notre réseau, une carte SIM intégrée que nous ne voyons pas) ?
4. Que se passerait-il si *tous* les exemplaires s'arrêtaient en même temps ?
5. À quelle loi obéit celui qui tient l'autre bout ?

La quatrième question est celle qu'on oublie. Une panne isolée gêne, une panne synchronisée fait tomber un réseau. Sur le toit de l'usine d'Hélianthe, les onduleurs fournissent 12 % du courant. Yann Kerbrat les déplace sur un réseau séparé et bloque l'accès permanent du fabricant. Cela lui prend deux jours.

> **À retenir.** Un objet connecté garde un lien avec son fabricant. On évalue une capacité d'action et un cadre juridique, et l'on distingue la panne d'un appareil de l'arrêt simultané de tous. L'Union a exclu les onduleurs à haut risque de ses financements et négocie une règle générale.

[^c13-tnw-huawei]: [The Next Web, sur la résistance allemande et espagnole à l'exclusion de Huawei, 2026](https://thenextweb.com/news/germany-spain-push-back-eu-huawei-ban).
[^c13-euronews-inverters]: [Euronews, sur les onduleurs à haut risque, 4 mai 2026](https://www.euronews.com/my-europe/2026/05/04/eu-moves-to-ban-high-risk-inverters-from-china-over-cybersecurity-threats).
[^c13-spg-inverters]: [S&P Global, sur l'exclusion des onduleurs des financements européens, 13 août 2026](https://www.spglobal.com/energy/en/news-research/latest-news/electric-power/081326-eu-pv-storage-inverter-funding-ban-could-reflect-shift-toward-clean-energy).
[^c13-securityaffairs-yutong]: [Euronews, sur les autobus Yutong en Norvège, 6 novembre 2025](https://www.euronews.com/2025/11/06/chinese-made-buses-can-be-halted-remotely-in-norway-spurring-increased-security).
[^c13-ars-tplink]: [Ars Technica, sur TP-Link et l'interdiction américaine des routeurs, octobre 2026](https://arstechnica.com/tech-policy/2026/10/florida-sues-tp-link-claiming-it-hides-router-security-risks-and-links-to-china/).
[^c13-cms-csa2]: [CMS, « The CSA2: digital sovereignty or protectionism? », 2026](https://cms.law/en/deu/legal-updates/the-csa2-digital-sovereignty-or-protectionism).

---
