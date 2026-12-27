---
title: 'Chapitre 24 — Messageries : choisir le bon canal'
source: Cyber/11 Concepts/Au quotidien/Cybersécurité du quotidien.md
note: Cybersécurité du quotidien
up:
- - Cybersécurité du quotidien
  - ../index.md
- - Partie V — Choisir ses outils numériques de confiance
  - index.md
---

*Le critère n'est pas seulement le chiffrement : c'est aussi le contexte d'usage et le destinataire.*

| Canal | Bon usage | Limites / vigilances |
|-------|-----------|---------------------|
| **SMS** | Notifications, messages banals | Non chiffré, expéditeur usurpable (spoofing), inadapté au sensible |
| **iMessage** | Conversations courantes entre Apple, chiffrement de bout en bout entre iPhone | Vers un téléphone non Apple, passe en RCS ou en SMS. Le RCS chiffré de bout en bout arrive progressivement ; le SMS ne l'est jamais. Bulle verte = prudence |
| **WhatsApp** | Échanges quotidiens chiffrés de bout en bout, groupes familiaux/amicaux | Métadonnées collectées par Meta (qui parle à qui, quand) ; sauvegarde chiffrée de bout en bout à activer soi-même |
| **Signal** | Conversations privées sensibles, référence grand public | Numéro de téléphone exigé à l'inscription, mais masquable grâce au nom d'utilisateur ; dépend de la sécurité du téléphone des deux côtés |
| **Olvid** | Échanges **très sensibles**, personnalités exposées, contexte souverain, réduction forte des métadonnées | Solution française ; chiffre messages, pièces jointes et appels ; **n'utilise pas le numéro de téléphone** comme identifiant principal ; cherche aussi à protéger les métadonnées (« qui parle à qui ») ; moins répandue : il faut convaincre ses contacts |
| **Telegram** | Communautés, canaux publics, groupes thématiques, veille | Conversations normales **non chiffrées de bout en bout** par défaut — seuls les « chats secrets » 1-à-1 le sont ; pas adapté aux conversations confidentielles par défaut |
| **Tchap** | Messagerie souveraine du secteur public français, chiffrée de bout en bout, gérée par l'administration | À privilégier pour les agents publics dans le cadre d'échanges entre agents quand l'organisation l'a déployée |
| **Email** | Documents formels, communications administratives | Non chiffré par défaut, pièces jointes potentiellement risquées, métadonnées exposées |

**La règle** : le bon canal est celui qui correspond au **contexte**, au **destinataire** et à la **donnée échangée**. Un RIB ou une pièce d'identité ne s'envoient ni par SMS, ni par email ordinaire, ni par Telegram en mode normal.

## Que choisir ?

- **Conversations privées sensibles** : **Signal** ou **Olvid**.
- **Échanges très sensibles, métadonnées à réduire** (personnalités exposées, journalisme, sources) : **Olvid**.
- **Entre agents publics** : **Tchap**, messagerie de l'État, chiffrée de bout en bout, qui permet d'inviter des externes sous conditions. Olvid peut la compléter si l'organisation l'a validé.
- **En entreprise** : l'outil de l'organisation (Teams, Slack…).

**À propos d'Olvid**

- Solution française, sans numéro de téléphone comme identifiant, qui cherche aussi à protéger les métadonnées (qui parle à qui, quand).
- Elle a obtenu des certificats **CSPN** de l'ANSSI pour ses versions iOS (2020) et Android (2021). Ils figurent aujourd'hui parmi les certificats **archivés** du catalogue : c'est un signal de sérieux, pas une garantie sur la version que vous installez.[^q24-cat]

## Le compte détourné par « appareil lié »

*Le chiffrement ne sert à rien si l'escroc devient l'un de vos appareils.*

- **En mars 2026, les autorités françaises ont alerté** sur des campagnes visant Signal et WhatsApp, avec deux méthodes :[^q24-c4]
    1. un faux compte « **Support** » demande votre code de vérification ou votre PIN ;
    2. une fausse invitation à un groupe fait **scanner un QR code**, qui relie en réalité l'appareil de l'attaquant à votre compte.
- **Conséquence** : il lit vos messages et écrit à votre place, sans rien casser du chiffrement.

```mermaid
flowchart LR
    A["Faux support<br/>ou faux groupe"] -->|"code ou QR code"| V["Vous"]
    V -->|"lie sans le savoir"| P["Appareil de l'escroc"]
    P --> L["Lit vos messages"]
    P --> E["Écrit à vos contacts"]
```


**Se protéger (5 minutes)** :

- [ ] Ouvrir **Appareils liés** (Signal, WhatsApp) et supprimer tout ce qu'on ne reconnaît pas.
- [ ] Activer le **PIN** et le **blocage d'inscription** (Signal), la **vérification en deux étapes** (WhatsApp).
- [ ] Ne jamais donner un code ou un PIN : le support de ces messageries n'écrit pas en message privé.
- [ ] Ne jamais scanner un QR code reçu dans une conversation.
- [ ] Surveiller les **doublons** dans les groupes : un même contact présent deux fois est suspect.

## Trois réglages utiles

- **Sauvegardes** : sur WhatsApp, activer la sauvegarde **chiffrée de bout en bout**. Sinon, la copie dans le cloud n'a pas la même protection que la conversation.[^q24-wabk]
- **Messages éphémères** pour ce qui n'a pas à durer. Ils n'empêchent pas une capture d'écran.
- **Numéro masqué** : Signal permet de donner un nom d'utilisateur à la place de son numéro. Le numéro reste nécessaire à l'inscription.[^q24-sig]

[^q24-cat]: ANSSI, [Catalogue des produits et services certifiés, qualifiés et agréés](https://messervices.cyber.gouv.fr/visas/catalogue-produits-services-profils-de-protection-sites-certifies-qualifies-agrees-anssi.pdf), édition de décembre 2026.
[^q24-c4]: Centre de coordination des crises cyber (C4), [Ciblage des messageries instantanées](https://cert.cyber.gouv.fr/uploads/20260320_NP_C4_Alerte_Ciblage_messagerie_instantanee.pdf), 20 mars 2026.
[^q24-wabk]: WhatsApp, [À propos des sauvegardes chiffrées de bout en bout](https://faq.whatsapp.com/490592613091019).
[^q24-sig]: Signal, [Phone Number Privacy and Usernames](https://support.signal.org/hc/en-us/articles/6712070553754).

---

<a id="chapitre-25"></a>
