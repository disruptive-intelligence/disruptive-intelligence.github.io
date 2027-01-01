---
title: Annexes
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/Stratégie et pilotage de la cybersécurité.md
note: Stratégie et pilotage de la cybersécurité
up:
- - Stratégie et pilotage de la cybersécurité
  - index.md
---

## Annexe A — Glossaire

| Terme | Définition |
|---|---|
| **Amortissement** | Répartition comptable du coût d'un achat sur ses années d'usage |
| **Appétit au risque** | Niveau de risque qu'une organisation accepte pour atteindre ses objectifs |
| **Astreinte** | Période pendant laquelle une personne reste joignable pour intervenir, sans être au travail |
| **Build / run** | Construire une solution, puis la faire fonctionner au quotidien |
| **Business case** | Dossier qui justifie un investissement : coût, gain, délai, incertitude |
| **Capacité de risque** | Perte maximale que l'organisation peut supporter sans disparaître |
| **Capex / Opex** | Dépense d'investissement / dépense d'exploitation |
| **Centile** | Valeur au-dessous de laquelle se trouve une part donnée des cas ; 90 % pour le 90e centile |
| **CISO** | Équivalent anglais de RSSI |
| **Correspondant sécurité** | Salarié d'un autre service qui sert de relais à l'équipe de sécurité |
| **Coût irrécupérable** | Dépense passée que nulle décision ne peut faire revenir |
| **Coût total de possession** | Somme de tous les coûts d'une solution, de l'achat à la sortie |
| **Délégation de pouvoirs** | Acte par lequel un dirigeant transfère une part de ses pouvoirs et de la responsabilité pénale liée |
| **Dette de sécurité** | Faiblesses laissées en place, dont le coût de correction augmente avec le temps |
| **Externaliser** | Confier une activité à un prestataire |
| **Gordon-Loeb (modèle de)** | Modèle économique qui limite l'investissement optimal à environ 37 % de la perte attendue |
| **Indicateur** | Mesure rapportée à une question de pilotage |
| **Marge sur coûts variables** | Ce qui reste d'une vente après les coûts qui dépendent du volume |
| **Médiane** | Valeur qui sépare un groupe en deux moitiés égales |
| **NIST CSF** | Cadre américain qui classe les résultats de cybersécurité en six fonctions |
| **Perte attendue** | Probabilité d'un événement multipliée par son coût |
| **Plan de sortie** | Description des étapes pour quitter un fournisseur |
| **Portefeuille** | Ensemble des chantiers, considérés ensemble pour arbitrer |
| **Profil cible** | Résultats de sécurité que l'on veut atteindre, dans le vocabulaire du NIST CSF |
| **RACI** | Tableau qui précise qui réalise, décide, est consulté, est informé |
| **Rendements décroissants** | Chaque effort supplémentaire rapporte moins que le précédent |
| **ROSI** | Gain net d'une dépense de sécurité rapporté à cette dépense |
| **RSSI** | Responsable de la sécurité des systèmes d'information |
| **Tolérance** | Écart admis, pendant un temps limité, autour d'une limite de risque |
| **Trésorerie** | Argent immédiatement disponible |

---


## Annexe B — Modèles à recopier

### La stratégie sur une page

```text
STRATÉGIE DE SÉCURITÉ <organisation>, <années>           Version du <date>

Ce qui nous ferait le plus de mal
  <un scénario, deux phrases, un coût>

L'obstacle principal
  <pourquoi nous y sommes exposés aujourd'hui>

Notre ligne directrice
  <une phrase : comment nous allons franchir cet obstacle>

Ce que nous faisons
  1. <action>   responsable : <nom>   preuve : <fait constatable>   date : <mois>
  2. ...        (six au maximum)

Ce que nous ne faisons pas, et ce qui nous ferait changer d'avis
  - <renoncement>   réexamen si : <condition>

Moyens : <K€ par an>   Décidé par : <nom>   Prochaine révision : <date>
```


### La fiche d'un chantier

```text
CHANTIER : <nom>
Risque réduit           <scénario et étape>
Résultat attendu        <ce qui sera vrai à la fin>
Terminé quand           <épreuve ou constat, avec sa date>
Responsable             <une seule personne>
Coût                    <construction>  puis  <par an>
Temps demandé à         <service : jours>
Dépend de / débloque    <chantiers>
Abandon si              <condition fixée à l'avance>
```


### La note de décision

```text
OBJET : <décision demandée, avec le montant et la date limite>

Ce que je vous demande       <une phrase>
Pourquoi maintenant          <fait vérifié, pas une actualité>
Options                      1. ne rien faire   2. <réduite>   3. <recommandée>
  pour chacune               coût, effet, risque restant
Mon hypothèse la plus fragile   <laquelle, et le point où la conclusion bascule>
Ce qui restera exposé        <honnêtement>
Avis recueillis              <noms et réserves>
```


### La fiche d'un indicateur

```text
INDICATEUR : <nom>
Question                <la décision qu'il éclaire>
Formule                 <numérateur> / <dénominateur et sa source>
Calculé par             <nom ou outil>   fréquence : <...>
Seuils                  <fixés le ... avec ...>
Si le seuil est franchi <action, délai, qui décide>
Indicateur jumeau       <celui qui révèle un effet pervers>
Limites connues         <ce qu'il ne montre pas>
```


---


## Annexe C — Vingt questions que la direction posera

1. Sommes-nous protégés ?
2. Combien de temps serions-nous arrêtés, et qu'est-ce qui le prouve ?
3. Quand avons-nous restauré un système vital pour la dernière fois ?
4. Que se passe-t-il si une attaque commence vendredi soir ?
5. Qui peut arrêter la production, et cette personne est-elle joignable ?
6. Quel est notre point le plus faible aujourd'hui ?
7. Qu'avons-nous décidé de ne pas traiter ?
8. Que font nos concurrents ?
9. Que couvre notre assurance, et que ne couvre-t-elle pas ?
10. Quelles obligations légales nous concernent, et où en sommes-nous ?
11. De quels fournisseurs dépendons-nous au point de nous arrêter ?
12. Qui, chez nos prestataires, peut entrer dans nos systèmes ?
13. Qu'avons-nous obtenu avec l'argent de l'an dernier ?
14. Que feriez-vous avec 20 % de moins ?
15. Que feriez-vous avec 20 % de plus ?
16. Paierions-nous une rançon, et qui en déciderait ?
17. Que dirions-nous à nos clients, et dans quel délai ?
18. Nos salariés utilisent-ils des outils d'intelligence artificielle avec nos données ?
19. Que se passe-t-il si vous partez ?
20. Qu'est-ce que nous ne savons pas ?

On prépare une réponse de trois phrases à chacune. La première n'appelle ni oui ni non : « nous sommes prêts pour ceci, pas encore pour cela, et voici la prochaine étape ». La dernière est la meilleure question qu'un dirigeant puisse poser.

---


## Annexe D — Exercices corrigés

**1. Journée d'arrêt (ch. 2).** Une entreprise vend pour 60 M€ par an sur 240 jours travaillés. Sa marge sur coûts variables est de 40 %. Les deux tiers des ventes retardées se rattrapent. Combien coûte un jour d'arrêt ?

??? success "Corrigé"

    60 M€ / 240 = 250 K€ de ventes par jour. À 40 %, la marge est de 100 K€. Un tiers est définitivement perdu, soit environ **33 K€ par jour**. Présenter 250 K€ serait une exagération facile à démonter.

**2. Une vraie stratégie ? (ch. 9).** « Notre stratégie : atteindre l'excellence en cybersécurité, réduire les risques de 30 % et responsabiliser chaque collaborateur. » Que manque-t-il ?

??? success "Corrigé"

    Le diagnostic (quel obstacle ?), la ligne directrice (par quel moyen ?) et les actions. Il reste un souhait, un objectif dont on ne sait pas comment il serait mesuré, et un slogan. Le test du remplacement le confirme : la phrase convient à n'importe quelle organisation.

**3. Point de bascule (ch. 17).** Une mesure coûte 60 K€ par an. Elle divise par trois la probabilité d'un incident qui coûte 1,5 M€, sans en changer le coût. À partir de quelle probabilité annuelle est-elle rentable ?

??? success "Corrigé"

    Gain annuel = p × 1,5 M€ × 2/3 = p × 1 M€. Il dépasse 60 K€ quand p dépasse **6 %**, soit un incident tous les 17 ans environ. La discussion porte alors sur cette seule question.

**4. Équipe de nuit (ch. 21).** Votre direction propose de recruter trois personnes pour une surveillance permanente. Que répondez-vous ?

??? success "Corrigé"

    Trois personnes donnent environ 4 100 heures utiles pour 8 760 heures à couvrir, et une seule personne présente à chaque fois. C'est moins de la moitié de l'année. Options : heures ouvrées avec astreinte partagée avec l'exploitation, ou prestataire pour la nuit et l'une des trois personnes comme correspondante.

**5. Moyenne trompeuse (ch. 30).** Neuf fournisseurs répondent en 5 jours à une demande de preuve, le dixième en 95 jours. Calculez la moyenne et la médiane. Laquelle présentez-vous ?

??? success "Corrigé"

    Moyenne : (9 × 5 + 95) / 10 = **14 jours**. Médiane : **5 jours**. On présente la médiane et le nom du dixième fournisseur, avec ce que l'on attend de lui.

**6. Objectif pervers (ch. 30).** La direction veut verser une prime à l'équipe si le taux de clics sur les faux courriels passe sous 3 %. Quels effets prévoyez-vous ?

??? success "Corrigé"

    L'équipe choisira des courriels faciles à reconnaître, peut-être sans s'en rendre compte. Le taux baissera sans que le risque change. Mieux vaut suivre la part de signalements et leur délai, avec des courriels dont la difficulté est fixée par quelqu'un d'autre, et sans prime.

**7. Certification par lettre (ch. 27).** Votre prestataire écrit : « nous confirmons que nous serons prêts pour la bascule du 12 ». Le comité vous demande de certifier. Que faites-vous ?

??? success "Corrigé"

    On ne certifie pas une intention. On demande la liste des tâches et des tests non terminés, y compris chez les sous-traitants, et le résultat des essais déjà menés. On joint la lettre d'origine au dossier du comité. On signe ce que l'on a vérifié, en nommant ce qui reste incertain, et l'on propose un critère de report.

**8. Coupe budgétaire (ch. 19).** On vous demande 10 % d'économies avant demain. Vous n'avez rien préparé. Quelle est votre réponse ce soir ?

??? success "Corrigé"

    Une première tranche sûre, par exemple les licences inutilisées et les produits en double. Puis deux options pour le reste, chacune avec ce qu'elle arrête et le risque correspondant. On refuse la réduction uniforme. On demande qui signe l'acceptation du risque. Et l'on inscrit au calendrier la préparation du plan de réduction pour l'année suivante.

---


## Annexe E — Pour aller plus loin

### Lire

| Source | Ce qu'elle apporte |
|---|---|
| [Learning lessons from the cyber-attack](https://www.bl.uk/home/british-library-cyber-incident-review-8-march-2024.pdf), British Library | Dix-huit pages, le compte rendu d'incident le plus utile à un dirigeant |
| [Final Notice, Carlos Abarca](https://www.bankofengland.co.uk/-/media/boe/files/prudential-regulation/regulatory-action/final-notice-from-pra-to-former-tsb-bank-plc-cio.pdf), PRA | Comment une attestation trop confiante est jugée cinq ans plus tard |
| [Cyber Governance Code of Practice](https://www.gov.uk/government/publications/cyber-governance-code-of-practice/cyber-governance-code-of-practice), gouvernement britannique | Ce qu'un conseil d'administration doit demander |
| [Review of the Summer 2023 Microsoft Exchange Online Intrusion](https://www.cisa.gov/sites/default/files/2025-03/CSRBReviewOfTheSummer2023MEOIntrusion508.pdf), CSRB | Une culture d'entreprise analysée comme cause d'un incident |
| [La sécurité informatique des établissements de santé](https://www.ccomptes.fr/fr/publications/la-securite-informatique-des-etablissements-de-sante), Cour des comptes | Financement et gouvernance dans un secteur public |
| [SP 800-55v1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-55v1.pdf), NIST | La méthode pour choisir des mesures |
| [11 Strategies of a World-Class Cybersecurity Operations Center](https://www.mitre.org/news-insights/publication/11-strategies-world-class-cybersecurity-operations-center), MITRE | Organiser et dimensionner une surveillance |
| *Good Strategy Bad Strategy*, Richard Rumelt | Reconnaître une stratégie |

### Dans la bibliothèque

| Sujet | Cours |
|---|---|
| Analyse de risques, conformité, contrats, contrôle | **Gouvernance, risques et conformité (GRC)** |
| Se préparer à l'arrêt général | **Résilience au rançongiciel**, **Sauvegardes et reprise d'activité** |
| Travail quotidien d'une surveillance | **Analyste SOC** |
| Conduite technique d'un incident | **Réponse à incident** |
| Priorité des correctifs | **Vulnerability management & intelligence** |
| Évaluer un partenaire ou un rachat | **Due diligence** |
| Dépendances et pouvoirs des États | **Géopolitique du numérique et souveraineté** |
| Veille au service d'une décision | **Intelligence économique** |
