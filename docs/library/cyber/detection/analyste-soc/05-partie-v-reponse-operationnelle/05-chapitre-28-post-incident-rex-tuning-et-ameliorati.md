---
title: 'Chapitre 28 — Post-incident : REX, tuning et amélioration'
source: Cyber/06 Détection & réponse/Détection & SOC/Analyste SOC.md
note: Analyste SOC
up:
- - Analyste SOC
  - ../index.md
- - Partie V — Réponse opérationnelle
  - index.md
---

Le REX (Retour d'Expérience / Lessons Learned) est la phase la plus négligée et la plus rentable du cycle d'incident. Structure : ce qui s'est passé (résumé factuel), comment ça a été détecté (quelle règle, quel délai, quel analyste), ce qui a fonctionné (quelle action de confinement a été efficace, quel playbook a bien guidé la réponse), ce qui n'a pas fonctionné (quels gaps de détection, quels logs manquants, quels délais excessifs), et les améliorations à apporter (nouvelles règles, nouvelles sources de logs, mise à jour de playbooks, formation).

Le tuning post-incident : les règles qui n'ont pas détecté l'attaque → nouvelles règles Sigma à créer (dans FALCONWATCH : le mouvement latéral PsExec n'a pas été détecté en temps réel parce qu'une exception trop large excluait le compte de Marc Dubois → l'exception est revue, le compte est retiré de l'exclusion), les sources de logs manquantes → collecte à ajouter (Sysmon n'était pas déployé sur les postes OT chez Norexia → recommandation de déploiement), et les playbooks à mettre à jour (le playbook ransomware est enrichi avec les étapes de vérification des clichés instantanés et des accès industriels).

Le retour d'expérience cherche des **causes**, pas des coupables. On le tient dans les deux semaines, tant que les souvenirs sont frais, et avec les personnes qui étaient présentes. Appliqué au fil rouge, il donne ceci :

| Question | Dans FALCONWATCH | Action |
|---|---|---|
| Comment l'a-t-on vu ? | Alerte critique de l'EDR, lundi | — |
| Pourquoi pas avant ? | L'alerte de samedi, de sévérité moyenne, est restée dans une file non suivie le week-end | Revoir la sévérité, suivre cette file |
| Qu'est-ce qui a manqué ? | Une exception trop large cachait PsExec pour le compte de Marc | Exception supprimée, revue générale |
| Quel journal manquait ? | Sysmon absent des postes industriels | Déploiement |
| Qu'est-ce qui a bien marché ? | Recherche d'étendue par l'adresse, pas seulement par l'empreinte | Ajoutée au playbook |

La deuxième ligne est la plus inconfortable. L'attaque avait été vue, samedi matin, par une alerte de sévérité moyenne que personne n'a ouverte. La réponse facile serait de désigner l'analyste de garde. Mieux vaut **chercher la cause profonde**, en demandant « pourquoi ? » plusieurs fois :

1. Pourquoi l'attaquant a-t-il eu deux jours ? L'alerte de samedi n'a pas été lue.
2. Pourquoi ? Elle était de sévérité moyenne, et personne ne lit ces alertes le week-end.
3. Pourquoi moyenne ? L'agent était en mode détection seule, avec une sévérité par défaut.
4. Pourquoi en détection seule ? Le déploiement chez ce client n'a jamais été terminé.
5. Pourquoi ? **Personne n'était responsable** de cette fin de déploiement.

La première réponse conduit à blâmer quelqu'un. La cinquième conduit à une correction utile, pour ce client **et pour les autres**.

Chaque incident devrait enfin laisser derrière lui quatre choses concrètes. Si aucune n'a changé, le retour d'expérience n'a été qu'une réunion :

- [ ] une règle nouvelle ou corrigée, **testée** ;
- [ ] un playbook mis à jour ;
- [ ] une source de journaux ajoutée ou réparée ;
- [ ] une cause profonde confiée à quelqu'un, avec une date.

---
