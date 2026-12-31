---
title: Révision — Infrastructure & architecture
revision: it/infrastructure
domaine: IT
sources:
- IT/06 Infrastructure & architecture/Infrastructure & SI/Infrastructure IT.md
---

*D'après le cours [Infrastructure IT](../it/infrastructure/infrastructure-it/index.md)*

## Questions essentielles

- **Question :** Décrivez l'architecture réseau type d'une entreprise.
    - **Réponse type :** On a généralement un firewall externe côté Internet, puis une DMZ qui héberge les services exposés (reverse proxy, bastion, VPN), un firewall interne, et le LAN avec les serveurs, l'AD, les bases de données. Les postes utilisateurs sont dans un réseau séparé. On ajoute un réseau de management isolé pour l'administration des équipements. L'idée c'est la défense en profondeur avec des zones de confiance décroissante.

- **Question :** Pourquoi la segmentation réseau est-elle fondamentale ?
    - **Réponse type :** Sans segmentation, un attaquant qui compromet un poste utilisateur peut atteindre directement le contrôleur de domaine, le vCenter, les sauvegardes — le blast radius est maximal. La segmentation via VLANs et firewalls inter-zones limite le mouvement latéral. C'est la mesure la plus efficace contre la propagation d'un ransomware ou d'un attaquant dans le réseau.

- **Question :** Quels sont les mécanismes anti-phishing côté infrastructure email ?
    - **Réponse type :** Il y a trois enregistrements DNS complémentaires : SPF qui liste les serveurs autorisés à envoyer pour le domaine, DKIM qui signe les mails cryptographiquement, et DMARC qui vérifie qu'au moins l'un des deux réussit pour le domaine affiché à l'écran, et dit quoi faire sinon — none, quarantine ou reject. Les trois sont indispensables et complémentaires. En plus, on met une email gateway qui analyse les URLs, sandboxe les pièces jointes, et réécrit les liens.

- **Question :** Expliquez la règle 3-2-1 des sauvegardes et les erreurs courantes.
    - **Réponse type :** 3 copies des données, sur 2 supports différents, dont 1 hors site. L'erreur la plus critique, c'est le NAS de sauvegarde joint au domaine AD — en cas de ransomware, les sauvegardes sont chiffrées avec le reste. Autres erreurs : pas de test de restauration, même compte admin partout, pas de sauvegardes immuables (WORM). Les sauvegardes doivent être isolées du réseau standard et régulièrement testées.

- **Question :** C'est quoi le Zero Trust et en quoi ça diffère du modèle traditionnel ?
    - **Réponse type :** Le modèle traditionnel fait confiance au réseau interne — une fois à l'intérieur du périmètre, on accède à tout. Le Zero Trust part du principe que personne n'est de confiance par défaut, même en interne. Chaque accès est vérifié : identité forte (MFA), état du poste (conformité), moindre privilège, micro-segmentation. Le VPN ouvert sur tout le réseau laisse la place à un accès application par application. C'est particulièrement pertinent avec le télétravail et le cloud.

## Questions complémentaires

- **Question :** Quelle est la différence entre un firewall stateful et un NGFW ?
    - **Réponse type :** Le firewall stateful suit les connexions et filtre sur IP/port — il sait si un paquet fait partie d'une connexion initiée depuis l'intérieur. Le NGFW ajoute l'inspection applicative : il peut identifier les applications même sur des ports non standards, faire du filtrage URL, de l'IPS intégré, de l'inspection TLS, et du sandboxing. C'est le standard en entreprise aujourd'hui.

- **Question :** Pourquoi le management plane est-il critique et souvent négligé ?
    - **Réponse type :** Les interfaces d'administration — iLO, iDRAC, vCenter — permettent un contrôle total sur l'infrastructure physique, même si l'OS est éteint. Le problème c'est qu'elles sont souvent sur le même réseau que les utilisateurs, avec des mots de passe par défaut. Un attaquant qui y accède peut tout contrôler. La solution c'est un réseau de management dédié, accessible uniquement via le bastion.

- **Question :** Quelles différences entre OAuth, SAML et OIDC ?
    - **Réponse type :** SAML est le plus ancien, basé sur XML, utilisé pour le SSO d'entreprise vers des applications web. OAuth 2.0 est un cadre d'autorisation (pas d'authentification) — il délivre des tokens d'accès. OIDC est une couche d'authentification construite sur OAuth 2.0, basée sur JSON/JWT — c'est le standard moderne pour le SSO, utilisé par Google, Microsoft, etc.

## Questions les plus probables en entretien

1. Architecture réseau type d'entreprise ?
2. Pourquoi segmenter le réseau ?
3. SPF, DKIM, DMARC — à quoi ça sert ?
4. Règle 3-2-1 et erreurs de sauvegarde ?
5. C'est quoi le Zero Trust ?
6. Firewall stateful vs NGFW ?

## Réponses flash

- **Architecture réseau** → Internet → FW → DMZ → FW → LAN (serveurs, AD) + réseau management séparé.
- **Segmentation** → VLANs + filtrage inter-zones. Sans ça = flat network = blast radius maximal.
- **SPF/DKIM/DMARC** → SPF = serveurs autorisés. DKIM = signature. DMARC = politique. Les trois ensemble.
- **Sauvegardes** → 3-2-1. Immuable (WORM). Hors domaine AD. Tester la restauration.
- **Zero Trust** → Aucune confiance par défaut, vérification continue, MFA, moindre privilège, micro-segmentation.
- **NGFW** → Stateful + inspection applicative, filtrage URL, IPS, inspection TLS.
- **Management plane** → iLO/iDRAC/vCenter = contrôle total. Réseau dédié, jamais sur le LAN utilisateur.

---

> **Note de clôture**
>
> Ce cours a été conçu comme le socle technique de la bibliothèque — la cartographie du terrain sur lequel les analystes SOC détectent, les incident responders interviennent, les pentesters attaquent, et les architectes construisent.
>
> L'opération BACKBONE illustre une vérité opérationnelle : la majorité des compromissions n'exploitent pas des vulnérabilités exotiques — elles exploitent des fondamentaux négligés. Un mot de passe de tutoriel sur le vCenter. Un flat network sans segmentation. Un NAS de sauvegarde joint au domaine. Un NTP désynchronisé qui rend les logs inutilisables. Un iLO accessible depuis le réseau utilisateur. Un VPN non patché. Ce sont ces « détails » d'infrastructure qui font la différence entre une organisation résiliente et une organisation qui paye une rançon.
>
> Le cours assume une conviction : comprendre l'infrastructure est la compétence la plus fondamentale en cybersécurité. Avant de détecter, il faut savoir ce qui génère les logs. Avant de répondre, il faut savoir sur quoi on intervient. Avant d'auditer, il faut savoir ce qu'on regarde. Et avant de protéger, il faut savoir ce qu'on défend.
>
> *Comprendre le terrain • Cartographier les surfaces • Durcir les fondations — parce que la sécurité commence par l'infrastructure.*
