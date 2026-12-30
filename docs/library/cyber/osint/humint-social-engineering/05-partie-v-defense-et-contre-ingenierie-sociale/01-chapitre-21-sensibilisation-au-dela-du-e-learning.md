---
title: 'Chapitre 21 — Sensibilisation : au-delà du e-learning annuel'
source: Cyber/02 OSINT/Facteur humain/HUMINT & social engineering.md
note: HUMINT & social engineering
up:
- - HUMINT & social engineering
  - ../index.md
- - Partie V — Défense et contre-ingénierie sociale
  - index.md
---

## 21.1 Pourquoi la sensibilisation classique ne fonctionne pas

Les formations annuelles en ligne, un module de 30 minutes suivi d'un quiz, changent peu les comportements. L'étude la plus solide à ce jour a suivi 19 500 salariés d'un hôpital universitaire pendant huit mois et dix campagnes, **avec un groupe témoin**.[^ucsd-5]

Elle n'a trouvé aucun lien entre l'ancienneté de la formation annuelle et le fait de cliquer. La formation affichée juste après le clic réduit l'échec de **1,7 point** en moyenne par rapport à l'absence de formation. Plus de la moitié de ces sessions étaient fermées en moins de 10 secondes, et 24 % seulement étaient terminées. Ceux qui terminaient une formation interactive cliquaient ensuite 19 % de moins, mais ce sont peut-être les plus motivés.

Le leurre compte bien plus que la formation : de 1,8 % à 30,8 % de clics selon le message.

La plupart des chiffres flatteurs des vendeurs comparent un « avant » et un « après » sans groupe témoin ni leurres de difficulté égale.

Les raisons de cet échec sont identifiées. Le biais d'optimisme (« je sais maintenant, donc je ne me ferai pas piéger ») est renforcé par la réussite au quiz — l'employé a la preuve qu'il « connaît le phishing ». Le transfert d'apprentissage est faible : reconnaître un phishing dans un contexte d'examen (où on s'attend à un phishing) est radicalement différent de reconnaître un phishing dans le flux quotidien de 200 emails alors qu'on est pressé par un deadline. Et la formation traite le phishing comme un problème de connaissance (« si vous savez, vous ne cliquerez pas ») alors que c'est un problème de comportement en situation de charge cognitive (« même en sachant, vous cliquerez si les conditions sont réunies »).

## 21.2 Les formations qui fonctionnent

**Les simulations de phishing, pour ce qu'elles savent faire.** Elles n'immunisent pas. Bien menées, elles entraînent le **signalement** et permettent de mesurer son délai. Elles vérifient aussi que la chaîne technique réagit : bouton de signalement, retrait du message chez les autres, blocage du domaine. Elles révèlent enfin les services où une demande interne ressemble trop à un phishing, ce qui invite à corriger la demande plutôt que les salariés.

Le retour individualisé après le clic (« vous avez cliqué parce que l'email exploitait tel mécanisme, voici comment le détecter ») doit être court, immédiat et bienveillant. Jamais de punition, ni de leurre sur les primes ou les licenciements.

**Les exercices de vishing.** Les simulations d'appels téléphoniques de social engineering (par le red team interne ou un prestataire, sans enregistrement) testent la résistance des employés au pretexting vocal — une compétence que les formations e-learning ne développent pas du tout.

**Les micro-formations ciblées.** Sessions courtes (15-20 min) sur un sujet spécifique, adaptées au profil de risque : BEC pour les DAF et la comptabilité, pretexting helpdesk pour l'IT support, tailgating pour la réception et la sécurité, élicitation pour les ingénieurs R&D et les dirigeants. Le DBIR 2026 insiste sur ce point : le prétexte joué en direct demande des règles métier propres à chaque poste, pas les conseils habituels sur les emails.[^dbir-6]

**Les exercices tabletop.** Scénarios d'incident de social engineering discutés en groupe (comité de direction, équipe de sécurité, service concerné) : « un employé reçoit cet appel — que fait-il ? que fait son manager ? que fait le SOC ? ». Les exercices tabletop développent les réflexes collectifs et identifient les failles de processus.

**Changer la situation plutôt que la personne.** À budget égal, les mesures qui tiennent quand l'attention baisse passent avant : clés FIDO2, procédure de réinitialisation solide, double validation des virements, blocage de l'exécution de scripts. La formation explique pourquoi elles existent et comment signaler.

## 21.3 La formation par profil de risque

Tout le monde n'a pas besoin de la même formation. Les profils à risque doivent recevoir une formation spécifique adaptée aux menaces qui les ciblent.

| Profil | Menace principale | Formation prioritaire |
|---|---|---|
| DAF / Comptabilité | BEC, fraude au fournisseur | Processus de vérification, callback, double validation |
| Assistants de direction | Fraude au président, impersonation du dirigeant | Vérification des demandes urgentes, procédure de validation |
| Helpdesk / IT Support | Pretexting, reset de credentials, MFA manipulation | Procédures de vérification d'identité renforcées |
| Ingénieurs R&D | Élicitation, faux recruteurs, ingérence étrangère | Contre-élicitation, signaux d'alerte HUMINT, protection en conférence |
| Réception / Sécurité | Tailgating, impersonation, intrusion physique | Procédures de vérification des visiteurs, refus poli |
| Dirigeants | Ciblage personnel, deepfake, spear-phishing VIP | Surface d'exposition personnelle, sécurité des communications |

## 21.4 Mesurer l'efficacité

Les métriques classiques (taux de clic sur le phishing simulé) sont nécessaires mais insuffisantes. La mesure la plus utile est **le délai du premier signalement**, car un seul signalement rapide permet de retirer le message chez tous les autres. Vient ensuite **le taux de signalement**, y compris par ceux qui ont cliqué : plus que le taux de clic, il mesure la culture de sécurité.

**Le taux de clic** garde un intérêt, mais seulement à difficulté de leurre comparable. Le NIST propose une échelle pour cela, la Phish Scale.[^phishscale] On suit aussi **le délai entre signalement et action** du SOC, puisqu'un signalement resté sans suite ne protège personne, et **les résultats des exercices** d'appel et d'accueil, en nombres et non en pourcentages quand l'échantillon est petit.

Le classement des « récidivistes » est à éviter : sur une longue période, la plupart des gens finissent par cliquer une fois.

**Limite importante** : les métriques de phishing ne mesurent pas la résistance au vishing, à l'élicitation ou à l'intrusion physique. Un employé qui ne clique jamais sur les phishings simulés peut se faire piéger par un appel téléphonique convaincant ou une élicitation de face-à-face. La mesure doit être multi-vecteurs.

## 21.5 La culture de sécurité

La culture de sécurité est l'objectif final — au-delà de la formation et des processus, c'est l'environnement humain qui détermine la résilience d'une organisation face au social engineering.

Une culture de sécurité efficace se caractérise par : le signalement encouragé (signaler un email, un appel ou un comportement suspect est perçu comme un acte positif, jamais comme une perte de temps ou une preuve de paranoïa), la vérification normalisée (vérifier l'identité d'un interlocuteur, même s'il se présente comme un supérieur hiérarchique, est un acte professionnel, pas un acte de défiance), la transparence (les résultats des tests de social engineering sont partagés avec les employés — sans nommer les individus — pour démontrer la réalité de la menace), et le renforcement positif (les employés qui signalent sont remerciés publiquement, pas les employés qui « ne se font jamais piéger » — car ceux qui ne signalent jamais ne sont pas nécessairement plus vigilants, ils sont peut-être simplement moins exposés).

[^ucsd-5]: G. Ho et al., [Understanding the Efficacy of Phishing Training in Practice](https://sysnet.ucsd.edu/~voelker/pubs/phishtrain-oakland25.pdf), IEEE Symposium on Security and Privacy, 2025 ; [présentation de l'université](https://today.ucsd.edu/story/cybersecurity-training-programs-dont-prevent-employees-from-falling-for-phishing-scams).
[^dbir-6]: Verizon, [2026 Data Breach Investigations Report](https://www.verizon.com/business/resources/reports/dbir/), sections « Social Engineering » et « Results and analysis », mai 2026.
[^phishscale]: NIST, [Phish Scale User Guide, TN 2276](https://csrc.nist.gov/pubs/tn/2276/final), novembre 2023.

---
