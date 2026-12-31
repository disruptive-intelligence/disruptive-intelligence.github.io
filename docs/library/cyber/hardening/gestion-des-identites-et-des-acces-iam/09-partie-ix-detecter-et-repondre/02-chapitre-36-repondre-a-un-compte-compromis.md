---
title: Chapitre 36 — Répondre à un compte compromis
source: Cyber/05 Hardening/Identités & accès/Gestion des identités et des accès (IAM).md
note: Gestion des identités et des accès (IAM)
up:
- - Gestion des identités et des accès (IAM)
  - ../index.md
- - Partie IX — Détecter et répondre
  - index.md
---

La première heure compte. Elle doit avoir été écrite avant, car les bons gestes ne sont pas les plus intuitifs.

## 36.1 L'ordre des gestes

1. **Bloquer la connexion** du compte.
2. **Révoquer toutes les sessions** et tous les jetons de renouvellement. Sans cela, l'attaquant connecté le reste. Les jetons d'accès déjà émis peuvent survivre jusqu'à une heure, sauf dans les applications qui réagissent aux événements critiques, où la coupure prend quelques minutes.[^ms-cae]
3. **Relever**, avant de nettoyer, ce qui a été ajouté : méthodes d'authentification, appareils, applications autorisées, règles de messagerie, délégations.
4. **Supprimer** ces ajouts, en gardant la copie du relevé.
5. **Réinitialiser** le secret, dans l'annuaire qui fait autorité. Réinitialiser seulement le cloud, alors que l'annuaire interne le synchronise, ne tient que quelques minutes.
6. **Réenrôler** la personne selon la procédure du chapitre 5, en la voyant.
7. **Chercher la suite** : quelles données lues, quels messages envoyés en son nom, quels collègues ont cliqué, quels secrets se trouvaient dans sa messagerie ?
8. **Prévenir** ceux qui doivent l'être.

```mermaid
flowchart TB
    A["Alerte sur un compte"] --> B{"Compte à privilèges ?"}
    B -->|oui| C["Escalade immédiate<br/>hypothèse : l'annuaire est touché"]
    B -->|non| D["Bloquer et révoquer<br/>les sessions"]
    C --> D
    D --> E["Relever les ajouts<br/>méthodes, appareils, applications, règles"]
    E --> F["Nettoyer et réinitialiser<br/>dans l'annuaire maître"]
    F --> G["Réenrôler la personne<br/>en la voyant"]
    E --> H["Mesurer l'étendue<br/>données, messages, rebonds"]
    H --> I["Notifier si nécessaire"]
```


## 36.2 Les erreurs qui prolongent l'incident

Changer le mot de passe et s'arrêter là est la plus répandue. La campagne de novembre 2026, avec ses faux ordinateurs enregistrés, était précisément conçue pour y survivre.[^huntress-dc-2] Prévenir l'utilisateur par sa messagerie, que l'attaquant lit, en est une autre. Rétablir l'accès au téléphone, sous la pression, ramène au point de départ. Et l'on oublie souvent la **victime** : cette personne n'est pas coupable, elle est inquiète, et elle détient l'information dont on a besoin. Si on l'accuse, la suivante ne dira rien.

## 36.3 Notifier

Si des données personnelles ont pu être consultées, le délai de notification à la CNIL est de **soixante-douze heures** après en avoir pris connaissance. D'autres obligations s'ajoutent selon le secteur, dont celles issues de NIS 2 et de DORA. Une boîte de messagerie contient presque toujours des données personnelles. La question se pose donc à chaque fois, et la réponse se consigne, y compris lorsqu'on décide de ne pas notifier.

[^ms-cae]: Microsoft Learn, [*Continuous access evaluation*](https://learn.microsoft.com/en-us/entra/identity/conditional-access/concept-continuous-access-evaluation).
[^huntress-dc-2]: [Huntress](https://www.huntress.com/blog/device-code-phishing-m365-registrations), enquête sur l'enregistrement d'appareils frauduleux dans Entra ID, novembre 2026.

---
