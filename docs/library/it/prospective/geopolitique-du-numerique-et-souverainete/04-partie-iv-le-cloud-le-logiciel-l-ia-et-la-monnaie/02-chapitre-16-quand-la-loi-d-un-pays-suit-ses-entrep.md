---
title: Chapitre 16 — Quand la loi d'un pays suit ses entreprises
source: IT/09 Technologies & prospective/Géopolitique du numérique et souveraineté.md
note: Géopolitique du numérique et souveraineté
up:
- - Géopolitique du numérique et souveraineté
  - ../index.md
- - Partie IV — Le CLOUD, le logiciel, l'IA et la monnaie
  - index.md
---

## 16.1 Le principe

Une loi s'applique en principe sur un territoire. Le numérique a brouillé cette évidence : les données d'un Français peuvent être en Irlande, gérées par une société américaine. Plusieurs pays ont répondu en accrochant la loi **à l'entreprise** plutôt qu'au lieu. Une entreprise soumise au droit du pays A doit obéir à ses juges, où que soient ses serveurs.

On parle d'**extraterritorialité**. L'histoire d'Alstom et le rôle du dollar sont racontés dans le cours [Intelligence économique](../../../../cyber/cti/intelligence-economique/index.md) ; ici, on s'en tient aux données.

## 16.2 États-Unis : deux textes, deux logiques

On les mélange sans cesse. Ils n'ont ni le même but, ni les mêmes garanties.

![Grand centre de données dans une plaine désertique, devant des collines](../../../../assets/geopolitique-du-numerique-et-souverainete-16-utah.webp){ width="620" }

*Le centre de données de l'Agence nationale de sécurité américaine à Bluffdale, dans l'Utah. Crédit : Swilsonmc, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Utah_Data_Center_Panorama_%28cropped%29.jpg), CC BY-SA 3.0.*

Le ***CLOUD Act*** (2018) concerne les **enquêtes pénales**. Un juge américain peut ordonner à un fournisseur soumis au droit américain de remettre les données d'un suspect précis, même stockées à l'étranger. Il faut un mandat ou une ordonnance, et le fournisseur peut contester. Les entreprises publient le nombre de demandes reçues.

La **section 702 du FISA** (2008) concerne le **renseignement**. Elle permet de collecter les communications d'étrangers situés hors des États-Unis, avec l'aide des fournisseurs, dans le cadre de programmes approuvés une fois par an par une cour spécialisée. Il n'y a pas de mandat individuel pour chaque cible étrangère, et la personne ne l'apprend pas. Ce texte est temporaire. Il a expiré à l'été 2026, sans que la collecte s'arrête, puisque les autorisations déjà accordées par la cour couraient encore ; le 20 décembre, le Congrès a voté sa prolongation jusqu'en juin 2027[^c16-cyberscoop-702].

Pour une entreprise, la différence est pratique. Le premier texte vise une affaire, le second un thème de renseignement : la diplomatie, l'armement, une technologie.

## 16.3 Le fil fragile des transferts

Le RGPD interdit d'envoyer des données personnelles vers un pays qui ne les protège pas de façon équivalente. Deux accords avec les États-Unis ont été annulés par la Cour de justice de l'Union, en 2015 et en 2020, dans des affaires lancées par le juriste autrichien Max Schrems. Le troisième, le **cadre de protection des données UE–États-Unis** (*Data Privacy Framework*), date de 2023. Le Tribunal de l'Union l'a validé le 3 septembre 2025 ; un pourvoi est en cours devant la Cour de justice[^c16-dpf-appeal].

![Portrait de Max Schrems](../../../../assets/geopolitique-du-numerique-et-souverainete-16-schrems.webp){ width="620" }

*Max Schrems, dont les recours ont fait annuler deux accords de transfert de données. Crédit : Manfred Werner (Tsui), [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Max_Schrems_2016_b.jpg), CC BY-SA 3.0, recadrée.*

Si ce troisième accord tombait, l'envoi de données personnelles vers des fournisseurs américains redeviendrait du jour au lendemain une affaire de contrats et d'analyses au cas par cas. C'est un scénario à préparer, et il ne dépend d'aucun gouvernement européen.

## 16.4 Les États-Unis ne sont pas seuls

**La Chine** dispose de trois lois complémentaires. Celle de 2017 sur le renseignement oblige les organisations à coopérer. Celle sur la cybersécurité impose un contrôle des réseaux. Celle de 2021 sur la sécurité des données restreint la sortie des données « importantes » et interdit d'en remettre à une justice étrangère sans accord. Une entreprise internationale peut donc recevoir un ordre américain de transmettre et un ordre chinois de refuser.

**Le Canada** a fourni l'exemple le plus instructif, parce qu'il vise un Européen. En 2024, la police fédérale canadienne ordonne à OVHcloud de remettre les données liées à quatre adresses IP dont les serveurs se trouvent en France, au Royaume-Uni et en Australie. Elle passe par la filiale canadienne au lieu d'utiliser le traité d'entraide entre les deux pays. OVHcloud refuse : la loi française de 1968, dite **loi de blocage**, interdit de livrer certaines informations à une autorité étrangère hors des traités. En septembre 2025, la justice de l'Ontario confirme l'ordre ; à l'été 2026, des poursuites pénales sont engagées contre les deux sociétés du groupe, qui les contestent[^c16-register-ovh][^c16-ovh-charges].

La leçon est dérangeante pour les partisans d'une solution simple : **un fournisseur européen présent à l'étranger peut être saisi par un juge étranger.** C'est pourquoi le projet de loi européen sur le cloud exige, aux niveaux élevés, une séparation juridique et technique entre la maison mère et ses filiales hors d'Europe (chapitre 30).

**L'Union européenne**, enfin, fait de même. Son règlement sur les preuves électroniques, applicable depuis le 18 août 2026, permet à une autorité judiciaire d'un État membre de s'adresser directement à un fournisseur établi dans un autre, et il vise aussi les fournisseurs étrangers qui servent des Européens[^c16-orrick-evidence].

## 16.5 Ce qui protège vraiment

Face à une injonction étrangère, trois protections existent, de force inégale.

| Protection | Ce qu'elle vaut |
|---|---|
| **Une clause du contrat** | Oblige le fournisseur à prévenir et à contester. Ne l'autorise pas à désobéir à son juge |
| **Le chiffrement avec une clé que le fournisseur ne possède pas** | Il ne peut livrer que des données illisibles. Limite : si le service doit *traiter* les données, il lui faut la clé à un moment |
| **Un fournisseur hors de portée de la loi en question** | La plus solide, à condition de vérifier le capital, les filiales et les sous-traitants |

La deuxième ligne demande une précision. Chiffrer des sauvegardes avec ses propres clés est facile et efficace. Chiffrer une messagerie ou un assistant d'IA de manière que le fournisseur n'y ait jamais accès lui retire l'essentiel de ses fonctions. Le cours [Cryptographie appliquée et post-quantique](../../../../cyber/cryptographie/cryptographie-appliquee-et-post-quantique/index.md) explique la gestion des clés.

> **À retenir.** La loi suit désormais l'entreprise plus que le serveur. Le CLOUD Act vise des enquêtes précises, la section 702 le renseignement. L'affaire OVHcloud montre qu'une filiale à l'étranger suffit à créer un point d'appui. Le chiffrement avec sa propre clé reste la protection la plus accessible, quand l'usage le permet.

[^c16-cyberscoop-702]: [CyberScoop, sur la prolongation de la section 702 jusqu'en juin 2027](https://cyberscoop.com/fisa-section-702-temporary-six-month-reauthorization-june-2027/).
[^c16-dpf-appeal]: [Journal officiel de l'Union européenne, pourvoi C-703/25 P, Latombe contre Commission](https://eur-lex.europa.eu/eli/C/2025/6610/oj/eng).
[^c16-register-ovh]: [The Register, sur OVHcloud et la justice canadienne, 27 novembre 2025](https://www.theregister.com/2025/11/27/canada_court_ovh).
[^c16-ovh-charges]: [OVHcloud, communiqué sur les poursuites canadiennes, 31 juillet 2026](https://blog.ovhcloud.com/en/posts/ovhcloud-contests-canadian-production-order-charges/).
[^c16-orrick-evidence]: [Orrick, sur le règlement européen relatif aux preuves électroniques, août 2026](https://www.orrick.com/de-DE/Insights/2026/08/New-EU-Rules-on-Cross-Border-Access-to-Electronic-Evidence).

---
