---
title: Chapitre 14— Investigation identité et Active Directory
source: Cyber/06 Détection & réponse/Détection & SOC/Analyste SOC.md
note: Analyste SOC
up:
- - Analyste SOC
  - ../index.md
- - 'Partie III — Investigation : méthodes par domaine'
  - index.md
---

Investigation des compromissions d'identité appliquée au fil rouge.

**Détection du mouvement latéral.** Le chapitre précédent a révélé une deuxième machine. Comment l'attaquant y est-il arrivé ? On regarde les connexions réseau reçues par WKS-IT-045 :

```text
index=windows host="WKS-IT-045" EventCode=4624 LogonType=3
| table _time TargetUserName IpAddress WorkstationName AuthenticationPackageName TargetLogonId
```


Le compte `marc.dubois` s'y connecte depuis WKS-PROD-112. Quelques secondes après, l'événement 7045 signale l'installation du service `PSEXESVC` : PsExec a été utilisé pour le mouvement latéral.

Un détail devrait arrêter le lecteur. Marc est ingénieur de production, il n'est pas administrateur de ce poste. **Pourquoi cela a-t-il marché ?** L'enquête montrera qu'un groupe trop large donnait des droits locaux à trop de monde. Ce n'est pas l'attaquant qui a créé ce défaut, il l'a trouvé ; si on ne le corrige pas, le suivant le trouvera aussi.

**Détection du Kerberoasting.** Sur le contrôleur de domaine, on compte les services **différents** demandés par une même source en cinq minutes :

```text
index=windows EventCode=4769 ServiceName!="*$" ServiceName!="krbtgt"
| bin _time span=5m
| stats dc(ServiceName) as services values(ServiceName) as liste values(TicketEncryptionType) as chiffrement by _time IpAddress TargetUserName
| where services > 5
```


Résultat : huit comptes de service ciblés en deux minutes, dont `svc-scada`, qui donne accès à la supervision industrielle. **C'est le moment pivot** : si ce mot de passe est cassé, l'attaquant accède au réseau industriel. L'escalade est immédiate.

La requête ne se limite pas volontairement au chiffrement RC4, ce qui lui permet de voir aussi une attaque en AES. Et il faut bien comprendre ce que les journaux ne diront jamais : l'attaquant casse les mots de passe **chez lui**, sur son propre matériel. Rien n'indiquera s'il a réussi. Ces huit comptes doivent donc être traités comme compromis, sans attendre de preuve.

**Vérification des autres attaques contre l'annuaire.** Un attaquant qui a fait un Kerberoasting en a souvent essayé d'autres. On vérifie donc dans la foulée :

| Attaque | Trace | Exclure |
|---|---|---|
| **AS-REP Roasting** | 4768 avec type de pré-authentification `0` | Comptes anciens connus, à corriger |
| **DCSync** | 4662 avec les droits de réplication, demandés par un compte qui n'est **pas** un contrôleur | Contrôleurs, outil de synchronisation Entra |
| **Ajout à un groupe sensible** | 4728, 4732, 4756 | Demande documentée |
| **Compte créé** | 4720 | Arrivée d'une personne |
| **Objet de l'annuaire (LDAP) ou stratégie de groupe modifiés** | 5136 | Changement prévu |
| **Mot de passe réinitialisé** | 4724 | Assistance |

Les événements 4662 et 5136 demandent un audit **activé sur les objets de l'annuaire**. Leur absence ne prouve rien si l'audit est éteint.

Dans le fil rouge, aucune modification de l'annuaire n'est trouvée sur la période, et l'audit est bien actif : cette absence a donc un sens. Aucune connexion de `svc-scada` depuis une machine inhabituelle non plus. L'attaquant n'a pas encore utilisé ce compte ; il est probablement en train d'en casser le mot de passe.

**Comprendre Kerberos en une image.** Savoir où chercher suppose de savoir quelle machine écrit quoi :

```mermaid
sequenceDiagram
    participant P as Poste
    participant D as Contrôleur de domaine
    participant S as Serveur
    P->>D: Je suis Marc, voici ma preuve
    Note over D: 4768 sur le contrôleur
    D-->>P: Ticket initial (TGT)
    P->>D: Un ticket pour ce serveur
    Note over D: 4769 sur le contrôleur
    D-->>P: Ticket de service
    P->>S: Voici mon ticket
    Note over S: 4624 type 3 sur le serveur
```


Trois conséquences pratiques en découlent. Les événements 4768 et 4769 n'existent que sur les **contrôleurs de domaine**, et seulement sur **celui qui a répondu** : il faut donc chercher sur tous. Le 4624 se trouve sur la machine **visitée**, pas sur celle de l'attaquant. Et avec NTLM, l'ancien protocole, le contrôleur garde un **4776**, qui donne le nom du poste mais pas son adresse.

**Un compte, combien de machines ?** C'est la requête la plus utile dès qu'un compte est suspect :

```text
index=windows EventCode=4624 TargetUserName="marc.dubois" earliest=-7d
| stats dc(host) as machines values(host) as liste min(_time) as premiere by IpAddress LogonType
| convert ctime(premiere)
| sort - machines
```


Le chiffre seul ne dit rien, c'est la comparaison avec la semaine précédente qui parle. Un compte qui passe de trois machines à trente est à traiter comme compromis, sauf explication vérifiée.

Six fiches détaillent ces recherches dans les cheat sheets « Repérer une attaque ».

---
