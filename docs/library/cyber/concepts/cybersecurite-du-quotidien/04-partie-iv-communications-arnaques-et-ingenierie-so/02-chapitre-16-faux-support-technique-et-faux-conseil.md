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

## 16.1 Le faux support technique

- **Le scénario** :
    1. Une page bloque l'écran : « ALERTE VIRUS, appelez immédiatement le 01… », parfois avec une sirène. Ou bien « Microsoft » vous appelle.
    2. Le « technicien » demande de prendre la main à distance (AnyDesk, TeamViewer, partage d'écran).
    3. Il montre des journaux normaux comme s'ils prouvaient une infection, simule une réparation, et facture.
    4. Pendant ce temps, il peut fouiller, installer un accès permanent ou ouvrir votre banque.
- **Les réflexes** :
    - fermer le navigateur : Alt+F4, ou Ctrl+Maj+Échap puis fin de tâche ; sur Mac, Cmd+Option+Échap. Au redémarrage, ne pas restaurer les onglets ;
    - ne jamais appeler le numéro affiché ;
    - ne jamais donner la main à quelqu'un qui vous a contacté. Microsoft, Apple, Google ou votre fournisseur d'accès n'appellent pas pour signaler un virus.
- **Si vous avez donné la main** : couper Internet, désinstaller l'outil, changer les mots de passe depuis un autre appareil, prévenir la banque, et garder les preuves de paiement.

![Mémo officiel sur les faux supports techniques : escroquerie, but, technique et réactions conseillées](../../../../assets/cybersecurite-du-quotidien-memo-faux-support.webp)

*Mémo « Les faux supports techniques ». Source : [Cybermalveillance.gouv.fr](https://www.cybermalveillance.gouv.fr/tous-nos-contenus/kit-de-sensibilisation), [Licence ouverte 2.0](https://www.etalab.gouv.fr/licence-ouverte-open-licence/).*

## 16.2 Le faux conseiller bancaire

- **Ce qu'il sait** : votre nom, votre banque, parfois votre IBAN ou la fin de votre carte. Ces données viennent d'une fuite ou d'un faux SMS de colis rempli quelques jours plus tôt.
- **Ce qui s'affiche** : parfois le vrai numéro de la banque, falsifié (*spoofing*).
    - Les opérateurs doivent maintenant authentifier les numéros, et masquer les mobiles français non authentifiés venant de l'étranger.[^q16-arcep]
    - Cela réduit la fraude sans la supprimer : **un numéro affiché n'est jamais une preuve**.
- **Le mécanisme** :
    1. Il lance **lui-même** une opération sur votre compte : virement, ajout de bénéficiaire, achat, paiement mobile.
    2. Votre banque vous demande de valider.
    3. Il vous fait croire que valider sert à **annuler** la fraude.
    4. Vous validez la fraude en pensant la bloquer.
- **Les variantes en hausse** :
    - **Le faux coursier** : « gardez votre carte dans une enveloppe, un coursier passe la récupérer ». Il repart avec la carte, et vous avez donné le code au téléphone. La Banque de France signale une hausse nette de cette fraude.[^q16-osmp]
    - **Le « compte de sécurité »** : « transférez votre argent sur ce compte le temps de l'enquête ». Ce compte n'existe pas.
    - **La carte approchée du téléphone** : cf. Ch.12.3.
    - **Le faux policier ou faux agent de la Banque de France**, qui prend le relais du faux conseiller pour rassurer.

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


## 16.3 Le réflexe absolu

- **Raccrocher.** Puis composer soi-même le numéro **au dos de la carte** ou celui de l'application.
- Ne jamais donner un code reçu, ne jamais valider une opération pendant un appel, **ne jamais remettre sa carte à qui que ce soit**, même coupée en deux.
- **Lire** ce que l'application demande de valider : « Ajouter un bénéficiaire » ou « Payer 1 200 € » n'est pas une annulation.
- Un vrai conseiller comprendra que vous raccrochiez pour rappeler. Celui qui insiste vient de se trahir.

## 16.4 Si vous avez validé

1. Appeler la banque **immédiatement** : un virement peut parfois être rappelé, surtout dans les premières heures.
2. Contester par écrit et déposer plainte (cf. Ch.44).
3. **Ne pas accepter trop vite un refus de remboursement** : c'est à la banque de prouver une négligence grave. La Cour de cassation l'a écartée pour un client trompé par un numéro de banque falsifié, tout en demandant aux juges d'examiner si les messages reçus auraient dû éveiller les soupçons (cf. Ch.17.2).

[^q16-arcep]: Arcep, [Usurpation de numéro de téléphone : que dois-je faire ?](https://www.arcep.fr/mes-demarches-et-services/consommateurs/fiches-pratiques/usurpation-de-numero-de-telephone-fixe-ou-mobile-que-dois-je-faire.html)
[^q16-osmp]: Observatoire de la sécurité des moyens de paiement, [Rapport annuel 2025](https://www.banque-france.fr/system/files/2026-09/Rapport_2025_de_l_OSMP.pdf), septembre 2026.

---

<a id="chapitre-17"></a>
