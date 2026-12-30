---
title: Chapitre 19 — Red team social engineering
source: Cyber/02 OSINT/Facteur humain/HUMINT & social engineering.md
note: HUMINT & social engineering
up:
- - HUMINT & social engineering
  - ../index.md
- - 'Partie IV — L''attaquant : perspectives offensives'
  - index.md
---

méthodologie professionnelle et OPSEC du praticien

## 19.1 Le cadre du red team

Le red team social engineering est une prestation professionnelle encadrée par un contrat, une lettre de mission et des rules of engagement qui définissent précisément ce qui est autorisé et ce qui ne l'est pas.

**La lettre de mission** est le document fondateur. Elle doit être signée par un représentant habilité de l'organisation (pouvoir de signature vérifié juridiquement) et doit couvrir : l'identité du prestataire et des testeurs, le scope géographique (quels sites), le scope humain (quels employés — tous, un service, des profils spécifiques), le scope technique (quels vecteurs — phishing, vishing, intrusion physique, élicitation), la durée, les objectifs, les limites explicites, le protocole d'urgence (safe word, contact de référence), et la clause de confidentialité. S'y ajoutent les accords des tiers (bailleur, gestionnaire de l'immeuble, hébergeur, société de gardiennage, prestataire dont le nom est utilisé) et l'attestation d'assurance de responsabilité civile professionnelle.

**Les rules of engagement** complètent la lettre de mission avec les détails opérationnels : horaires autorisés, zones interdites (zones classifiées, locaux syndicaux, infirmerie), techniques exclues, procédure de communication avec le commanditaire (reports intermédiaires, alertes), gestion des découvertes incidentes (si le red team découvre une intrusion réelle pendant le test — qui prévenir et comment).

**Le cas du secteur financier.** Le règlement DORA impose à certaines entités financières des tests fondés sur la menace (TLPT). Son règlement délégué 2025/1190 est un bon modèle, même hors de ce secteur.[^tlpt]

La phase active dure au moins **12 semaines**, menée par des testeurs aux compétences attestées, y compris en intrusion physique et en ingénierie sociale, et couverts par une assurance professionnelle. Le plan de test écrit noir sur blanc les techniques permises et interdites, dont les **limites éthiques de l'ingénierie sociale** et la protection de la vie privée des personnes.

Le texte prévoit aussi le **coup de pouce** (*leg-up*) : si l'équipe est bloquée, le commanditaire lui donne l'accès suivant, pour ne pas passer des semaines sur une seule porte.

## 19.2 La planification

La planification couvre : les objectifs opérationnels (mesurables et réalistes), la reconnaissance (OSINT + reconnaissance physique), la construction des prétextes (chaque prétexte avec un prétexte de secours), l'infrastructure technique (domaines, landing pages, implants, communications sécurisées), la logistique (déplacements, tenues, matériel, hébergement si test multi-sites), la timeline (séquencement des phases — reconnaissance, phishing, vishing, intrusion physique, élicitation), et les points de décision (go/no-go à chaque phase).

## 19.3 L'exécution

L'exécution d'un test de social engineering est une opération à haute tension. Le red teamer est lui-même sous pression (risque d'être intercepté, nécessité de maintenir le prétexte en temps réel, gestion du stress de l'imposture) et doit prendre des décisions en quelques secondes (pivoter si le prétexte ne fonctionne pas, abandonner si le risque est trop élevé, escalader si l'opportunité se présente).

**La documentation en temps réel** est critique : photos (discrètes), notes, horodatage de chaque action, mais ni enregistrement de conversation, ni image d'une personne dans un lieu privé sans son consentement (19.6). Un compte rendu écrit dans l'heure remplace l'enregistrement. Chaque élément de documentation sera utilisé dans le rapport pour démontrer les vulnérabilités identifiées et proposer des remédiations.

**L'adaptation en temps réel** est la compétence la plus difficile à acquérir. Les plans ne survivent pas au contact — un gardien plus vigilant que prévu, un employé qui pose une question inattendue, une porte fermée qui devait être ouverte. Le red teamer doit improviser tout en maintenant la cohérence de son prétexte.

## 19.4 Le rapport

Le rapport de red team social engineering est le livrable final et le document qui justifie l'investissement du commanditaire. Il doit être factuel, constructif et actionnable.

**Structure type** : résumé exécutif (une page — résultats clés, risques majeurs, recommandations prioritaires), méthodologie (vecteurs utilisés, timeline, outils), résultats par vecteur (phishing : taux de clic, taux de compromission, temps de signalement ; vishing : taux de succès, informations obtenues ; intrusion physique : accès obtenus, temps de présence non détecté, implants posés), évaluation de l'impact (ce qu'un attaquant réel aurait pu faire avec les accès obtenus — sans les contraintes éthiques du red team), recommandations classées P0/P1/P2.

**Le ton** : le rapport documente des faits et propose des améliorations. Il ne blâme pas les individus, ne nomme pas les employés qui se sont fait piéger (l'annexe technique utilise des identifiants, et la table de correspondance reste chez le testeur), et ne ridiculise pas les défenses existantes. Un rapport humiliant ne produit pas de changement — il produit de la résistance.

## 19.5 L'éthique du red teamer

Le red teamer a un pouvoir de manipulation — et la responsabilité qui va avec est non négociable. Le debriefing post-test est une obligation éthique : les employés qui ont été piégés doivent être informés (individuellement ou collectivement, selon le format choisi avec le commanditaire), le mécanisme exploité doit être expliqué (pas le nom de l'employé, mais la technique), et la finalité doit être claire (améliorer les défenses, pas sanctionner les individus).

La confidentialité des résultats individuels est un impératif. Le rapport ne doit pas permettre au commanditaire d'identifier et de sanctionner un employé spécifique sur la base de sa vulnérabilité au social engineering — sauf si cette vulnérabilité révèle un manquement grave et délibéré aux procédures (ce qui est différent d'un échec face à un social engineering sophistiqué).

**Ce que dit le droit du travail.** Le point le plus souvent oublié est l'**information préalable** : aucun dispositif d'évaluation ou de collecte de données ne peut être utilisé sans que les salariés en aient été informés (art. L.1222-3 et L.1222-4 du Code du travail). On annonce donc que des tests auront lieu dans l'année, sans dire quand ni comment. Le **CSE** est lui aussi informé et consulté, avant la mise en place de moyens permettant de contrôler l'activité (art. L.2312-38).[^cnilcse]

Le principe de **proportionnalité** (art. L.1121-1) s'applique ensuite aux résultats : le détail nominatif reste entre les mains de très peu de personnes et n'est pas conservé.

Quant à la **sanction**, un simple clic n'est pas une faute. Un arrêt de juin 2026 concerne un cas très différent, celui d'un salarié qui cliquait volontairement et saisissait des insultes dans les pages de test. Il rappelle aussi que la violation du RGPD par l'employeur n'ouvre droit à réparation que si un préjudice est prouvé.[^soc2026]

## 19.6 OPSEC du praticien

L'OPSEC (Operational Security) du praticien est un aspect souvent négligé de la formation au red team social engineering. Le praticien doit protéger sa propre sécurité, sa couverture opérationnelle et la traçabilité de sa mission.

**Préparation de la légende.** Chaque prétexte nécessite une identité crédible et compartimentée. Le red teamer n'utilise pas sa vraie identité face aux salariés pendant le test. Il la donne en revanche immédiatement au contact de référence, à la sécurité si la mission est interrompue, et toujours aux forces de l'ordre. Les éléments de la légende (nom, entreprise, carte de visite, numéro de téléphone dédié, adresse email de prétexte, profils en ligne si nécessaire) doivent être préparés et testés avant le début de l'opération.

**La compartimentation.** Les identités de prétexte ne doivent pas être croisables entre elles ni traçables vers l'identité réelle du red teamer. Téléphones dédiés (burner ou SIM dédiée), adresses email distinctes, profils en ligne séparés, véhicule sans logo. En France, une ligne mobile s'achète avec une pièce d'identité : la ligne dédiée est au nom du cabinet, qui en garde la trace.

**La gestion des supports.** Les photos, enregistrements, notes de terrain et copies de documents collectés pendant le test doivent être stockés de manière sécurisée (chiffrement), transmis au commanditaire via un canal sécurisé, et détruits après la livraison du rapport final (sauf obligation de conservation contractuelle). La perte d'un dispositif contenant des preuves de test peut constituer une fuite de données sensibles.

**La gestion de la confrontation.** Si le red teamer est intercepté, arrêté ou confronté par la sécurité ou les forces de l'ordre, il doit pouvoir s'identifier immédiatement comme testeur autorisé. La lettre de mission et le contact du commanditaire doivent être accessibles en permanence (version papier dans une poche intérieure, version numérique sur le téléphone). Face à la police : cesser le test, garder les mains visibles, décliner sa vraie identité, montrer la lettre, faire appeler le contact par le standard. Le safe word doit être connu de toute l'équipe et du contact de référence.

**Les limites légales.** La lettre de mission est l'accord de l'organisation. Elle ne remplace pas le consentement des personnes ni celui des tiers.

**Enregistrer une conversation** est le piège le plus courant. L'article 226-1 du Code pénal exige le consentement de **celui qui parle**, et l'employeur ne peut pas le donner à la place de ses salariés. Conserver ou diffuser un enregistrement illicite est aussi un délit (art. 226-2).[^enreg]

**Entrer dans des locaux** suppose l'accord de celui qui en a la maîtrise. Dans un immeuble partagé, cela inclut le bailleur ou le gestionnaire pour les parties communes. **Usurper une identité réelle** demande l'accord écrit du prestataire ou de la personne ; à défaut, on invente une société fictive. **Jouer un agent public** est interdit dans tous les cas.

**Fabriquer un badge ou un bon d'intervention** n'est possible que pour les modèles listés au contrat, détruits à la fin. Enfin, le courrier et la messagerie de quelqu'un sont protégés par le secret des correspondances (art. 226-15) : les ouvrir ou les détourner sort du cadre du test.

**Un cas d'école.** En 2019, deux testeurs de la société Coalfire sont arrêtés de nuit dans un tribunal de l'Iowa. Ils avaient une lettre, signée par l'administration judiciaire de l'État ; le bâtiment appartenait au comté, dont le shérif n'avait pas été prévenu. Une vingtaine d'heures de détention, des poursuites abandonnées ensuite, et un accord de 600 000 dollars en janvier 2026.[^coalfire] La question à poser avant toute intrusion n'est pas « avons-nous une signature ? », mais « celle de qui ? ».

Le cadre juridique est détaillé à l'Annexe F.

[^tlpt]: Règlement délégué (UE) 2025/1190 sur les tests de pénétration fondés sur la menace, [texte au Journal officiel](https://eur-lex.europa.eu/eli/reg_del/2025/1190/oj) ; lu sur le [projet final des autorités européennes, JC 2024 29](https://www.eba.europa.eu/sites/default/files/2024-07/427a52cf-5772-4b69-8eb5-d121c90c470a/JC%202024-29%20-%20Final%20report_DORA%20RTS%20on%20TLPT.pdf).
[^cnilcse]: CNIL, [Le contrôle de l'activité des personnes employées](https://cnil.fr/fr/controle-de-lactivite-des-personnes-employees).
[^soc2026]: M. Braz, [commentaire de Cass. soc., 24 juin 2026, n° 24-22.792](https://consultation.avocat.fr/blog/mathurin-braz/article-2983242-rgpd-au-travail-une-violation-n-ouvre-pas-droit-a-une-indemnisation-automatique.html). Arrêt connu par ce commentaire.
[^enreg]: CNIL, [L'écoute et l'enregistrement des appels sur le lieu de travail](https://www.cnil.fr/fr/lecoute-et-lenregistrement-des-appels-sur-le-lieu-de-travail).
[^coalfire]: SC Media, [Cybersecurity experts arrested during assessment settle for $600,000](https://www.scworld.com/brief/cybersecurity-experts-arrested-during-assessment-settle-for-600000), janvier 2026.

---
