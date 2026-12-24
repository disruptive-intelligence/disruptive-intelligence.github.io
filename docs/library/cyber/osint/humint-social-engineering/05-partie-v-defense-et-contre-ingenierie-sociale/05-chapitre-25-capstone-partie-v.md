---
title: Chapitre 25 — Capstone Partie V
source: Cyber/02 OSINT/Facteur humain/HUMINT & social engineering.md
note: HUMINT & social engineering
up:
- - HUMINT & social engineering
  - ../index.md
- - Partie V — Défense et contre-ingénierie sociale
  - index.md
---

incident de social engineering — de la détection au retex

**Scénario.** Un employé du service comptabilité signale un appel téléphonique suspect au SOC : un interlocuteur se présentant comme le prestataire comptable a demandé l'envoi d'un fichier de paie « pour vérification ». L'employé a d'abord envoyé le fichier, puis a eu un doute et a signalé.

**Livrables attendus :**

1. Fiche de qualification de l'incident (type, gravité, impact potentiel)
2. Plan de containment immédiat
3. Protocole d'investigation (forensique email, analyse de l'appel, évaluation de l'impact)
4. Rapport d'incident (chronologie, analyse, impact, recommandations P0/P1/P2)
5. Plan de retex (format no-blame, actions correctives, responsables, échéances)

---

> **🔴 FIL ROUGE — Opération CONFIANCE — Épisode 6**
>
> **Convergence.** L'enquête sur « David Chen » confirme le diagnostic de Nathan. La vérification du profil LinkedIn révèle : photo très probablement générée par IA (aucun résultat en recherche inversée, boucles d'oreilles différentes, arrière-plan incohérent : un faisceau d'indices, pas une preuve), entreprise « Meridian Consulting Asia » sans enregistrement commercial vérifiable dans les registres consultés, numéro WhatsApp enregistré dans un pays tiers, et parcours professionnel avec des incohérences (dates, entreprises non vérifiables).
>
> L'analyse des échanges WhatsApp montre un schéma d'élicitation structuré : quatre premières semaines de conversation générale (flatterie, intérêt professionnel, réciprocité), semaines 5 à 9 avec des questions techniques de plus en plus précises, semaines 10 à 12 avec la relance de la mission rémunérée et la proposition de rencontre à Singapour. Alexandre Petit a divulgué, sans s'en rendre compte, des informations sur les orientations technologiques de son programme, les noms de ses collègues et les partenaires du consortium.
>
> La DGSI est alertée et prend le relais de l'investigation (ingérence économique étrangère). Alexandre est débriefé sans sanction — il est informé des mécanismes exploités et reçoit une formation de contre-élicitation. Nathan intègre ce cas réel dans son rapport de red team comme illustration de la menace de niveau étatique qui pèse sur Helios.

---
