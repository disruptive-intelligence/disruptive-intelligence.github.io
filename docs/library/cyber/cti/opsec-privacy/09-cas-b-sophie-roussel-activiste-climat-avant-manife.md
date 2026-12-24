---
title: 'Cas B — Sophie Roussel : activiste climat avant manifestation'
source: Cyber/01 CTI & renseignement/OPSEC/OPSEC & privacy.md
note: OPSEC & privacy
up:
- - OPSEC & privacy
  - index.md
---

## B.1 Contexte

Sophie Roussel, 28 ans, activiste climatique française, exposée à une surveillance administrative et policière régulière en raison de sa participation à des mouvements visés par des dispositifs de renseignement de prévention. Participe à des manifestations dont certaines ont été qualifiées d’« interdites » ces dernières années. Domicile en colocation, vie sociale très active sur les réseaux sociaux militants. Elle s’apprête à participer à une manifestation à Paris contre un projet d’extension d’aéroport régional, manifestation que les organisateurs annoncent comme « pacifique mais désobéissante » — risque élevé d’arrestations, possibilité d’interpellations préventives, présence policière massive annoncée.

Adversaires plausibles :

- **Forces de l’ordre françaises** : capacité élevée localement, ordres judiciaires accessibles, vidéosurveillance, drones, comparaison de visages avec le fichier TAJ après les faits, exploitation des téléphones saisis. Les IMSI-catchers sont légaux pour certains services ; leur usage en manifestation est peu documenté en France.
- **Infiltrés ou indicateurs** : capacité humaine, fait partie du modèle traditionnel français.
- **Contre-mouvements radicaux** : capacité faible, motivation modérée (harcèlement sur RS si Sophie est identifiée).
- **Employeur futur potentiel** : screening en cas de candidature, mais hors périmètre immédiat.

Hors périmètre :

- Résistance à un mandat de perquisition légal au domicile.
- Anonymat total dans son cercle militant.
- Empêcher la captation par caméra publique.

## B.2 Préparation 72h avant manifestation

**Configuration de l’appareil de manifestation** :

- Pixel 8a d’occasion, réservé aux actions, sous GrapheneOS à jour. Son ancien Pixel 4a a été écarté : plus aucune mise à jour de sécurité, donc ouvert aux outils d’extraction même éteint.
- Profil utilisateur dédié manifestation : aucun compte personnel, contacts limités à : 1) avocat collectif activiste, 2) permanence juridique du collectif (*legal team*), 3) un seul proche désigné référent (son colocataire), 4) le numéro d’urgence collectif de la manifestation.
- Apps : Signal, avec un compte séparé et un nom d’utilisateur. La carte SIM est à son nom : l’achat d’une carte prépayée exige une pièce d’identité en France comme en Belgique. Ce téléphone ne cache pas Sophie ; il évite d’exposer **ses contacts et sa vie privée**.
- Messages éphémères courts, contenu des notifications masqué, 2G coupée, port USB en charge seule, redémarrage automatique réglé à quelques heures.
- Briar installé en secours, pour échanger à courte portée si le réseau est saturé ou coupé. Testé avant avec le groupe.
- Aucune photo, aucun document, aucun mail.
- Code de déverrouillage : 8 chiffres aléatoires, non lié à des données personnelles, *non biométrique* (l’empreinte est désactivée sur ce téléphone : un doigt posé de force ouvre l’appareil, un code non).
- BFU forcé : Sophie va éteindre complètement le téléphone avant le départ et ne le déverrouillera que si nécessaire.

**Configuration physique** :

- Sac avec pochette Faraday, testée à la maison. Utile seulement pour un téléphone allumé : le sien voyage **éteint**.
- Téléphone personnel resté au domicile, allumé.
- Bloc-notes papier dans le sac : numéros importants (avocat, hotline, référent) en clair. Le papier peut être saisi lui aussi : le numéro de l’avocat est aussi écrit au feutre sur l’avant-bras.
- Ne porte pas son portefeuille personnel — porte sa **pièce d’identité** et 60 € en espèces. Sans pièce d’identité, une vérification peut la retenir jusqu’à quatre heures, et rend une garde à vue plus probable.

**Configuration personnelle** :

- Pas de bijoux distinctifs, pas de tatouage visible (sans contrainte vestimentaire excessive), vêtements ordinaires. **Pas de visage dissimulé** : le cacher volontairement dans une manifestation où des troubles à l’ordre public sont commis ou risquent de l’être est un délit (art. 431-9-1 du Code pénal, un an et 15 000 €). Un masque chirurgical pour raison de santé doit pouvoir s’expliquer.
- Sac à dos générique sans signe distinctif personnel.
- Pas d’agenda imprimé contenant des noms.

## B.3 Brief avant manifestation

Sophie participe à un brief avec son collectif la veille au soir, en présentiel dans un local fermé, téléphones dans une pile à l’entrée, ou mieux laissés chez soi : des téléphones qui s’éteignent tous ensemble au même endroit dessinent la réunion. Au brief :

- Plan de déplacement, lieux de rendez-vous, points de regroupement en cas de dispersion.
- Identification des sympathisants membres du collectif vs participants extérieurs (vigilance infiltrés).
- Procédure en cas d’arrestation : donner son identité, puis garder le silence jusqu’à l’arrivée de l’avocat. En garde à vue, on n’appelle pas soi-même librement : on **demande** qu’un avocat désigné et un proche soient prévenus.
- Rappel des règles : pas de photo de visages sans accord, pas de diffusion en direct : ces images servent aux enquêtes et aux groupes hostiles.

## B.4 Le jour J

Sophie part du domicile avec :

- Téléphone manifestation, éteint complètement, dans son sac.
- Bloc-notes papier avec numéros essentiels.
- Pièce d’identité, espèces.
- Bouteille d’eau, lunettes de vue (pas de lentilles, à cause du gaz lacrymogène).

Le téléphone reste éteint. Elle ne l’allume et ne le déverrouille que pour prévenir le référent ou l’avocat, puis l’**éteint** de nouveau : une fois déverrouillé, il est en AFU jusqu’à l’extinction. Rendez-vous et itinéraire de repli ont été appris avant.

À 14h30, premiers heurts. Charge des forces de l’ordre. Sophie se replie. Plus tard, elle est interpellée en bord de cortège, malgré son comportement défensif (elle ne portait pas d’arme et n’avait pas commis de délit). Elle est placée en garde à vue. La loi exige pour cela des raisons plausibles de soupçonner un délit puni de prison : le motif exact sera le premier point examiné par l’avocat.

## B.5 Procédure d’arrestation

- Téléphone éteint, en BFU. Saisie possible mais accès des outils forensics commerciaux structurellement plus difficile en BFU qu’en AFU.
- Au commissariat, les officiers demandent à Sophie de communiquer son code de déverrouillage. Sophie connaît l’enjeu juridique : l’article 434-15-2 du Code pénal sanctionne le refus de remettre une convention secrète de déchiffrement (jusqu’à 3 ans et 270 000 €). Depuis 2022, la Cour de cassation admet que le code d’un téléphone peut en être une, sous conditions que les juges doivent vérifier (cf. Ch 37.5). Sophie ne tente pas d’apprécier seule cette question juridique.
- Elle indique aux officiers qu’elle souhaite consulter son avocat avant de répondre à toute demande, et invoque son droit au silence sur les éléments pénalement intéressants en attendant. Elle demande l’avocat du collectif par son nom et fait prévenir son colocataire, comme la loi le permet. Elle relit le procès-verbal, fait corriger ce qui est inexact, et peut refuser de le signer.
- En présence de l’avocat, Sophie discute des suites à donner à la demande de code, en tenant compte de la nature des faits qui lui sont reprochés (le motif initial d’interpellation), des conséquences possibles d’une communication ou d’un refus, et de la stratégie pénale globale. La décision est une décision juridique individuelle prise en conseil — ce cours n’a pas vocation à la recommander dans un sens ou dans l’autre.
- Le téléphone est saisi pour analyse forensique. La garde à vue est prolongée jusqu’à 48 heures sur autorisation du procureur, puis Sophie est libérée. Les suites seront décidées plus tard.

## B.6 Post-arrestation

- Le téléphone n’est pas restitué immédiatement (rétention pour expertise). Sophie considère le téléphone comme **brûlé** : ne sera plus jamais utilisé même si restitué (pour ne pas le réintégrer compromis dans sa stack).
- Sophie poursuit la procédure avec son avocat. Elle prévient les trois contacts enregistrés que l’appareil est saisi, supprime depuis un autre appareil l’accès du compte Signal concerné, et demande la restitution par écrit.
- Audit de son domicile : son colocataire vérifie qu’il n’y a pas eu visite (les vis du laptop perso de Sophie ont leur vernis intact, photo macro inchangée).
- Procédure : selon l’évolution juridique du dossier, Sophie peut être convoquée ultérieurement pour audition sur différents motifs. L’analyse juridique reste menée par son avocat, qui décide avec elle de la stratégie au fur et à mesure.

## B.7 Leçons

1. **BFU vraiment.** L’état dans lequel l’appareil est saisi compte, et aussi **son âge** : éteint mais sans mises à jour ni élément sécurisé récent, il ne protège plus grand-chose.
1. **Code mémorisé > biométrie** structurellement. Sous coercition (ou simplement face à une demande d’un officier qui peut techniquement utiliser une empreinte sans coopération active), le code mémorisé non biométrique reste plus difficile à obtenir.
1. **Préparation collective**. La hotline juridique, l’avocat collectif, le référent désigné : la résilience repose sur le réseau, pas sur l’individu seul. Toute question juridique en garde à vue se traite avec un avocat, pas seule.
1. **Téléphone brûlé après saisie**, jamais réintégré dans la stack.
1. **Compartimentation totale** : la vie quotidienne de Sophie n’a pas été affectée. Son téléphone personnel, ses comptes personnels, son ordinateur restent intacts et utilisables.

-----
