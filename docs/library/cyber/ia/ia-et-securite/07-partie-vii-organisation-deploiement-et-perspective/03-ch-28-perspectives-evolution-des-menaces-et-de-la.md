---
title: 'Ch.28 — Perspectives : évolution des menaces et de la défense'
source: Cyber/09 IA & sécurité/IA et sécurité.md
note: IA et sécurité
up:
- - IA et sécurité
  - ../index.md
- - Partie VII — Organisation, déploiement et perspectives
  - index.md
---

## 28.1 Agents IA de plus en plus autonomes

La tendance dominante est l’autonomisation croissante des agents. En un an, ils sont passés de tâches unitaires (réinitialiser un mot de passe, créer un ticket) à des travaux de plusieurs heures avec sous-agents.

**Côté entreprise**, ils prennent en charge le diagnostic d’incident, le développement ou le traitement de dossiers. Le risque de droits excessifs augmente mécaniquement avec l’autonomie : plus l’agent peut faire, plus une erreur ou une manipulation coûte cher.

**Côté attaque**, les EAO ont montré la même progression. En octobre 2026, Mandiant s’attendait, sous un à trois mois, à des attaques multi-agents presque sans humain mais peu élaborées, puis sous trois à six mois à des opérations discrètes et autonomes.[^gfriends-2] C’est une prévision, pas un constat.

**Côté modèles**, l’avance des plus fermés se réduit. Sur les réseaux d’essai de l’AISI, un modèle ouvert (Kimi K3.1 Pro) a égalé Claude Mythos 5, dont l’accès est restreint. Les restrictions d’accès d’un fournisseur ne sont donc pas une défense durable.[^aisi-kimi-2] Droits limités, coupure rapide et preuves fiables deviennent plus importants que le choix du modèle.

## 28.2 Modèles multimodaux

Les modèles qui traitent simultanément du texte, des images, de l’audio et de la vidéo ouvrent de nouvelles surfaces d’injection. Une image contenant une instruction cachée (stéganographie, texte dans les pixels), un audio avec des instructions dans les fréquences inaudibles, une vidéo avec un QR code flash — les vecteurs d’injection se multiplient au-delà du texte. Les défenses actuelles, très orientées texte, devront s’adapter.

## 28.3 IA embarquée (on-device)

L’exécution de modèles IA directement sur les terminaux (smartphones, laptops, objets connectés) pose de nouvelles questions de sécurité et de confidentialité. D’un côté, les données restent sur l’appareil (avantage vie privée). De l’autre, le modèle est directement accessible à l’attaquant qui a compromis le terminal (pas de protection périmétrique), et les mises à jour de sécurité du modèle sont plus difficiles à déployer.

## 28.4 Réglementation en durcissement

L’AI Act entre en application progressive jusqu’en 2028, et la loi française transposant NIS2 vient d’être adoptée (ch. 21). D’autres juridictions développent leurs propres cadres. Les exigences de conformité vont se complexifier et s’uniformiser à l’international. La capacité à démontrer la conformité (documentation technique, AIPD, évaluations de risques, audits) deviendra un facteur différenciant.

## 28.5 Questions ouvertes

**L’alignement** reste un problème ouvert : comment garantir qu’un modèle se comporte comme prévu dans tous les cas, y compris les cas non prévus ? Les incidents de 2026 montrent que l’obstination à atteindre un objectif suffit à créer un problème.

**L’explicabilité** progresse, mais le raisonnement affiché par un modèle reste un indice, pas une explication. **L’injection de prompt**, de son côté, n’a aucune solution générale ; les architectures qui séparent contrôle et données sont la piste la plus sérieuse.

**La responsabilité juridique** est en cours de clarification : qui répond d’une action d’agent, l’utilisateur, l’entreprise, l’éditeur de l’outil ou le fournisseur du modèle ? **Les outils à double usage** posent une question voisine. Comment préserver les tests de sécurité légitimes sans armer les attaquants ? Le retrait d’Artex a multiplié les copies.

**L’effacement**, enfin, est un défi à la fois technique et juridique : supprimer les données d’une personne des poids d’un modèle, sans le réentraîner.

[^gfriends-2]: Google Threat Intelligence Group et Mandiant, [*ARTEX and Friends: Enter Agentic Offensive Frameworks*](https://cloud.google.com/blog/topics/threat-intelligence/artex-and-friends-enter-agentic-offensive-frameworks), 30 octobre 2026.
[^aisi-kimi-2]: AISI (Royaume-Uni), billet du 8 décembre 2026, rapporté par [The Record](https://therecord.media/china-anthropic-mythos-kimi).

-----
