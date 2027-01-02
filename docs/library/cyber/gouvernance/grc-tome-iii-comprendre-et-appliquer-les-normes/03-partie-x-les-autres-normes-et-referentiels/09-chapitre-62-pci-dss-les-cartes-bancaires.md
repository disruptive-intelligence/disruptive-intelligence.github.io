---
title: 'Chapitre 62 — PCI DSS : les cartes bancaires'
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome III, Comprendre et appliquer les normes.md
note: GRC — Tome III, Comprendre et appliquer les normes
up:
- - GRC — Tome III, Comprendre et appliquer les normes
  - ../index.md
- - Partie X — Les autres normes et référentiels
  - index.md
---

Une boutique en ligne de douze personnes reçoit un courriel de sa banque : « Merci de transmettre votre attestation PCI DSS. » Elle croyait que seuls les géants du commerce étaient concernés. Elle se trompait, et la bonne nouvelle est qu'elle peut réduire l'effort presque à rien.

## 62.1 Une règle privée, mais difficile à refuser

**PCI DSS** est une norme de sécurité pour les données de cartes de paiement. Elle est publiée par un conseil fondé par les grands réseaux de cartes. Ce n'est pas une loi. Elle arrive par contrat, à travers la banque qui encaisse vos paiements. Ne pas la respecter expose à des pénalités contractuelles et, après une fraude, à une situation très inconfortable.

![Terminal de paiement avec une carte bancaire insérée](../../../../assets/grc-tome-iii-comprendre-et-appliquer-les-normes-terminal-de-paiement.webp)

*Un terminal de paiement : la norme suit la carte partout où passe son numéro. Photo : Mañico, CC0, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Card_Payment_(176811287).jpeg).*

Elle s'applique à toute entité qui **stocke, traite ou transmet** des données de cartes, ou qui peut influer sur leur sécurité. La seule version active est la **4.0.1**. Les exigences qui bénéficiaient d'un délai s'appliquent depuis le 31 mars 2025. Le conseil a recueilli des commentaires à l'été 2026 pour préparer la suite[^c62-pci].

## 62.2 Ce qui est protégé, et ce qui est interdit

La norme distingue deux groupes. Les **données du titulaire** : numéro de carte, nom, date d'expiration. On peut les conserver si c'est nécessaire, en les protégeant. Les **données d'authentification sensibles** : piste magnétique complète, cryptogramme à trois chiffres, code PIN. On ne les conserve **jamais** après l'autorisation, même chiffrées.

Cette interdiction se viole sans le vouloir. Un client dicte son numéro et son cryptogramme au téléphone, et l'appel est enregistré. Un formulaire envoie tout dans un journal de débogage. Un hôtel garde un bon de réservation papier. Avant toute mesure technique, on cherche donc où ces données traînent.

## 62.3 Douze exigences, six objectifs

| Objectif | Exigences |
|---|---|
| Réseau et systèmes sûrs | 1. Contrôles réseau ; 2. Configurations sûres |
| Protection des données | 3. Données stockées ; 4. Chiffrement en transit sur réseaux ouverts |
| Gestion des vulnérabilités | 5. Logiciels malveillants ; 6. Développement et correctifs |
| Contrôle d'accès | 7. Besoin d'en connaître ; 8. Identification et authentification ; 9. Accès physique |
| Surveillance et tests | 10. Journaux ; 11. Tests réguliers |
| Politique | 12. Organisation et politique de sécurité |

À la différence d'ISO 27001, la norme est précise. Elle fixe des fréquences et des valeurs. On la respecte ou non. Une approche personnalisée existe pour les organisations mûres, à condition de démontrer que l'objectif est atteint.

## 62.4 Réduire le périmètre, la seule vraie stratégie

Le coût dépend du nombre de systèmes qui touchent les cartes. La meilleure mesure consiste à ne pas les toucher.

La boutique redirige ses clients vers la page de paiement d'un prestataire spécialisé. Le numéro n'entre jamais chez elle. Elle remplit alors un questionnaire court au lieu d'un long. Une société qui a besoin de débiter régulièrement utilise un **jeton** fourni par le prestataire : une suite de caractères sans valeur ailleurs.

Il reste un point de vigilance. Même quand le paiement est délégué, la page du marchand peut être piégée par un script malveillant qui copie la saisie. C'est l'attaque dite de *skimming*. La version 4 demande donc de maîtriser les scripts des pages de paiement et de détecter leurs modifications, selon le mode d'intégration choisi.

## 62.5 Prouver

Selon le volume et la demande de la banque, on remplit un **questionnaire d'auto-évaluation**, dont il existe plusieurs modèles, ou l'on fait réaliser un **rapport de conformité** par un évaluateur agréé. Dans les deux cas, on signe une **attestation de conformité**. Des analyses de vulnérabilités externes trimestrielles, menées par un prestataire agréé, s'ajoutent pour beaucoup de configurations.

Choisir le mauvais questionnaire est l'erreur la plus fréquente. On prend le plus court, et l'on certifie ainsi une situation qui n'est pas la sienne. La banque encaisseuse tranche en cas de doute, et sa réponse écrite se conserve.

[^c62-pci]: PCI SSC, [Just Published: PCI DSS v4.0.1](https://blog.pcisecuritystandards.org/just-published-pci-dss-v4-0-1) et [appel à commentaires de juin 2026](https://www.pcisecuritystandards.org/rfc_instructions_pci-dss-v4-0-1-june2026/).
