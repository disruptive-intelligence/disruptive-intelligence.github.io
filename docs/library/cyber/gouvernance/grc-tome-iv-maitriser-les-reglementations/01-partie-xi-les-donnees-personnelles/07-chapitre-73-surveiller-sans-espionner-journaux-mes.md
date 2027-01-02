---
title: 'Chapitre 73 — Surveiller sans espionner : journaux, messagerie, vidéos'
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome IV, Maîtriser les réglementations.md
note: GRC — Tome IV, Maîtriser les réglementations
up:
- - GRC — Tome IV, Maîtriser les réglementations
  - ../index.md
- - Partie XI — Les données personnelles
  - index.md
---

Un directeur demande à la RSSI de lui donner « tout ce qu'a fait Karim depuis janvier ». Techniquement, il faut dix minutes. Juridiquement, cette demande peut coûter un procès. Humainement, toute l'équipe l'apprendra.

## 73.1 Les trois conditions

L'employeur a le droit de contrôler l'activité. Ce pouvoir a des limites que la CNIL résume bien[^c73-controle]. Le dispositif doit être **proportionné** au but. Les représentants du personnel doivent être **consultés** quand ils existent. Les personnes doivent être **informées**, individuellement, avant la mise en place.

Une surveillance permanente d'une personne est en principe excessive. Un enregistreur de frappe ou des captures d'écran continues, même en télétravail, le sont presque toujours.

## 73.2 Les journaux techniques

La journalisation de sécurité est légitime, et souvent exigée. Elle doit rester fidèle à son but. Les journaux servent à détecter et à comprendre un incident. Les utiliser pour calculer le temps de présence d'un salarié change la finalité, et rend l'usage irrégulier.

On décide par écrit : ce que l'on enregistre, combien de temps, qui consulte, comment la consultation est elle-même tracée. La CNIL recommande en général une conservation de six mois à un an, avec des exceptions motivées[^c73-journaux]. Quand on ouvre une enquête sur une personne, on passe par une demande écrite, avec un motif, une période limitée, un accord de la direction juridique ou des ressources humaines, et deux personnes présentes.

La RSSI répond donc à son directeur : « Quel fait vous inquiète ? » S'il existe un soupçon précis, on lance la procédure sur ce fait. S'il n'y en a pas, il n'y a rien à extraire.

## 73.3 La messagerie et les fichiers

Les messages et dossiers professionnels sont présumés professionnels. L'employeur peut les consulter. Ceux que le salarié a clairement identifiés comme **personnels** sont protégés. On ne les ouvre pas hors de sa présence, sauf situation exceptionnelle ou décision d'un juge. Le nom du dossier compte : « Divers » n'est pas « Personnel ».

En cas d'absence prolongée, on ne demande pas le mot de passe. On paramètre une réponse automatique, on redirige vers un collègue, et l'on accède si nécessaire au seul message utile, en informant la personne. Au départ, elle doit pouvoir récupérer ses messages personnels avant la fermeture du compte.

## 73.4 Les caméras

Une caméra protège des biens et des personnes. Elle ne sert pas à mesurer le travail. On filme les entrées, les issues, une caisse ou une réserve. On ne filme pas un poste de travail en continu, ni les toilettes, ni les vestiaires, ni un local syndical. Les images se gardent un mois au plus, hors procédure. La durée ne se règle pas sur la taille du disque[^c73-video]. Dans un lieu ouvert au public, une autorisation préfectorale s'ajoute.

## 73.5 Ouvrir les flux chiffrés

Certains équipements déchiffrent le trafic web pour y chercher des menaces. L'entreprise voit alors potentiellement la banque ou le médecin de ses salariés. On exclut par principe ces catégories, on informe, on limite les administrateurs capables de lire le contenu et l'on en parle dans l'analyse d'impact. Un outil d'analyse du comportement des utilisateurs appelle les mêmes précautions, renforcées, puisqu'il note des personnes.

## 73.6 Et la preuve ?

Depuis un arrêt du 22 décembre 2023, la Cour de cassation admet qu'un juge civil examine une preuve obtenue de façon illicite ou déloyale. Il faut qu'elle soit indispensable et que l'atteinte reste proportionnée[^c73-preuve]. Certains y ont vu une permission. C'en est l'inverse : le juge pèse, et l'employeur reste exposé à une sanction de la CNIL. Une preuve recueillie proprement évite d'avoir à plaider ce débat.

## 73.7 La charte, seul moment où l'on s'explique

Une bonne charte informatique dit ce que l'on surveille et pourquoi, en français courant. Elle est présentée, pas seulement signée. Pour pouvoir sanctionner, l'employeur doit en général la rattacher au règlement intérieur, avec les formalités correspondantes. Le modèle de l'annexe H sert de départ.

Une phrase vaut mieux que dix articles : « Nous regardons les machines, pas les gens. Si nous devons un jour regarder ce qu'a fait une personne, il y aura un motif écrit, deux témoins, et elle le saura. » Encore faut-il que ce soit vrai.

[^c73-controle]: CNIL, [Travail, ressources humaines : le contrôle de l'activité des personnes employées](https://cnil.fr/fr/controle-de-lactivite-des-personnes-employees).
[^c73-journaux]: CNIL, [Recommandation relative aux mesures de journalisation](https://www.cnil.fr/fr/la-cnil-publie-une-recommandation-relative-aux-mesures-de-journalisation).
[^c73-video]: CNIL, [La vidéosurveillance – vidéoprotection au travail](https://cnil.fr/fr/la-videosurveillance-videoprotection-au-travail).
[^c73-preuve]: Cour de cassation, assemblée plénière, 22 décembre 2023, n° 20-20.648 ; commentaire du [Club des juristes](https://www.leclubdesjuristes.com/?p=4422).
