---
title: Chapitre 32 — Paiements, traçabilité financière et cryptomonnaies
source: Cyber/01 CTI & renseignement/OPSEC/OPSEC & privacy.md
note: OPSEC & privacy
up:
- - OPSEC & privacy
  - ../index.md
- - Partie 6 — Communications, comptes et données
  - index.md
---

> **Cadre éditorial préalable** : ce chapitre est strictement éducatif et défensif. Il ne couvre pas le blanchiment, l’évasion fiscale, le contournement KYC ou la dissimulation d’origine illicite. Il aide à comprendre la traçabilité financière pour mieux protéger sa vie privée légitime, exercer sa liberté d’expression journalistique, ou se prémunir contre un harceleur exploitant tes traces de paiement.

## 32.1 Pourquoi le paiement est une fuite massive

Chaque transaction révèle :

- L’achat (objet, montant, lieu, heure).
- Le compte source (ton identité bancaire).
- Le compte destinataire (commerce, identité).
- Le contexte (carte fidélité ?, code postal, IP en ligne).

Agrégés, les paiements dessinent ta vie : où tu vis, où tu travailles, ce que tu manges, qui tu fréquentes, quelles consultations médicales tu as, quelles opinions tu soutiens (dons), quels médias tu consommes.

Les **banques** voient tout. Les **réseaux de paiement** (Visa, Mastercard) voient le commerçant, le montant et la date, pas le détail du panier. Les **agrégateurs** (Plaid, Tink) voient l’historique des comptes que tu leur ouvres. Les **commerçants** voient leurs achats, certains revendent.

## 32.2 Cartes et virements SEPA

- **Carte bancaire** : tracée intégralement, ta banque conserve l’historique.
- **Virement SEPA** : motif libre, transmis au destinataire et conservé des années. Rester neutre. Depuis octobre 2025, la banque vérifie que le **nom** du bénéficiaire correspond à l’IBAN : bonne protection contre la fraude, mais l’opération peut aussi confirmer à qui appartient un IBAN.
- **Prélèvement automatique** : récurrence de fait, signale une relation contractuelle.

## 32.3 Cartes virtuelles

- **Revolut, N26, Lydia, Boursorama** : cartes virtuelles à usage unique ou jetables.
- **Privacy.com** (US) : cartes virtuelles à plafond, expirables.
- **Apple Pay / Google Wallet** : le commerçant reçoit un numéro de substitution, pas celui de ta carte.

**Avantages** : limite la traçabilité commerciale, isole les fuites en cas de compromission du commerçant.
**Limites** : le fournisseur de la carte (Revolut, etc.) voit tout. Tu déplaces la confiance, tu ne l’élimines pas.

## 32.4 Cartes prépayées et cash en France/UE

Une carte prépayée anonyme n’est possible dans l’UE que pour de petits montants : 150 € au maximum en magasin, 50 € en ligne (5e directive antiblanchiment). Le règlement (UE) 2024/1624, applicable le **10 juillet 2027**, va plus loin : plafond européen de 10 000 € pour les paiements professionnels en espèces, vérification d’identité pour les opérations occasionnelles en espèces dès 3 000 €, et interdiction faite aux plateformes de tenir des comptes anonymes ou de proposer des cryptomonnaies à anonymat renforcé[^amlr].

**Cash** : retrouve une valeur stratégique pour des achats que tu ne veux pas tracés. Limites légales : en France, un paiement en espèces à un professionnel est plafonné à 1 000 € pour un résident fiscal français. Entre particuliers, pas de plafond, mais un écrit est nécessaire au-delà de 1 500 €. Transporter 10 000 € ou plus en franchissant une frontière oblige à une déclaration en douane. Le distributeur, lui, enregistre l’heure, le lieu et ton image : ne pas retirer juste avant, juste à côté.

## 32.5 Cryptomonnaies : Bitcoin et Ethereum sont traçables

**Mythe à déconstruire** : Bitcoin et Ethereum ne sont **PAS** anonymes. Ils sont **pseudonymes**. Toutes les transactions sont publiques sur la blockchain. La société d’analyse Chainalysis et autres construisent des graphes complets liant adresses à identités via :

- Exchanges KYC-ed.
- Heuristiques d’analyse (adresses dépensées ensemble, adresse de monnaie rendue).
- Recoupement avec adresses connues.

**Cas réels** : nombreux ; les autorités américaines tracent quasi quotidiennement des transactions Bitcoin de criminalité.

**Ce qui ne s’efface pas** : la chaîne est publique et permanente. Une adresse anonyme aujourd’hui peut être reliée à toi dans cinq ans, avec tout son historique. Afficher une adresse de don sur une page à ton nom rend ton solde public.

## 32.6 Monero et Zcash

**Monero (XMR)** : confidentialité par défaut via ring signatures, stealth addresses, RingCT. Les transactions ne révèlent ni montant, ni expéditeur, ni destinataire. Les attaques connues reposent surtout sur l’entourage de la transaction : plateforme d’achat, adresse IP, horaires, montants qui entrent et ressortent. La refonte attendue (**FCMP++**, qui remplace les signatures de cercle par une preuve portant sur toute la chaîne) n’était pas activée en octobre 2026. En août et septembre 2025, le groupe Qubic a réuni assez de puissance de calcul pour réorganiser jusqu’à 18 blocs : attendre plus de confirmations pour un montant important.

**Zcash (ZEC)** : confidentialité opt-in via zk-SNARKs (shielded addresses). Si tu utilises les shielded pools, confidentialité forte. Si tu utilises les transparent addresses, traçable comme Bitcoin.

**Limites réglementaires** :

- **MiCA** (Markets in Crypto-Assets) UE entré en vigueur 2024-2025 : les plateformes doivent être agréées ; la période transitoire a pris fin en juillet 2026. À partir du 10 juillet 2027, le règlement antiblanchiment leur interdit les cryptomonnaies à anonymat renforcé. **Détenir** du Monero reste licite.
- **Travel Rule** : dans l’UE, l’identité de l’émetteur et du bénéficiaire accompagne chaque transfert entre plateformes, **sans montant minimal** depuis fin 2024.
- **Delistings** : Monero retiré de Binance pour la plupart des marchés en 2024.

## 32.7 Cadre réglementaire 2025-2026

- **France** : déclaration de comptes crypto à l’étranger (formulaire 3916), imposition des plus-values, vérification d’identité sur les plateformes. Depuis 2026, la directive DAC8 impose aux plateformes de transmettre les opérations de leurs clients au fisc.
- **UE (MiCA)** : régulation harmonisée.
- **Sanctions** : adresses sanctionnées (OFAC US) inutilisables sur les plateformes régulées.
- **Développeurs d’outils de mélange** : aux États-Unis, les deux créateurs de Samourai Wallet ont été condamnés à cinq et quatre ans de prison. Un développeur de Tornado Cash a été condamné sur un chef en 2025 et doit être rejugé en avril 2027 sur les autres. Utiliser ces outils attire l’attention, même pour un usage licite.

## 32.7 bis Le risque physique : quand la richesse se voit

En France, les enlèvements et séquestrations visant des détenteurs de cryptomonnaies et leurs proches ont explosé : 18 procédures en 2024, 67 en 2025, 98 de janvier à mi-novembre 2026, selon le parquet national spécialisé[^cryptorapt]. Les cibles sont repérées par les réseaux sociaux, la presse, l’adresse d’entreprise, et par des **fuites de données** de services du secteur.

La première protection est de **ne pas en parler**, y compris à l’imparfait. Pas de pseudonyme crypto relié au nom, pas de tenue ni d’autocollant, pas de colis de portefeuille matériel à son domicile. L’**adresse du domicile** s’occulte du registre des entreprises (Ch 6), et ne se donne pas aux plateformes au-delà de l’obligation légale.

La deuxième est de **ne pas pouvoir tout transférer seul et sur-le-champ** : signature à plusieurs, délai de retrait, avoirs principaux en un autre lieu. Et de le faire savoir à ses proches, car ce sont souvent les parents, enfants ou conjoints qui sont visés. On **prévient la famille** : mot de passe d’urgence, méfiance envers les faux livreurs, vérification d’identité avant d’ouvrir.

**Pendant** une agression, la vie passe avant l’argent. **Après**, on appelle le 17 ou le 112 immédiatement ; les fonds peuvent parfois être gelés dans les heures qui suivent.

## 32.8 La ligne rouge

Ce cours ne couvre **pas** :

- Le blanchiment d’argent.
- L’évasion fiscale.
- Le contournement délibéré de la procédure KYC.
- L’usage de cryptomonnaies pour dissimuler des activités illicites.

Les trois premiers points et l’usage illicite sont sanctionnés par la loi.

Ce que ce cours couvre :

- Comprendre que tes paiements sont des données personnelles.
- Utiliser des moyens légaux pour limiter ta surface d’exposition financière commerciale (cash, cartes virtuelles, alias).
- Comprendre le cadre des cryptomonnaies pour des cas légitimes (don anonyme à un journaliste, soutien à une ONG dans un pays répressif, paiement d’un VPN par Monero parce que tu ne veux pas que ton VPN sache qui tu es).

## 32.9 Achats sensibles légitimes

Cas où limiter la traçabilité est légitime :

- **Santé** : consultations sensibles (IVG, addiction, santé mentale, IST).
- **Journalisme** : matériel pour mission, frais d’enquête.
- **Sécurité personnelle** : abonnement VPN, achat de matériel sécurité pour victime de violences.
- **Engagement politique** : adhésion partis, dons associatifs (les listes peuvent être indirectement révélées).
- **Recherche** : achat de livres, accès à bases qui révèlent un intérêt sensible.

## 32.10 Don anonyme à un journaliste / ONG

Plusieurs modèles légaux :

- **Cash en personne** : ancien et toujours fonctionnel.
- **Cash par courrier** : Mullvad VPN l’accepte, par exemple, ainsi que certaines ONG. La Poste déconseille l’envoi d’espèces : pas de recours en cas de perte.
- **Cryptomonnaies** : Bitcoin reste traçable à vie. Monero offre une confidentialité par défaut.
- **Intermédiaires** : certaines structures permettent dons anonymisés (fondations).

**Côté bénéficiaire** : une association doit connaître l’origine des dons importants, et le reçu fiscal est nominatif. Un parti ou un candidat français ne peut pas recevoir de don anonyme, sauf petites espèces lors de collectes.

## 32.11 Paiement d’un VPN : le cas Mullvad, NymVPN et AmneziaVPN

Le paiement d’un VPN est une fuite OPSEC souvent ignorée. Si un utilisateur paie son VPN avec sa carte bancaire nominative, le fournisseur VPN ou son prestataire de paiement peut relier l’achat à une identité civile, même si le trafic réseau n’est pas journalisé.

**Mullvad VPN** est particulièrement intéressant sur ce point : le service utilise des comptes numérotés sans email et accepte le paiement en cash par courrier ainsi qu’en Monero. C’est l’une des approches les plus cohérentes pour réduire le lien entre identité civile, paiement et usage du VPN.

**NymVPN** met en avant une logique de paiement unlinkable via mécanismes zero-knowledge et accepte plusieurs cryptomonnaies. C’est cohérent avec son objectif général : réduire non seulement l’exposition IP, mais aussi les liens entre paiement, compte et usage réseau.

**AmneziaVPN** dépend du mode d’usage. Avec Amnezia Premium, l’utilisateur reste dans un modèle de fournisseur VPN classique. Avec Amnezia self-hosted, le paiement du VPN disparaît en partie, mais il est remplacé par le paiement du VPS. La fuite OPSEC peut donc simplement se déplacer vers l’hébergeur du serveur.

**Règle pratique** : pour un VPN privacy, le paiement doit être pensé comme une métadonnée sensible. Un VPN payé par carte bancaire nominative reste utile contre le FAI, mais il n’offre pas la même séparation qu’un compte payé en cash ou via une méthode mieux compartimentée.

-----

> 🟦 **Capstone 3 — Auditer et durcir une chaîne source-journaliste**
>
> **Scénario** : Tu es journaliste. Une source potentielle veut entrer en contact pour transmettre des documents sensibles concernant un dossier de corruption. Tu n’as jamais communiqué avec elle. Comment structures-tu la chaîne complète, de la prise de contact à l’archivage des documents, en mobilisant les chapitres précédents ?
>
> **Procédure attendue** :
>
> 1. **Avant tout contact** : avoir un canal public annonçant comment te joindre confidentiellement (Ch 28). Publié sur ton site, redirigé depuis tes profils.
> 1. **Premier contact** : la source utilise ton canal annoncé, **jamais depuis son travail**. Idéal : SimpleX, Signal par nom d’utilisateur, ou SecureDrop/GlobaLeaks si ta rédaction en a un. Mauvais : ton e-mail professionnel public.
> 1. **Vérification d’identité** : avant de continuer, vérification mutuelle. Toi : preuve que tu es bien la journaliste annoncée (clé PGP signée, présence publique cohérente). La source : tu ne peux pas vérifier qu’elle est qui elle dit, mais tu peux évaluer la plausibilité (cohérence du récit, accès à des éléments non publics, recoupements).
> 1. **Canal stable** : après prise de contact, établir un canal pérenne. Signal avec usernames ou SimpleX. Comparer le code de sécurité en personne ou par un autre canal. Des deux côtés : notifications sans contenu, messages éphémères, aucun ordinateur relié, aucune sauvegarde.
> 1. **Compartimentation** : appareil dédié pour cette enquête (Ch 9, Ch 15). Pas ton téléphone perso. GrapheneOS sur Pixel ou iPhone séparé.
> 1. **Réception des documents** : par OnionShare, ou par la messagerie elle-même. Demander à la source **combien de personnes ont eu accès** au document : c’est elle qui court le risque. Téléchargement dans environnement isolé (Tails ou dispVM Qubes).
> 1. **Vérification d’intégrité** : hash SHA-256 confirmé par la source hors bande.
> 1. **Sas de purification** : passage par Dangerzone pour les PDF. Nettoyage des métadonnées avec MAT2 ou ExifTool sur les autres formats.
> 1. **Archivage chiffré** : conteneur VeraCrypt sur disque externe. Stocké physiquement en coffre ou lieu sûr. Sauvegarde redondante dans cloud E2EE (Proton Drive).
> 1. **Audit avant publication** : ne publier l’original que si c’est indispensable ; sinon retaper ou citer. Dangerzone pour les PDF, MAT2 pour le reste. Le caviardage est destructif. Vérification finale en environnement isolé.
> 1. **Communication post-publication** : préparation d’un canal pour suite (la source peut avoir besoin de soutien juridique, de mise à l’abri ; cf. lanceurs d’alerte Ch 37).
>
> **Léa et Karim, fil rouge** : application complète de cette procédure sur trois mois. Karim transmet par paquets successifs. Chaque paquet suit le workflow. Trois mois après le premier contact, l’enquête est solidifiée, prête à publication. Cf. cas A en fin de cours.

[^amlr]: [Règlement (UE) 2024/1624](https://eur-lex.europa.eu/eli/reg/2024/1624/oj), articles 19, 79 et 80.
[^cryptorapt]: Cryptoactu, [Crypto-rapts : bilan judiciaire](https://cryptoactu.com/crypto-rapts-bilan-judiciaire/), 2026, chiffres du Parquet national anti-criminalité organisée.

-----
