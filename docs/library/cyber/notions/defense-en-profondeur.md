---
title: Défense en profondeur
source: Cyber/12 Fiches notions/Défense en profondeur.md
format: fiche
revue: '2027-01-02'
terms:
  Défense en profondeur: Empiler plusieurs couches de sécurité indépendantes, pour qu'aucune faille unique ne soit fatale.
---

> Fiche notion assemblée à partir de mes notes (sources en fin de fiche).

## En bref

**Définition.** Empiler *plusieurs couches* de sécurité indépendantes, pour qu'aucune faille unique ne soit fatale. Métaphore du château : douves, remparts, herse, donjon, gardes.

**Principe.** Chaque couche peut échouer ; ce qui protège, c'est que l'attaquant doive *toutes* les franchir. Les couches doivent être **diverses** (pas dix firewalls identiques, mais firewall + segmentation + EDR + MFA + journalisation) pour qu'une même faille ne les traverse pas toutes.[^1]

## Comment l'expliquer

C'est le fait de superposer plusieurs couches de sécurité plutôt que de compter sur un seul mécanisme. Si une couche est contournée, la suivante prend le relais. Par exemple : un firewall périmétrique + une segmentation réseau + un EDR sur les postes + du MFA sur les comptes + du chiffrement des données au repos. Aucune mesure seule ne suffit — un attaquant qui contourne le firewall sera détecté par l'EDR, et même s'il contourne l'EDR, les données chiffrées limitent l'impact.[^2]

**Defense in depth** : multiples couches de défense indépendantes, de manière à ce qu’une défaillance à une couche soit compensée par les suivantes. Couches typiques : sécurité périmétrique, endpoint, identity, cloud/SaaS, réseau interne, applicatif, données, détection/réponse. Un attaquant qui franchit une couche doit en franchir d’autres avant d’atteindre les données critiques.[^3]

## Exemples

🔧 **Exemple concret** — Un mail malveillant doit franchir : filtrage mail → sensibilisation de l'utilisateur → antivirus → EDR → segmentation → moindre privilège → détection SOC. Chaque couche réduit la probabilité de succès complet.[^1]

La stratégie de défense en profondeur : code sécurisé (fondation) → tests automatisés (vérification) → WAF (filet) → monitoring et alerting (détection) → incident response (réaction). Si une couche échoue, la suivante rattrape.[^4]

Vérifie aussi que les couches ne **dépendent pas de la même chose**. Si l'EDR, les sauvegardes et le pare-feu s'administrent avec le même compte, trois barrières tombent quand ce compte est volé. Sur le schéma, elles paraissaient indépendantes.

**Défense en profondeur** : ne jamais miser sur une seule barrière. Si ton mot de passe est ta seule défense, sa compromission est totale. Si tu as un mot de passe fort + MFA matériel + alertes de connexion + sessions audités + procédure de récupération hors-ligne, la compromission de l’un ne renverse pas tout.[^5]

## Erreur fréquente

⚠️ **Erreur fréquente** — La « défense en largeur » : empiler des couches *redondantes* (même type) au lieu de *complémentaires*. Trois antivirus ne valent pas un antivirus + une segmentation.[^1]

## À retenir

🎯 **À retenir** — Aucune couche n'est parfaite ; la profondeur transforme une faille unique en simple incident.[^1]

## Voir aussi

[Moindre privilège](moindre-privilege.md) · [Segmentation réseau](segmentation-reseau.md) · [MFA](mfa.md) · [Zero Trust](zero-trust.md)

## Sources

[^1]: [Taxonomie cyber](../concepts/taxonomie-de-la-cybersecurite/index.md), chapitre 11.
[^2]: Questions d'entretien, réponse type.
[^3]: [APT — version complète](../cti/apt-menaces-persistantes-avancees/index.md).
[^4]: [AppSec](../hardening/securite-applicative-appsec/index.md).
[^5]: [OPSEC & privacy](../cti/opsec-privacy/index.md).
