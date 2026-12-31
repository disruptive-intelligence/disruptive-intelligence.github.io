---
title: 'Chapitre 32 — Cas complet : red teaming d''une stratégie de défense face à une campagne APT'
source: Cyber/01 CTI & renseignement/Méthodes d'analyse/Red teaming analytique.md
note: Red teaming analytique
up:
- - Red teaming analytique
  - ../index.md
- - Partie VII — Études de cas et synthèse (ch.32-34)
  - index.md
---

## Synopsis

**Modalité activée :** principalement stress-test (Partie V), avec ancrage fort sur la modélisation adversaire (Partie II) et les TAS (Partie III).

**Contexte :** Hélio Group a défini sa stratégie de défense post-incident face au cluster APT. La stratégie repose sur 5 piliers. Diane conduit un red teaming complet.

**Déroulé :** Devil's Advocacy sur chaque pilier, pre-mortem de la stratégie globale, ACH sur les vecteurs d'attaque résiduels, Team A/Team B sur la priorisation des investissements, What-If sur l'évolution du contexte géopolitique.

**Livrable :** rapport de red teaming stratégique avec matrice de vulnérabilités, recommandations priorisées, indicateurs d'alerte précoce.

## Les cinq piliers passés à l'épreuve

La stratégie d'Hélio tient en cinq phrases : segmenter le réseau, surveiller jour et nuit, renforcer les identités, contrôler les sous-traitants et préparer la crise. Diane consacre deux semaines à leur examen. Voici le raisonnement, tel qu'elle le consigne.

**Segmenter.** L'avocat du diable accepte que les pare-feu existent. Il demande une preuve de séparation. L'équipe réseau montre un schéma. Thomas, lui, se rend dans l'atelier avec un technicien et trouve un poste relié aux deux réseaux, utilisé chaque nuit pour copier les fichiers de production. Le poste n'est pas une négligence ; il remplace une passerelle demandée trois ans plus tôt et jamais financée. L'hypothèse « l'IT et l'OT sont séparés » passe dans la colonne fragile.

**Surveiller.** Le pre-mortem décrit une nouvelle intrusion découverte au bout de quatre mois. Pourquoi ? Les journaux des équipements industriels ne parviennent pas au SOC. Celui-ci voit donc très bien le chemin emprunté la dernière fois, et presque rien du suivant.

**Renforcer les identités.** Le dispositif est solide pour les salariés. Il ne s'applique pas aux 140 comptes de sous-traitants, qui se connectent encore avec un simple mot de passe. L'équipe a compté 98 % de comptes protégés. Le chiffre est exact, et les 2 % restants sont ceux qui intéressent l'adversaire.

**Contrôler les sous-traitants.** L'ACH oppose cinq voies d'entrée. Le retour par un partenaire reste la plus difficile à écarter : l'attaquant l'a déjà utilisé, il connaît les procédures, et les contrôles reposent sur un questionnaire annuel.

**Préparer la crise.** Les documents ont beaucoup progressé. Un désaccord subsiste entre la production et la sécurité : qui peut arrêter une turbine sans attendre le comité ? Team A estime que le directeur d'usine le peut. Team B montre qu'aucun texte ne le dit et que le directeur concerné pense l'inverse.

## La matrice remise à la direction

| Hypothèse fragile | Conséquence si elle est fausse | Décision demandée | Signal à surveiller |
|---|---|---|---|
| IT et OT sont séparés | L'intrus retrouve l'atelier | Financer la passerelle, retirer le poste double | Échange direct entre les deux réseaux |
| Les prestataires sont protégés comme nous | Accès légitime détourné | Clé de sécurité et accès sur demande | Connexion hors intervention prévue |
| L'arrêt d'urgence a un responsable | Plusieurs heures perdues | Délégation signée, avec suppléant | Changement de directeur d'usine |

Sur quatorze pages d'analyse, Diane en présente deux. Elle ajoute une ligne sur les limites : l'équipe n'a pas examiné les filiales hors d'Europe, et le profil de l'attaquant repose sur des informations vieilles de huit mois. Le COMEX retient les trois décisions et refuse une quatrième demande, jugée trop coûteuse. Ce refus est enregistré, avec son motif et une date de révision. Le risque n'a pas disparu, mais il a désormais un propriétaire.

**Conclusion du fil rouge MIRRORGATE :** le rapport est présenté au COMEX. 3 vulnérabilités critiques identifiées, 7 recommandations, plan d'implémentation sur 6 mois. Le DG : « Pour la première fois, j'ai le sentiment qu'on sait ce qu'on ne sait pas. C'est inconfortable — mais c'est infiniment mieux que l'illusion de sécurité. »

---
