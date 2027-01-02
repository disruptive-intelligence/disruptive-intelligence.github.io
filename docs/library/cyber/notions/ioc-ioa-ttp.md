---
title: IOC, IOA, TTP
source: Cyber/12 Fiches notions/IOC, IOA, TTP.md
format: fiche
revue: '2027-01-02'
terms:
  IOC: Indicator of Compromise — trace technique d'une compromission (adresse, condensat de fichier, domaine malveillant), concrète mais éphémère.
  IOA: Indicator of Attack — signe d'un comportement d'attaque en cours, indépendant des artefacts précis.
  TTP: Tactics, Techniques, Procedures — les méthodes de l'attaquant, formalisées par MITRE ATT&CK ; le niveau le plus stable et le plus précieux.
---

> Fiche notion assemblée à partir de mes notes (sources en fin de fiche).

## En bref

**Définition.** Trois niveaux d'indicateurs de menace, par ordre de valeur croissante.

- **IOC (Indicator of Compromise)** : trace technique d'une compromission (adresse, condensat de fichier, domaine malveillant). Concret mais *éphémère* (l'attaquant change facilement).
- **IOA (Indicator of Attack)** : signe d'un *comportement* d'attaque en cours (séquence d'actions), indépendant des artefacts précis.
- **TTP (Tactics, Techniques, Procedures)** : les *méthodes* de l'attaquant (le « comment » durable), formalisées par MITRE ATT&CK. Le plus stable et le plus précieux.

**Principe : la « pyramide de la douleur ».** Bloquer un IOC gêne peu l'attaquant (il le change) ; détecter ses TTP l'oblige à changer ses méthodes — bien plus coûteux pour lui.[^1]

## Comment l'expliquer

Un IOC (Indicator of Compromise) est un artefact observable qui, dans son contexte, peut signaler une compromission passée ou en cours. Seul, il ne la prouve pas : on vérifie. Ça peut être un hash de fichier malveillant, une adresse IP ou un domaine C2, une clé de registre suspecte, un user-agent inhabituel. Les IOC sont utiles pour la détection immédiate mais ils sont fragiles — l'attaquant les change facilement entre chaque campagne. C'est pour ça que la détection basée sur les TTP (comportements) est plus durable.[^2]

## En pratique

**Blocage d'IoC :** ajout de domaines C2, d'IP, et de hash aux listes de blocage du proxy, du firewall, et de l'EDR. Procédure : vérifier que l'IoC est confirmé (ne pas bloquer une IP Google parce qu'elle apparaît dans une alerte de beaconing), documenter le blocage (qui, quand, pourquoi, IoC exact), et vérifier l'effet (le trafic vers l'IoC est-il effectivement bloqué ?).[^3]

La **corrélation TTP** est plus nuancée : les mêmes techniques ATT&CK sont observées dans deux incidents. C'est un indice de possible lien — mais les techniques ATT&CK sont partagées par de nombreux acteurs (T1059.001 PowerShell est utilisé par quasiment tout le monde). C'est la procédure (le « comment exactement ») qui discrimine, pas la technique générique.[^4]

**Métriques de maturité :** pourcentage des détections basées sur les TTP vs les IoC (un SOC qui ne détecte que les IoC reste au bas de la Pyramid of Pain ; les deux se complètent pourtant, car un IoC frais bloque tout de suite et une règle TTP dure plus longtemps).[^4]

## À retenir

🎯 **À retenir** — Détecter au niveau TTP (comportements/méthodes) fait bien plus mal à l'attaquant que bloquer des IOC volatils.[^1]

## Voir aussi

[Modèles d'analyse de la menace (Pyramid of Pain)](../cti/modeles-d-analyse-de-la-menace/01-pyramids-of-pain.md) · [MITRE ATT&CK](../cti/modeles-d-analyse-de-la-menace/05-mitre-att-ck/index.md) · [Défense en profondeur](defense-en-profondeur.md)

## Sources

[^1]: [Taxonomie cyber](../concepts/taxonomie-de-la-cybersecurite/index.md), chapitre 247.
[^2]: Questions d'entretien, réponse type.
[^3]: [Analyste SOC](../detection/analyste-soc/index.md).
[^4]: [CTI](../cti/cti-les-fondamentaux/index.md).
