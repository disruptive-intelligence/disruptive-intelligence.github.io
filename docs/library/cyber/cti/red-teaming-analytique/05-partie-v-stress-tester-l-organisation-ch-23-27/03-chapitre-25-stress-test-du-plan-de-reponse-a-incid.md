---
title: Chapitre 25 — Stress-test du plan de réponse à incident
source: Cyber/01 CTI & renseignement/Méthodes d'analyse/Red teaming analytique.md
note: Red teaming analytique
up:
- - Red teaming analytique
  - ../index.md
- - Partie V — Stress-tester l'organisation (ch.23-27)
  - index.md
---

## Synopsis

Application du protocole au plan IR (lien cours IR).

Pour chaque phase (détection, qualification, confinement, éradication, recovery, communication, RETEX), trois questions :

1. **« Le plan suppose X — est-ce vérifié ? »** (ex : le plan suppose une détection SOC en moins de 24h — est-ce le cas pour les TTP de nos adversaires prioritaires ?)
2. **« Le plan prévoit que Y fait Z — Y le sait-il ? A-t-il les moyens ? L'a-t-il déjà fait ? »**
3. **« Le plan fonctionne en conditions normales — fonctionne-t-il en conditions dégradées ? »** (ex : le plan fonctionne si l'AD est disponible — fonctionne-t-il si l'AD est compromis ?)

Défaillances les plus fréquemment révélées : plan non à jour, non connu (les personnes nommées ignorent leur rôle), non réaliste (délais incompatibles avec les capacités), non résilient (ne fonctionne pas si l'infrastructure de communication elle-même est compromise).

## Une heure au téléphone vaut un audit

Le test le plus rentable ne demande aucun scénario. Prenez la page des contacts et appelez tout le monde, y compris le prestataire, l'assureur et le numéro de nuit. Notez les réponses, les délais et les erreurs. Dites simplement : « Nous vérifions le plan ; si je vous appelais pour un incident, que feriez-vous d'abord ? » Vous découvrirez des numéros périmés, des rôles ignorés et parfois des personnes très bien préparées que personne n'avait remarquées.

## Suivre les dépendances

Le plan suppose généralement l'existence d'autres services. Dressez-en la liste et supprimez-les un par un.

| On retire… | Question |
|---|---|
| L'annuaire | Comment se connecte-t-on aux outils d'enquête ? |
| La messagerie et la visioconférence | Où se retrouve l'équipe, et comment vérifie-t-on les identités ? |
| L'EDR | Quelles traces reste-t-il ? |
| Internet | Comment joindre le prestataire et télécharger ses outils ? |
| La personne la plus expérimentée | Qui prend la décision, et avec quel document ? |

La deuxième ligne mérite un essai réel. Choisissez un canal de secours, donnez-y accès aux bonnes personnes et tenez-y une réunion ordinaire une fois par trimestre. Le jour de la crise, un attaquant peut lire votre messagerie. Il peut aussi se joindre à une conférence avec un compte volé. Vérifiez les voix, les visages ou un mot convenu avant de parler du plan d'expulsion.

## Vérifier les délais contre l'adversaire

Comparez ensuite les durées. Si le plan accorde quatre heures à la qualification et que l'intrus atteint le contrôleur de domaine en deux heures, le document est cohérent et perdant. Deux solutions existent : accélérer la décision, en autorisant d'avance l'isolement d'un poste ordinaire, ou ralentir l'adversaire, en séparant l'administration. Le stress-test ne choisit pas à la place des responsables ; il montre que l'on ne peut pas conserver les deux chiffres en même temps.

![Quatre étapes : réplication vers le pivot, nettoyage en zone isolée, premier contrôleur neuf, autres contrôleurs](../../../../assets/red-teaming-analytique-controleur-pivot.webp)

*Le contrôleur pivot n'est relié à l'ancien réseau que le temps d'une réplication. Schémas : [ANSSI, La remédiation du tier 0 Active Directory](https://messervices.cyber.gouv.fr/documents-guides/20231218_Volet_technique_cyberattaquesetremediation_a5_v1h.pdf), [Licence ouverte 1.0](https://www.etalab.gouv.fr/licence-ouverte-open-licence/), quatre figures réunies.*

> **🪞 MIRRORGATE — Épisode 25 :** Diane interroge chaque personne nommée dans le plan IR. 3 sur 8 ne savent pas qu'elles y figurent. 2 ont changé de poste. Le numéro d'urgence du prestataire IR est un ancien numéro. Et le plan suppose que les communications de crise passent par l'email — premier service coupé en cas de ransomware.

---
