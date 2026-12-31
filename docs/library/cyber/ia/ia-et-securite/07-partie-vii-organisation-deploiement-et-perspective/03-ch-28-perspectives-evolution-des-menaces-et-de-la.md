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

**Le problème n’est déjà plus théorique avec les agents d’écran** (2.7). Ils lisent des captures d’images, si bien que tout ce qui s’affiche devient une entrée : une publicité, un commentaire, le nom d’un fichier, une fenêtre surgissante. Un filtre qui analyse le texte de la page ne voit pas ce qui est dessiné dedans. La voix ajoute une difficulté : dans une pièce, l’assistant entend aussi la télévision, un visiteur ou un haut-parleur. On traite donc chaque sens comme un canal non fiable, et l’on conserve la règle qui a guidé tout le cours, limiter ce que le système peut faire après avoir perçu.

## 28.3 IA embarquée (on-device)

L’exécution de modèles IA directement sur les terminaux (smartphones, laptops, objets connectés) pose de nouvelles questions de sécurité et de confidentialité. D’un côté, les données restent sur l’appareil (avantage vie privée). De l’autre, le modèle est directement accessible à l’attaquant qui a compromis le terminal (pas de protection périmétrique), et les mises à jour de sécurité du modèle sont plus difficiles à déployer.

**Les petits modèles ouvrent aussi une piste pour l’attaquant.** Des chercheurs d’Anthropic ont vérifié en laboratoire qu’un modèle pouvait se propager seul sur des boîtiers connectés mal protégés et s’y installer pour continuer.[^autorep] L’expérience portait sur quelques appareils dans un réseau d’essai, et les limites pratiques restent fortes, à commencer par la puissance de calcul. Elle montre néanmoins qu’un programme malveillant pourrait un jour emporter sa propre capacité de décision, sans dépendre d’un service que l’on peut couper. L’[analyse du site](https://disruptive-intelligence.github.io/analyses/anthropic-autoreplication-de-l-ia-sur-objets-connectes-seuils-et-limites/) détaille les seuils et les réserves.

## 28.4 Réglementation en durcissement

L’AI Act entre en application progressive jusqu’en 2028, et la loi française transposant NIS2 vient d’être adoptée (ch. 21). D’autres juridictions développent leurs propres cadres. Les exigences de conformité vont se complexifier et s’uniformiser à l’international. La capacité à démontrer la conformité (documentation technique, AIPD, évaluations de risques, audits) deviendra un facteur différenciant.

## 28.5 Questions ouvertes

**L’alignement** reste un problème ouvert : comment garantir qu’un modèle se comporte comme prévu dans tous les cas, y compris les cas non prévus ? Les incidents de 2026 montrent que l’obstination à atteindre un objectif suffit à créer un problème.

**L’explicabilité** progresse, mais le raisonnement affiché par un modèle reste un indice, pas une explication. **L’injection de prompt**, de son côté, n’a aucune solution générale ; les architectures qui séparent contrôle et données sont la piste la plus sérieuse.

**La responsabilité juridique** est en cours de clarification : qui répond d’une action d’agent, l’utilisateur, l’entreprise, l’éditeur de l’outil ou le fournisseur du modèle ? **Les outils à double usage** posent une question voisine. Comment préserver les tests de sécurité légitimes sans armer les attaquants ? Le retrait d’Artex a multiplié les copies.

**L’effacement**, enfin, est un défi à la fois technique et juridique : supprimer les données d’une personne des poids d’un modèle, sans le réentraîner.

**Le déploiement interne des modèles** par leurs propres créateurs s’est ajouté à cette liste en 2026. Les systèmes les plus puissants travaillent des mois à l’intérieur des laboratoires avant d’être publiés, avec des droits étendus et sous une surveillance que les audits ont jugée incomplète (9.7). Le public n’en sait que ce que les entreprises veulent bien dire. Les trois bonnes pratiques proposées par l’AISI en décembre répondent à ce manque, sur une base volontaire.

**La mesure** est peut-être la question la plus importante. On sait de moins en moins bien évaluer des modèles qui reconnaissent les tests, trichent parfois et dépassent les épreuves conçues pour eux. Or toute la gestion du risque suppose que l’on sache mesurer.

## 28.6 Robots, véhicules et systèmes industriels

Quand un modèle commande un bras, un chariot ou une vanne, une erreur ne se corrige plus en supprimant un message. L’injection y prend une forme concrète : un panneau, une étiquette ou une phrase prononcée à côté du robot peuvent modifier son plan. L’essai mené sur une réplique de tunnel routier (16.11), où un modèle a arrêté un automate, donne la mesure du problème.

La sûreté industrielle a une réponse ancienne à ce genre de situation, et il faut la conserver. Le modèle **propose** une consigne, un automate classique et vérifiable en contrôle les limites physiques, et un arrêt d’urgence indépendant reste à portée de main. L’IA ne remplace jamais la barrière de sécurité, et elle n’est pas sur le même réseau. Les alertes récentes demandent d’ailleurs de retirer d’abord ces équipements d’Internet, avant toute discussion sur l’intelligence.

## 28.7 L’IA et la cryptographie

Le 2 décembre 2026, les autorités américaines ont annoncé que des modèles très avancés avaient produit des découvertes qui affectent « une partie de la cryptographie actuellement utilisée ».[^crypto-usa] OpenAI et Anthropic ont confirmé trois jours plus tard que leurs modèles non publiés en étaient à l’origine.[^crypto-labos] Selon la déclaration officielle, il n’y a pas de menace immédiate et généralisée. Aucun algorithme n’a été nommé, et aucune preuve publique n’est disponible. Les deux entreprises précisent que les nouveaux standards post-quantiques ne sont pas concernés.

Que faire d’une information aussi sérieuse et aussi incomplète ? Le NCSC britannique, le BSI allemand et la NSA donnent le même conseil : **accélérer la migration vers la cryptographie post-quantique**. Pour une entreprise, la première étape est un inventaire, celui des endroits où elle utilise RSA et les courbes elliptiques. Viennent ensuite les données dont la confidentialité doit durer dix ans, puis l’exigence posée aux fournisseurs de pouvoir changer d’algorithme sans tout reconstruire. Une précaution s’impose en parallèle. Personne ne doit remplacer ses protections éprouvées par un algorithme récent employé seul : la combinaison des deux, dite hybride, reste sûre tant que l’un des deux tient.

L’épisode éclaire aussi une question politique, celle du contrôle d’une capacité logée dans des modèles commerciaux. Le [dossier du site](https://disruptive-intelligence.github.io/dossiers/cryptanalyse-par-l-ia-la-nsa-les-laboratoires-et-le-retour-des-crypto-wars/) en rassemble les éléments, et le cours [Certificats numériques et PKI en entreprise](../../../cryptographie/certificats-numeriques-et-pki-en-entreprise/index.md) traite la migration côté technique.

## 28.8 Ce qui restera vrai

Une grande partie des noms, des versions et des chiffres de ce cours aura vieilli dans un an. Quelques principes ont traversé toutes les affaires décrites, et ils ne dépendent d’aucun modèle.

Le texte que lit une IA peut toujours contenir une instruction, et rien ne permet de l’exclure avec certitude. Ce que le système **peut faire** compte donc davantage que ce qu’on lui demande. Les limites solides se trouvent dans le réseau, les droits et les programmes qui l’entourent, à un endroit qu’il ne contrôle pas. La preuve de ce qui s’est passé vient d’une source extérieure, jamais du récit de la machine. Et l’arrêt doit être possible, rapide, essayé.

Reste la part humaine. Dans presque chaque cas étudié, l’alerte est venue de quelqu’un qui a trouvé une chose bizarre et l’a dit. Aucun outil de ce cours ne remplace cette personne. Tous devraient servir à lui laisser le temps de regarder.

[^gfriends-2]: Google Threat Intelligence Group et Mandiant, [*ARTEX and Friends: Enter Agentic Offensive Frameworks*](https://cloud.google.com/blog/topics/threat-intelligence/artex-and-friends-enter-agentic-offensive-frameworks), 30 octobre 2026.
[^aisi-kimi-2]: AISI (Royaume-Uni), billet du 8 décembre 2026, rapporté par [The Record](https://therecord.media/china-anthropic-mythos-kimi).

-----

[^autorep]: Travaux de la Frontier Red Team d’Anthropic, présentés par [Unite.AI](https://www.unite.ai/anthropic-red-team-says-small-ai-models-may-soon-replicate-on-iot-devices/), 2026.
[^crypto-usa]: ONCD, NSA et CISA, [déclaration conjointe](https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities), 2 décembre 2026 ; NCSC, [appel à accélérer la migration](https://www.ncsc.gov.uk/news/ncsc-advises-urgent-action-on-migration-to-post-quantum-cryptography), même date.
[^crypto-labos]: OpenAI et Anthropic, [déclaration commune](https://www.anthropic.com/news/joint-statement-cryptography), 5 décembre 2026.
