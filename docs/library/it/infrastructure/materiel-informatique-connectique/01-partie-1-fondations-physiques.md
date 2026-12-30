---
title: Partie 1 — Fondations physiques
source: IT/06 Infrastructure & architecture/Matériel/Matériel informatique & connectique.md
note: Matériel informatique & connectique
up:
- - Matériel informatique & connectique
  - index.md
---

Deux fondations viennent avant tout équipement. Sans elles, on confond l'énergie et les données, et l'on croit qu'une prise identique garantit une fonction identique.

## 1. Électricité, signal et énergie

### Les trois grandeurs, par l'analogie de l'eau

Imaginez un tuyau d'arrosage. La **tension**, mesurée en volts (V), correspond à la *pression* de l'eau. Le **courant**, mesuré en ampères (A), correspond au *débit*, c'est-à-dire à la quantité qui passe. La **puissance**, mesurée en watts (W), est le *travail fourni* : ce que l'eau peut faire tourner à l'arrivée.

Une seule relation les unit, et elle mérite d'être retenue :

```text
Puissance (W) = Tension (V) × Courant (A)
```


Un chargeur qui délivre 20 V sous 5 A fournit donc 100 W. Pour obtenir plus de puissance, on peut augmenter le courant ou la tension. Or c'est le courant qui échauffe les câbles : pour un même câble, doubler le courant multiplie par quatre la chaleur perdue. On préfère donc monter la tension. C'est le choix de l'USB Power Delivery, qui grimpe jusqu'à 48 V pour atteindre 240 W avec 5 A seulement. Le réseau électrique suit le même raisonnement avec ses lignes à haute tension.

### AC vs DC

La prise murale fournit du **courant alternatif**, noté AC : 230 V et 50 Hz en Europe. Il change sans cesse de sens, cinquante cycles par seconde. L'électronique, elle, a besoin de **courant continu**, noté DC, qui circule toujours dans le même sens.

Un chargeur ou une alimentation sert donc d'intermédiaire : il convertit l'alternatif en continu et abaisse la tension. Cette conversion n'est jamais parfaite. Une petite partie de l'énergie part en chaleur, ce qui explique le bloc tiède au bout du câble.

### Pourquoi une puissance annoncée est un plafond, jamais une dose imposée

C'est l'un des malentendus les plus répandus. Un chargeur annonce une puissance *maximale*. L'appareil demande ce dont il a besoin, les deux négocient, et le chargeur fournit dans la limite de ce qu'il sait faire. Un téléphone qui n'accepte que 18 W ne tirera que 18 W d'un chargeur de 100 W, sans aucun danger.

**Erreur fréquente.** « Mon chargeur est trop puissant, il va griller mon téléphone. » C'est faux, pour un chargeur conforme. Le vrai danger vient des chargeurs contrefaits, mal isolés ou mal régulés, quelle que soit la puissance imprimée dessus. Une nuance existe pour les anciens blocs à tension fixe, avec leur fiche ronde : ceux-là ne négocient pas, et la tension doit correspondre exactement à celle de l'appareil. Le courant, lui, peut être supérieur.

Ce principe du plafond reviendra avec l'USB-C au [chapitre 28](07-partie-7-usb-thunderbolt-et-peripheriques.md#28-usb-c-usb4-et-usb-power-delivery), et même avec la voiture électrique au [chapitre 41](10-partie-10-energie-chargeurs-batteries-protection.md#41-charge-des-vehicules-electriques).

### Signal : analogique vs numérique

Un câble peut transporter de l'énergie, un signal analogique, un signal numérique, ou plusieurs à la fois.

Un signal **analogique** varie de façon continue, comme une vague. Il se dégrade *progressivement* : plus le câble est long ou perturbé, plus l'image devient floue ou le son bruité. Le VGA et la prise jack fonctionnent ainsi.

Un signal **numérique** transporte des 0 et des 1. Tant que le récepteur les distingue, l'information arrive intacte. Au-delà d'un certain seuil, elle se perd d'un coup : l'image scintille, se coupe ou disparaît. HDMI, DisplayPort, USB et Ethernet se comportent ainsi.

Cette différence est un véritable outil de diagnostic. Une image *floue* oriente vers un signal analogique dégradé, ou vers un mauvais réglage de résolution. Une image parfaite qui *décroche* par moments oriente vers une liaison numérique à la limite de ce qu'elle peut tenir. Elle réfute aussi un argument de vente courant : un câble HDMI hors de prix ne donnera pas de « plus belles couleurs » qu'un câble certifié ordinaire. Il transmet, ou il ne transmet pas.

### Le vocabulaire qui revient partout

Le **débit**, ou bande passante, est le volume de données transmis par seconde. Il s'exprime en *bits* : Mb/s ou Gb/s. Les fichiers, eux, se mesurent en *octets*, et un octet vaut 8 bits. Une ligne à 1 Gb/s transporte donc au mieux 125 Mo par seconde. Ce facteur 8 trompe tout le monde un jour ou l'autre.

La **latence** est le délai avant que la donnée arrive. Elle est indépendante du débit. Un camion rempli de disques durs a un débit énorme et une latence d'une journée. La visioconférence, le jeu et l'audio en direct souffrent surtout de la latence.

Les **interférences** sont des perturbations électromagnétiques qui dégradent un signal mal protégé. Le **blindage** est l'enveloppe métallique qui l'en protège. Nous le retrouverons avec les câbles réseau, au [chapitre 34](09-partie-9-reseau-physique-et-telecom.md#34-rj45-ethernet-et-categories-de-cables).

## 2. Connecteur, câble, protocole : la distinction fondatrice

C'est le chapitre clé du cours. Trois choses y sont séparées, que le langage courant confond en permanence.

| Notion | Ce que c'est | La question à poser |
|---|---|---|
| **Connecteur** | La forme physique de la prise | Est-ce que ça rentre ? |
| **Câble** | Les fils, et ce qu'ils savent *réellement* transporter | Est-ce que ça transporte ce dont j'ai besoin ? |
| **Protocole** | Les règles que suivent les deux appareils | Est-ce qu'ils se comprennent ? |

Prenez l'**USB-C**. C'est un connecteur, une petite forme ovale et réversible, et rien d'autre. **USB 3.2** et **USB4** sont des protocoles de transmission. **Thunderbolt** est un autre protocole, qui *emprunte* la même forme. **HDMI** désigne à la fois une prise et un protocole, ce qui entretient la confusion. Quant au réseau filaire, on y branche une prise **RJ45** dans laquelle circule le protocole **Ethernet**.

Deux câbles USB-C d'apparence identique peuvent donc n'avoir presque rien en commun. L'un transmet 80 Gb/s, une image en 8K et 240 W. L'autre ne sait que charger un téléphone, lentement. Le connecteur est une promesse de *forme*, jamais une promesse de *fonction*.

```mermaid
flowchart LR
  A["Appareil A<br/>et son port"] --> C["Câble"] --> B["Appareil B<br/>et son port"]
  C -.-> R["La liaison retient le minimum<br/>commun aux trois"]
```


**Cas concret.** « J'ai branché mon écran sur le port USB-C du PC avec un câble USB-C, et je n'ai pas d'image. » Trois causes sont possibles, et toutes relèvent de ce chapitre. Le *câble* ne transporte pas la vidéo. Le *port* de l'ordinateur ne sait pas en sortir. Ou le *protocole* attendu par l'écran n'est pas pris en charge. La forme identique masquait trois incompatibilités.

> **À retenir.** Quand quelque chose « rentre mais ne marche pas », ne cherchez pas une panne. Posez les trois questions dans l'ordre : la prise, le câble, le protocole. Tout le reste du cours, de la vidéo au réseau en passant par l'énergie, est une déclinaison de ce tableau.
