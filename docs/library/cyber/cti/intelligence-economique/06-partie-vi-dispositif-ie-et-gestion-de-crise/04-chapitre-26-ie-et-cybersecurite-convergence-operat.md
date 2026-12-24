---
title: 'Chapitre 26 — IE et cybersécurité : convergence opérationnelle'
source: Cyber/01 CTI & renseignement/Influence & intelligence économique/Intelligence économique.md
note: Intelligence économique
up:
- - Intelligence économique
  - ../index.md
- - Partie VI — Dispositif IE et gestion de crise
  - index.md
---

*Ce chapitre fait le pont explicite entre l'IE et la cybersécurité — la convergence que la plupart des organisations cloisonnent mais qui est critique.*

## 26.1 Quand une cyberattaque est un acte de guerre économique

Une APT n'est pas seulement un incident informatique : c'est souvent l'expression d'une stratégie industrielle. Un groupe lié à un État qui vise la R&D de NovaTech cherche à rattraper un retard technologique.

- **Le RSSI** traite les conséquences techniques : quels systèmes, comment éradiquer.
- **Le directeur IE** traite les conséquences stratégiques : qu'est-ce qui a fuité, quel effet sur la compétitivité, faut-il prévenir le SISSE et la DGSI, faut-il revoir la stratégie de brevets ?

Sans cette double lecture, la réponse est incomplète.

**Le choix de la cible informe sur le commanditaire.** Une intrusion qui ignore les données bancaires et copie les plans d'essai n'est pas un rançongiciel raté.

## 26.2 Quand une fuite cyber devient un sujet IE

Une exfiltration détectée par le SOC déclenche une enquête forensique (cours SOC et Forensic). Elle déclenche aussi une enquête IE :

1. **Valeur** : ces données sont-elles dans la carte du patrimoine (Ch.10) ?
2. **Auteur probable et but** : ce que dit le renseignement sur la menace (cours CTI).
3. **Destination** : surveiller les dépôts de brevets et les produits concurrents pendant deux à trois ans (Ch.16). L'effet d'un vol se voit tard.
4. **Propriété industrielle** : déposer vite ce qui peut encore l'être (Ch.13).
5. **État** : SISSE, DGSI ou DRSD.
6. **Communication** : être prêt si la fuite devient publique (Ch.21).

**Et si des données personnelles sont touchées** : notification à la CNIL sous 72 heures.

## 26.3 Quand influence et cyber se combinent

Voler puis publier (*hack-and-leak*) est un mode opératoire courant.

- **États** : piratage du parti démocrate américain en 2016, « Macron Leaks » en 2017.
- **Criminels** : les groupes de rançongiciel publient les fichiers volés pour faire pression. La fuite de prix et de contrats profite alors à tous les concurrents, sans qu'ils aient rien demandé.
- **Guerre économique** : des documents internes « révélés » par un relais complaisant.

**Le piège : le vrai mélangé au faux.** Quelques documents falsifiés glissés parmi des milliers d'authentiques. L'entreprise qui répond « tout est faux » est démentie ; celle qui répond « tout est vrai » valide le faux. Il faut pouvoir **comparer avec l'original**, donc avoir gardé des copies intègres.

- Le RSSI gère les systèmes, la cellule IE gère l'information et la réputation.
- Les deux partagent **une seule chronologie** et une seule communication.

## 26.4 L'articulation concrète IE-cyber dans l'organisation

Le directeur IE et le RSSI se parlent chaque mois, pas seulement en crise.

```mermaid
flowchart LR
    IE["IE<br/>qu'est-ce qui<br/>a de la valeur ?"] -- "carte du<br/>patrimoine" --> SOC["SOC<br/>surveillance<br/>renforcée"]
    CTI["CTI<br/>qui nous vise,<br/>comment ?"] -- "acteurs,<br/>intentions" --> IE
    SOC -- "alertes" --> IR["Réponse<br/>à incident"]
    IR -- "données volées,<br/>TTP" --> IE
```


- **La CTI alimente l'IE** : qui nous cible, et pourquoi maintenant.
- **L'IE alimente le SOC** : quels actifs surveiller d'abord. Un SOC qui ignore où sont les données vitales surveille tout avec la même attention, donc mal.
- **La réponse à incident alimente l'IE** : ce qui a été pris dit ce que l'adversaire cherchait.
- **L'IE prévient la cybersécurité des événements à risque** : salon, négociation, dépôt de brevet, conflit social. Les attaques suivent le calendrier des affaires.

---
