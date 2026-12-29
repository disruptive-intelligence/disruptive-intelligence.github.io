---
title: Chapitre 16 — Faux support technique et faux conseillers
source: Cyber/11 Concepts/Au quotidien/Cybersécurité du quotidien.md
note: Cybersécurité du quotidien
up:
- - Cybersécurité du quotidien
  - ../index.md
- - Partie IV — Communications, arnaques et ingénierie sociale
  - index.md
---

Les deux arnaques de ce chapitre ont un point commun qui les rend redoutables : **quelqu'un vous parle**. Un message se relit, un site se vérifie, mais une voix calme et compétente au téléphone laisse peu de place au doute. L'escroc répond à vos objections, vous rassure, et ne vous laisse jamais raccrocher.

## 16.1 Le faux support technique

Le **faux support technique** commence par une page qui bloque l'écran (« ALERTE VIRUS ! VOTRE ORDINATEUR EST INFECTÉ ! APPELEZ IMMÉDIATEMENT LE 01 XX XX XX XX »), parfois avec une sirène, ou par un appel prétendant venir de Microsoft, d'Apple ou du fournisseur d'accès. Rien n'est infecté : c'est une simple page web en plein écran.

Le « technicien » demande de prendre le contrôle à distance, avec AnyDesk, TeamViewer ou un partage d'écran. Il montre alors des journaux tout à fait normaux comme s'ils prouvaient une infection, simule des « réparations », et demande un paiement. Pendant ce temps, il peut fouiller les documents, installer un accès permanent ou ouvrir votre banque. La facture n'est pas toujours le plus coûteux.

![Mémo officiel sur les faux supports techniques : escroquerie, but, technique et réactions conseillées](../../../../assets/cybersecurite-du-quotidien-memo-faux-support.webp)

*Mémo « Les faux supports techniques ». Source : [Cybermalveillance.gouv.fr](https://www.cybermalveillance.gouv.fr/tous-nos-contenus/kit-de-sensibilisation), [Licence ouverte 2.0](https://www.etalab.gouv.fr/licence-ouverte-open-licence/).*

**Que faire devant l'écran bloqué ?** Fermer le navigateur : Alt+F4, ou Ctrl+Maj+Échap puis fin de tâche ; sur Mac, Cmd+Option+Échap. Au redémarrage, ne pas restaurer les onglets, sinon la page revient. Ne JAMAIS appeler le numéro affiché, et ne JAMAIS donner la main à quelqu'un qui vous a contacté. Microsoft, Apple, Google ou votre fournisseur d'accès n'appellent pas pour signaler un virus.

**Et si vous avez déjà donné la main ?** Couper Internet, désinstaller l'outil, changer les mots de passe depuis un autre appareil, prévenir la banque, et garder les preuves de paiement.

## 16.2 Le faux conseiller bancaire

Le **faux conseiller bancaire** connaît votre nom, votre banque, parfois votre IBAN ou la fin de votre carte. Ces données viennent d'une fuite, ou d'un faux SMS de colis rempli quelques jours plus tôt. Il vous appelle pour « confirmer » un virement suspect ou « bloquer une opération frauduleuse ».

Votre téléphone affiche parfois le vrai numéro de la banque, falsifié (*spoofing*). Les opérateurs doivent maintenant authentifier les numéros, et masquer les mobiles français non authentifiés venant de l'étranger.[^q16-arcep] Cela réduit la fraude sans la supprimer : **un numéro affiché n'est jamais une preuve**.

Le **mécanisme** : le faux conseiller a initié lui-même une opération frauduleuse sur le compte de la victime (virement, ajout de bénéficiaire, achat, paiement mobile). Votre banque vous demande alors, normalement, de valider. Il vous fait croire que cette validation sert à **annuler** la fraude, alors que c'est elle qui l'autorise. La victime valide elle-même la fraude en croyant la bloquer. Tout le système de sécurité de la banque a fonctionné ; c'est son sens qui a été retourné.

**La fraude en un schéma** :

```mermaid
flowchart TD
    A["Vos données ont fuité<br/>ou faux SMS de colis"] --> B["Appel : « service fraude »<br/>numéro de la banque affiché"]
    B --> C["L'escroc lance lui-même<br/>un paiement ou un virement"]
    C --> D["Votre application demande<br/>de valider"]
    D -->|"« validez pour annuler »"| E["L'argent part"]
    B -->|"je raccroche et je rappelle"| S["Fraude arrêtée"]
    D -->|"je lis le montant<br/>et le bénéficiaire, je refuse"| S
```


Plusieurs **variantes** se développent. Dans celle du **faux coursier**, on vous demande de placer votre carte dans une enveloppe, qu'un coursier passera récupérer « pour analyse ». Il repart avec la carte, et vous avez donné le code au téléphone. La Banque de France signale une hausse nette de cette fraude.[^q16-osmp]

Le **« compte de sécurité »** consiste à vous faire transférer votre argent sur un autre compte « le temps de l'enquête ». Ce compte n'existe pas : aucune banque ne met votre argent à l'abri de cette façon. La **carte approchée du téléphone** est décrite au Ch.12.3. Enfin, un **faux policier** ou un faux agent de la Banque de France prend parfois le relais, uniquement pour rassurer. Une deuxième voix qui confirme la première donne une impression de sérieux, alors qu'elle appartient à la même équipe.

## 16.3 Le réflexe absolu

Le **réflexe absolu** : ne JAMAIS donner un code reçu à quelqu'un qui appelle — jamais, sous aucun prétexte, quelle que soit la raison invoquée — et **ne jamais remettre sa carte à qui que ce soit**, même coupée en deux. **Raccrocher et rappeler le numéro officiel** (celui au dos de la carte bancaire ou sur le site officiel de la banque). Un vrai conseiller bancaire ne demandera JAMAIS un code SMS par téléphone, ne demandera JAMAIS de valider une opération pendant un appel, et comprendra parfaitement que vous raccrochiez pour rappeler. Celui qui insiste pour vous garder en ligne vient de se trahir.

Un second réflexe rattrape le premier si l'on s'est laissé entraîner : **lire** ce que l'application demande de valider. « Ajouter un bénéficiaire » ou « Payer 1 200 € » n'est pas une annulation, quoi qu'en dise la voix au téléphone. L'écran de la banque dit la vérité ; l'appelant ne fait que la commenter.

## 16.4 Si vous avez validé

On s'en rend souvent compte dans les minutes qui suivent, avec un mélange de honte et d'incrédulité. C'est le moment d'agir vite, sans s'accabler :

1. Appeler la banque **immédiatement** : un virement peut parfois être rappelé, surtout dans les premières heures.
2. Contester par écrit et déposer plainte (cf. Ch.44).
3. **Ne pas accepter trop vite un refus de remboursement** : c'est à la banque de prouver une négligence grave. La Cour de cassation l'a écartée pour un client trompé par un numéro de banque falsifié, tout en demandant aux juges d'examiner si les messages reçus auraient dû éveiller les soupçons (cf. Ch.17.2).

[^q16-arcep]: Arcep, [Usurpation de numéro de téléphone : que dois-je faire ?](https://www.arcep.fr/mes-demarches-et-services/consommateurs/fiches-pratiques/usurpation-de-numero-de-telephone-fixe-ou-mobile-que-dois-je-faire.html)
[^q16-osmp]: Observatoire de la sécurité des moyens de paiement, [Rapport annuel 2025](https://www.banque-france.fr/system/files/2026-09/Rapport_2025_de_l_OSMP.pdf), septembre 2026.

---

<a id="chapitre-17"></a>
