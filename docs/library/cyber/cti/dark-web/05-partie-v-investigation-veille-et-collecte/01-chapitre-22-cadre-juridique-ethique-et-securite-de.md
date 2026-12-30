---
title: Chapitre 22 — Cadre juridique, éthique et sécurité de l'analyste
source: Cyber/01 CTI & renseignement/Menace cyber/Dark Web.md
note: Dark Web
up:
- - Dark Web
  - ../index.md
- - Partie V — Investigation, veille et collecte
  - index.md
---

Avant tout outil technique, l'analyste dark web doit maîtriser le cadre légal qui encadre son activité. Consulter un forum cybercriminel n'est pas illégal en soi — mais plusieurs gestes courants de l'investigation le sont, y compris de bonne foi. Ce chapitre décrit des **risques**, il ne remplace pas l'avis d'un juriste.

## 22.1 Le cadre français

**Code pénal articles 323-1 à 323-8**. Atteinte aux STAD (systèmes de traitement automatisé de données). Incrimine :

- **323-1** : l'accès ou le maintien frauduleux dans un STAD (maximum 3 ans d'emprisonnement et 100 000 € d'amende ; 5 ans et 150 000 € si des données sont supprimées ou modifiées). **Entrer dans un compte avec un identifiant trouvé dans un log en relève**, même « pour vérifier ».
- **323-2** : l'entrave au fonctionnement d'un STAD (5 ans, 150 000 €).
- **323-3** : introduire, **extraire, détenir, reproduire, transmettre**, supprimer ou modifier frauduleusement des données (5 ans, 150 000 €). **C'est l'article clé pour l'analyste** : garder ou faire circuler une base volée peut y tomber.
- Ces peines montent à **7 ans et 300 000 €** quand sont visées des données personnelles traitées par l'État[^cp-323].
- **323-3-1** : la détention et la diffusion d'outils conçus pour commettre ces infractions, **sans motif légitime**. La recherche et la sécurité informatique sont citées comme motifs légitimes : encore faut-il pouvoir le démontrer (mission écrite, périmètre, journal).
- **323-3-2** : administrer une plateforme en ligne qui facilite sciemment des transactions illicites. Il vise les opérateurs de marchés.

**D'autres textes complètent ce socle.** Le **recel** (321-1) consiste à détenir ou utiliser le produit d'un délit en connaissance de cause. En février 2026, la Cour de cassation l'a admis pour une **information** détournée et utilisée[^recel-info]. La **collecte déloyale** (226-18) vise celui qui recueille des données personnelles par un moyen frauduleux, déloyal ou illicite (5 ans, 300 000 €). L'**usurpation d'identité** (226-4-1) fixe enfin la limite des profils d'enquête : un personnage inventé, oui ; l'identité ou la photo d'une **personne réelle**, non.

**Loi du 24 juillet 2015 sur le renseignement** et articles associés dans le Code de la sécurité intérieure : cadre des activités de renseignement encadrées par l'État. L'analyste privé n'opère pas sous ce régime, mais les agences partenaires (DGSI, DGSE) peuvent.

**Loi Informatique et Libertés + RGPD**. La collecte et le traitement de données personnelles exposées (même exposées par un attaquant) restent soumis aux régimes de protection. Un analyste qui capture un dump contenant des données personnelles doit gérer ce stock selon les règles applicables — base légale de traitement, minimisation, sécurisation, suppression post-exploitation.

**Signaler : qui est obligé ?** L'article 40 du code de procédure pénale impose aux **fonctionnaires, officiers publics et autorités constituées** d'aviser le procureur d'un crime ou d'un délit appris dans l'exercice de leurs fonctions. Le statut d'OIV d'une entreprise ne crée **pas** cette obligation pour ses salariés. En revanche, l'article 434-1 du code pénal concerne **tout le monde** : il punit le fait de taire un **crime** que l'on pourrait encore empêcher ou limiter. Les contenus illicites en ligne se signalent à PHAROS (internet-signalement.gouv.fr).

**Cadre ANSSI / OIV**. Les OIV ont obligation de notification d'incidents significatifs à l'ANSSI. Les prestataires PASSI/PDIS/PRIS opèrent sous qualification.

## 22.2 Le cadre européen

**Directive NIS 2 (UE 2022/2555)**. En France, la loi « Résilience » du 23 décembre 2026 la transpose ; ses décrets fixeront le détail. Vérifier l'état en vigueur avant de citer une obligation. Obligations de cybersécurité et notification pour les entités essentielles et importantes dans 18 secteurs. Les analystes opérant pour ces entités ont un rôle dans la posture de notification.

**RGPD**. Régit les données personnelles. Les dumps contenant données personnelles doivent être traités avec base légale (intérêt légitime de l'investigation, mission de service public, etc.), minimisation, sécurité.

**Convention de Budapest sur la cybercriminalité (2001) et ses protocoles additionnels**. Cadre de coopération internationale en matière cybercriminalité. Protocole additionnel de mai 2022 facilite l'accès transfrontière à la preuve électronique.

**EU Cyber Solidarity Act (2024)**. Crée un réseau européen de SOC et un mécanisme de réponse d'urgence pour incidents cyber transfrontaliers.

**EU Cyber Sanctions Regime**. Sanctions ciblées (gel des avoirs, interdiction de mise à disposition de fonds), prolongées régulièrement. Payer une entité listée est une infraction.

## 22.3 Les zones grises

Plusieurs activités sont **dans la zone grise** — défendables ou risquées selon le contexte. La question à se poser : *est-ce que j'observe, ou est-ce que je participe ?*

**Consulter des forums criminels**. Légal en tant que tel, avec une **exception absolue** : les contenus pédocriminels, dont la seule consultation habituelle ou payante est punie.

**Créer un compte sur un forum criminel**. Un compte de **lecture**, au nom inventé, est défendable. Trois limites :

- ne pas contourner un contrôle d'accès (faux parrainage, identifiants d'autrui) : le maintien frauduleux n'est pas loin ;
- ne pas poster pour gagner en crédibilité : partager un fichier ou un conseil peut devenir une aide à l'infraction ;
- ne pas payer de droit d'entrée : l'argent finance la plateforme.

**Télécharger des échantillons**. Zone sensible : détention de données extraites frauduleusement (323-3), recel, RGPD. Le cas le plus sûr est celui du **propriétaire des données**, ou de son prestataire mandaté par écrit, qui récupère le strict nécessaire. Pour le malware, le motif légitime de l'article 323-3-1 s'apprécie au vu de la mission et des mesures de sécurité.

**Télécharger des données volées**. À éviter. Aucune « exception recherche » générale ne couvre le téléchargement d'une base volée. Et les données d'un **tiers** (une autre victime du même groupe) ne vous regardent pas : prévenir le CERT-FR ou la victime, sans récupérer ses fichiers.

**Télécharger du CSAM**. **Interdit absolument**. Même dans un cadre d'investigation, la détention est criminelle. Les investigations CSAM relèvent des autorités judiciaires avec cadre spécifique (articles 227-23 et suivants du code pénal). En cas de rencontre fortuite : fermer, noter l'heure et l'adresse, **ne faire aucune capture**, signaler à PHAROS, prévenir son responsable.

**Payer pour obtenir de l'information ou des données**. À exclure pour un acteur privé : recel, financement d'une infraction, sanctions possibles si le vendeur est listé. Une autorisation interne n'y change rien.

**Contacter un vendeur en se faisant passer pour acheteur**. À laisser aux enquêteurs. L'**enquête sous pseudonyme** (article 230-46 du code de procédure pénale) est réservée à des policiers et gendarmes habilités ; certains actes, comme l'acquisition d'un contenu illicite, exigent l'autorisation d'un magistrat, et les actes ne peuvent pas **inciter** à commettre une infraction[^pseudonyme]. Aucun texte équivalent ne protège un analyste privé.

**Infiltrer un groupe comme membre actif**. Réservé aux forces de l'ordre, sous contrôle judiciaire.

**« La DGSI est d'accord »**. L'échange avec un service aide à coordonner, mais une approbation orale n'est **pas une immunité**. Si un acte réservé est nécessaire, c'est le service qui l'accomplit.

| Geste | Analyste privé | Enquêteur habilité |
|---|---|---|
| Lire un espace accessible | Oui | Oui |
| Capturer une annonce | Oui, au strict nécessaire | Oui |
| Récupérer les fichiers de son client | Oui, avec mandat écrit | Oui |
| Récupérer les fichiers d'un tiers | Non | Dans le cadre de l'enquête |
| Discuter avec le vendeur | Non | Oui, sans provocation |
| Acheter un échantillon | Non | Avec autorisation d'un magistrat |
| Tester un identifiant volé | Non, hors client et accord écrit | Selon la procédure |

## 22.4 L'éthique professionnelle

Au-delà de la légalité stricte, plusieurs principes éthiques s'appliquent.

**Minimisation**. Collecter le minimum nécessaire à la mission. Ne pas stocker plus que ce qu'on exploite. Supprimer après exploitation.

**Non-prolifération**. Ne pas rediffuser les données collectées au-delà du cercle justifié. Un dump contenant des données personnelles ne se partage pas lightly, même entre analystes.

**Non-exploitation abusive**. Les données volées peuvent contenir des informations sensibles (vie privée, communications intimes, données médicales). L'analyste ne les exploite qu'au strict nécessaire à la mission, pas par curiosité.

**Transparence hiérarchique**. Les choix d'investigation sensibles (création de compte, téléchargement, partage) sont documentés et autorisés par la hiérarchie.

**Respect des victimes**. Les victimes de breach sont des personnes. Contact avec elles doit respecter leur dignité — ni sensationnaliser, ni exploiter leur détresse.

**Coopération avec autorités**. Si l'investigation révèle des infractions graves (trafic humain, CSAM, terrorisme), signalement aux autorités compétentes, obligatoire dans les cas vus au §22.1. Le secret professionnel n'est pas absolu.

## 22.5 La sécurité personnelle de l'analyste

L'investigation dark web expose à plusieurs risques **personnels**.

**Risque technique**. Compromission du poste d'investigation via malware piégé. Les fichiers téléchargés, les liens cliqués, les sites visités peuvent contenir des exploits ciblant les analystes. Mesures : machine dédiée, VM jetables (Whonix + VM d'exécution), pas de comptes personnels sur la machine.

**Risque d'identification par les cibles**. Les acteurs malveillants font de la contre-surveillance. Un analyste qui utilise ses accès personnels, qui lit systématiquement les posts d'un vendeur spécifique, qui pose des questions révélatrices — peut être identifié comme investigateur. Conséquences : ciblage du compte d'investigation, tentative d'identification réelle (dox), voire menaces physiques dans les cas extrêmes.

**Risque juridique transfrontalier**. Un analyste français qui interagit avec un vendeur russe via un forum hébergé aux Pays-Bas peut techniquement tomber sous multiple juridictions. En pratique, si l'activité est légale en France et dans le cadre d'une mission professionnelle, le risque est faible, mais pas nul.

**Risque de manipulation psychologique**. L'immersion dans l'écosystème dark web expose à des contenus difficiles (violences, CSAM accidentellement croisé, narratifs extrêmes). L'analyste doit être soutenu par son organisation — debriefing psychologique, rotation des missions, limitation de l'exposition aux contenus traumatisants.

**Risque de compromission éthique**. Dérive possible — un analyste exposé longtemps à l'écosystème peut développer de l'empathie pour les cibles, se laisser tenter par des relations personnelles avec des sources, perdre la distance professionnelle. Supervision hiérarchique et rotation atténuent.

## 22.6 Fil rouge — DARKSTREAM : encadrement légal

> **🌐 DARKSTREAM — Épisode 12 : qui a le droit de faire quoi**
>
> L'équipe voudrait parler à aero_source. Le juriste d'Athéna réunit Vectris et l'interlocuteur de la DGSI pour fixer les rôles **par écrit**.
>
> **Athéna (Lucas)** :
>
> - observe et capture ce qui est lisible ;
> - examine, pour le compte de Vectris, les fichiers **appartenant à Vectris** ;
> - ne contacte personne, n'achète rien, ne télécharge pas le lot complet.
>
> **Vectris** :
>
> - dépose plainte, point de départ de l'enquête judiciaire ;
> - vérifie l'authenticité des fichiers ;
> - gère ses notifications (CNIL sous 72 heures si des données personnelles sont touchées, ANSSI, clients de défense).
>
> **Enquêteurs habilités** :
>
> - mènent l'enquête sous pseudonyme, avec l'accord du magistrat ;
> - adressent les réquisitions aux plateformes d'échange et aux hébergeurs.
>
> **Arrêt immédiat** des observations si Lucas se croit repéré.
>
> Cette répartition protège l'analyste, mais aussi l'enquête. En France, la preuve pénale est libre : une pièce d'un particulier n'est pas écartée du seul fait qu'elle est discutable. Elle peut en revanche être contestée, et **valoir une poursuite à celui qui l'a obtenue**.

[^cp-323]: Légifrance, [code pénal, articles 323-1 à 323-8](https://www.legifrance.gouv.fr/codes/id/LEGISCTA000006149839/2026-02-02).
[^recel-info]: Cour de cassation, chambre criminelle, 18 février 2026, n° 24-82.611, commenté par [Osten Avocats](https://www.osten-avocats.com/2026/10/22/recel-dinformation-peut-on-receler-une-information-detournee-au-prejudice-dune-entreprise/).
[^pseudonyme]: Gendarmerie nationale, [l'enquête sous pseudonyme](https://www.gendarmerie.interieur.gouv.fr/gendinfo/dossiers/lutte-contre-la-criminalite-organisee/l-enquete-sous-pseudonyme-un-levier-essentiel-dans-la-traque-contre-les-criminels).

---
