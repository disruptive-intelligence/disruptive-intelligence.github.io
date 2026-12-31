---
title: Chapitre 44 — BEC, fraude au fournisseur et réseaux de mules
source: Cyber/02 OSINT/Finance & cryptoactifs/FININT — investigation financière.md
note: FININT — investigation financière
up:
- - FININT — investigation financière
  - ../index.md
- - Partie VII — Typologies de criminalité financière
  - index.md
---

## Objectif du chapitre

Comprendre les **fraudes au virement** modernes : Business Email Compromise (BEC), fraude au changement d’IBAN, fraude au président, et le rôle des **réseaux de mules** dans le cashout.

## Le concept

**BEC (Business Email Compromise)** : famille d’attaques où un attaquant prend le contrôle (réel ou simulé) d’une adresse email professionnelle pour détourner un paiement. Variantes principales :

- **Fraude au président (CEO fraud)** : un faux email d’un dirigeant demande un virement urgent et confidentiel à un collaborateur des finances.
- **Fraude au changement d’IBAN** : un fournisseur légitime semble écrire à son client pour signaler un changement d’IBAN. Le client paie sur le nouveau RIB — au fraudeur.
- **Fraude au faux client** : un faux client semble passer commande, demande livraison, puis disparaît sans payer (à la marge du BEC, mais souvent traité ensemble).
- **Fraude à l’avocat** : un faux avocat ou notaire demande un virement urgent dans le cadre d’une fausse transaction.
- **Vendor email compromise** : compromission réelle de la boîte email d’un fournisseur, exploitée pour rediriger les paiements.

**Réseau de mules.** Les fonds détournés transitent par des comptes de personnes physiques (mules) avant cashout. Les mules sont :

- **Recrutées** via fausses offres d’emploi (« assistant financier », « agent de transfert »), réseaux sociaux, applications de rencontre, sites de petites annonces.
- **Volontaires** (rémunérées) ou **involontaires** (manipulées par phishing ou romance scam).
- **Utilisées** pour recevoir un virement frauduleux, retirer en cash ou retransférer vers le réseau, en quelques heures.

## L’utilité opérationnelle

Le BEC est un volet majeur de la fraude moderne. Pour la victime (PME, ETI, grand groupe), les pertes sont fréquemment de 50 K€ à plusieurs millions. La récupération dépend de la rapidité du gel — typiquement quelques heures.

## Méthode — détection et réponse

**En prévention** (au-delà du périmètre FININT pur) : double signature obligatoire pour les virements significatifs, validation par téléphone d’un changement d’IBAN, formation des équipes finances, vérifications techniques (SPF, DKIM, DMARC sur les emails).

**En détection** :

- Virement vers IBAN nouveau, montant inhabituel, libellé urgent.
- Demandes en dehors des heures ouvrées.
- Discrépance entre nom du bénéficiaire affiché et titulaire réel du compte (la **Verification of Payee** — VOP — est obligatoire pour les PSP de la zone euro depuis le **9 octobre 2025**, avec le règlement sur les paiements instantanés ; elle le sera pour les PSP hors zone euro en **juillet 2027**).
- Activité immédiate de fractionnement et de cashout sur le compte bénéficiaire.

**En réaction** (essentielle, urgente) :

- **Contact immédiat** avec la banque émettrice pour gel (fenêtre quasi-nulle en SCT Inst).
- **Plainte** auprès de la police, de la gendarmerie ou du procureur. En France, le téléservice THESEE est réservé aux particuliers victimes d’escroqueries en ligne ; une entreprise passe par la plainte classique. PHAROS sert à signaler des contenus illicites, et 17Cyber à obtenir un diagnostic et une orientation.[^thesee]
- **Coopération internationale** via CRF (signalement urgent à TRACFIN qui peut activer FIU.NET pour les comptes destinataires européens).
- **Volet crypto** si conversion crypto : renvoi vers OSINT Crypto pour le traçage on-chain.

## Mini-walkthrough

Une PME française reçoit, le mardi 14h32, un email semblant venir de son fournisseur habituel, demandant le paiement d’une facture sur un nouvel IBAN espagnol. Le directeur financier paie 215 K€ via SCT Inst.

À 14h35-14h41 : le compte espagnol fractionne en 5 virements vers PT et LT.
À 16h12 : conversion USDT sur exchange.
À 18h45 : sortie vers wallet auto-géré.

La PME découvre la fraude le mercredi matin (le vrai fournisseur appelle pour réclamer le paiement). Délai : 18+ heures. Fenêtre de gel : pratiquement fermée pour la portion crypto. Pour les comptes PT et LT, gel possible si rapidité d’action de la CRF.

Bilan typique : récupération de 20 à 40 % du montant si action rapide ; recouvrement total très rare.

## Les trente premières minutes

Une entreprise vient de découvrir un virement frauduleux. L’enquête peut attendre, pas la banque. Il faut appeler le service fraude, donner le montant, l’heure, l’IBAN et la référence, puis demander le rappel des fonds et l’alerte de la banque destinataire. On confirme par écrit. Pendant ce temps, une autre personne conserve les messages originaux et vérifie si une boîte aux lettres reste compromise. La plainte suit immédiatement ; elle donne aux établissements et aux enquêteurs un cadre pour agir.

Ne supprimez pas le faux message et ne le transférez pas simplement à dix collègues. Le fichier d’origine contient des en-têtes utiles, que certains transferts effacent. N’écrivez pas non plus au fraudeur pour lui dire qu’il est découvert. Tant qu’il attend un second paiement, il peut laisser le premier quelques heures de plus sur le compte.

![Barres : investissement 8,6 milliards, BEC 3 milliards, faux support 2,1 milliards de dollars](../../../../assets/finint-investigation-financiere-ic3-top5-pertes.webp)

*Les cinq fraudes les plus coûteuses déclarées au FBI en 2025. Le BEC est deuxième. Graphique : FBI, [rapport IC3 2025](https://www.ic3.gov/AnnualReport/Reports/2025_IC3Report.pdf), page 9 (recadré).*

## Ce que la vérification du bénéficiaire change

Depuis octobre 2025, la banque compare le nom saisi et celui du titulaire du compte avant le virement. Elle indique une correspondance, une ressemblance ou une différence. Le contrôle arrête plusieurs pièges, à condition que la personne lise l’avertissement. Le fraudeur peut prétendre que « la filiale porte un autre nom » ou ouvrir un compte au nom d’une société presque identique. Dans beaucoup d’entreprises, les paiements envoyés par lots peuvent aussi être exemptés de ce contrôle à leur demande.

La procédure humaine demeure donc indispensable. Tout changement de coordonnées est confirmé par téléphone, avec un numéro **déjà connu**, par une personne qui n’a pas préparé le paiement. Une voix ressemblante ou une visioconférence ne remplacent pas ce rappel, puisqu’elles peuvent être imitées.

## La mule n’est pas toujours celle que l’on croit

Le titulaire du compte peut être payé, manipulé ou totalement ignorant de l’opération, si son identité a été volée. Son interrogatoire et ses messages décideront de son rôle. Pour l’analyste, le plus intéressant se trouve souvent au-dessus : la même annonce de recrutement, le même appareil ou le même destinataire apparaissent dans plusieurs dossiers. On passe alors d’une victime isolée à une organisation.

## Erreurs fréquentes

- **Sous-estimer la vitesse.** Les fraudeurs exploitent la non-réversibilité de SCT Inst.
- **Croire que la victime est forcément négligente.** Beaucoup de BEC sont sophistiqués (compromission réelle d’email, manipulation contextuelle).
- **Ignorer le réseau de mules** : sans elles, le cashout est plus difficile. Identifier la mule peut conduire au recruteur.

## Limites

Le BEC est rapide ; la coopération internationale est plus lente. La récupération totale est rare. Le travail FININT vise souvent à **identifier le réseau** (mules, recruteurs, organisateurs) pour démanteler, plus qu’à récupérer les fonds.

## Lien avec le fil rouge

> **CLEARFLOW — Branche BEC limitée**
> 
> Une des entrées du dossier Haddad inclut un BEC : 215 K€ détournés d’une PME française vers le compte d’une SAS du réseau Haddad. La piste mule semble présente — la SAS pouvait être utilisée comme étape de layering pour des fonds frauduleux d’origine externe au réseau lui-même. Cette branche est secondaire dans le dossier mais documente que le réseau a pu fonctionner comme **infrastructure de service** pour des fraudes externes.

## Points clés à retenir

- BEC = famille de fraudes au virement par compromission ou simulation d’email.
- SCT Inst rend le gel quasi impossible.
- Réseaux de mules : volontaires ou involontaires, recrutées en ligne.
- Réaction : rapidité critique, coopération CRF, renvoi crypto si pertinent.

-----

[^thesee]: Service Public, [arnaques sur internet : THESEE, PHAROS](https://www.service-public.gouv.fr/particuliers/vosdroits/N31138) ; Cybermalveillance.gouv.fr, [fiche réflexe sur la fraude au virement](https://www.cybermalveillance.gouv.fr/medias/2023/05/240208_FicheReflexe_FraudeVirement.pdf).
