---
title: 'Chapitre 31 — Cas complet : investigation d''un incident sur une infrastructure hybride'
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Infrastructure IT.md
note: Infrastructure IT
up:
- - Infrastructure IT
  - ../index.md
- - Partie VII — Opérations, monitoring et cas de synthèse
  - index.md
---

Un affilié ransomware cible une infrastructure similaire à CargoPlex. **Vecteur d'accès** : exploitation d'une vulnérabilité Fortinet non patchée sur le VPN (CVE publiée 3 semaines avant, patch disponible mais non déployé — SLA critique 48h non respecté). **Mouvement latéral** : l'attaquant compromet un poste d'administration (pas de bastion, RDP direct depuis le VPN), dump les credentials avec Mimikatz (pas de Credential Guard), et utilise pass-the-hash pour se déplacer latéralement dans le flat network. **Escalade** : accès au vCenter avec un mot de passe jamais changé depuis l'installation (réseau de management non isolé), puis accès aux interfaces iLO (même mot de passe partout). **Impact** : l'attaquant chiffre les VMs directement au niveau du datastore ESXi (variante Linux du ransomware — plus rapide et plus dévastateur que de chiffrer chaque VM individuellement). Les sauvegardes sur le NAS joint au domaine sont chiffrées en même temps.

**L'investigation** : logs VPN (accès initial — adresse IP source, timestamp, CVE exploitée), logs AD (mouvement latéral — Event 4624 type 10 RDP, Event 4672 privilèges spéciaux, Event 4769 Kerberos service ticket), logs Sysmon (exécution Mimikatz — Event 1 process creation avec hash connu, PsExec — Event 1, complété par l'événement 7045 du journal System, qui signale la création d'un service), logs firewall (C2 beaconing — connexions sortantes régulières vers une IP externe), logs vCenter (accès admin, opérations sur les VMs — mais les logs n'étaient pas envoyés au SIEM → reconstitution partielle depuis les logs locaux vCenter), et NTP désynchronisé (7 minutes d'écart entre les serveurs Windows et Linux → les timestamps des logs ne correspondent pas entre les sources → corrélation manuelle nécessaire, chronologie de l'intrusion reconstituée avec incertitude).

**La restauration** : les sauvegardes locales (NAS) sont chiffrées — inutilisables. Seules les sauvegardes cloud Azure (non jointes au domaine AD, dans un tenant séparé) sont intactes — mais elles ne couvrent que 40 % des systèmes (la migration cloud n'était pas terminée). RTO réel : 5 jours au lieu des 48h attendus. Perte de données : 3 jours de transactions ERP (RPO non respecté).

**Le retex** : chaque chapitre du cours compte. La segmentation (Ch.3) aurait limité la propagation. Le bastion (Ch.5) aurait empêché l'accès RDP direct. Le NTP synchronisé (Ch.6) aurait permis la corrélation des logs. Le hardening vSphere (Ch.8) aurait protégé le vCenter. Le patching dans les SLA (Ch.11) aurait fermé le vecteur initial. Les sauvegardes hors domaine et immuables (Ch.14) auraient permis la restauration. Le réseau de management isolé (Ch.2) aurait protégé les iLO et le vCenter. Et la collecte de logs centralisée (Ch.29) aurait permis la détection en heures, pas en jours.

## Les premières heures, dans l'ordre

À 6 h 40, un chef d'équipe signale que les terminaux ne répondent plus. À 6 h 55, un administrateur voit les machines virtuelles éteintes et un fichier de rançon sur le stockage. La tentation est de tout rallumer. Il ne le fait pas. Il coupe les accès distants et isole les hyperviseurs du réseau, sans les redémarrer, car leur mémoire et leurs journaux peuvent disparaître à l'arrêt.

Une personne ouvre une chronologie, sur papier puisque les outils habituels sont en panne. Une autre appelle la direction avec le numéro de téléphone imprimé dans la procédure. Une troisième vérifie la seule chose dont tout dépend : la sauvegarde dans le cloud est-elle intacte, et l'attaquant a-t-il encore un moyen de l'atteindre ? On change ses accès depuis un poste sain avant de faire quoi que ce soit d'autre avec elle.

Pendant ce temps, les entrepôts continuent au ralenti, avec des bordereaux manuscrits. Cette partie de l'histoire n'est pas technique et décide pourtant du coût final. Un entrepôt qui sait travailler deux jours sans informatique donne deux jours à l'équipe pour faire les choses correctement.

## Reconstruire l'heure exacte

Le décalage de sept minutes entre les serveurs ne rend pas l'enquête impossible, mais il oblige à une étape de plus. L'équipe cherche un événement enregistré des deux côtés, par exemple une connexion notée à la fois par le pare-feu et par le serveur. La différence entre les deux heures donne le décalage, que l'on applique ensuite à toute la chronologie. On garde les heures d'origine dans une colonne séparée, et on note la marge d'erreur.

Il faut aussi vérifier que ce décalage était constant. Une horloge qui dérive n'avait pas la même erreur trois semaines plus tôt. Deux ou trois points de comparaison, répartis sur la période, permettent de le savoir. Cette méthode simple évite de conclure à tort qu'une action en a causé une autre.

## Le vol de données, la question que le chiffrement cache

Tout le monde regarde les machines arrêtées. Mais beaucoup de groupes copient des données avant de chiffrer, pour disposer d'un second moyen de pression. L'équipe examine donc les volumes sortants des jours précédents, les archives créées sur les serveurs et les outils de synchronisation installés récemment. Restaurer les systèmes ne règle pas cette partie du problème.

Selon ce que l'on trouve, il faut prévenir l'autorité de protection des données, les clients, les partenaires et l'autorité de cybersécurité, dans des délais qui commencent bien avant la fin de l'enquête. On annonce ce qui est établi, ce qui reste incertain et la date du prochain point. Le cours Réponse à incident détaille ces étapes.

## Ce que l'on change vraiment après

Le retour d'expérience pourrait conclure que « quelqu'un n'a pas appliqué le correctif ». Ce serait vrai et inutile. Pourquoi est-ce arrivé ? L'équipement VPN n'apparaissait dans aucun inventaire de mise à jour. Son arrêt demandait l'accord de trois personnes. Une fenêtre avait été refusée pour ne pas gêner une opération commerciale. Aucun de ces faits n'est une faute individuelle, et chacun peut être corrigé.

L'entreprise décide donc que les équipements exposés à Internet ont un responsable nommé, un second boîtier pour basculer sans coupure, et une règle qui permet de les corriger en urgence sans réunion. Trois décisions simples, liées à l'histoire. Elles valent mieux qu'une liste de quarante recommandations que personne n'ouvrira.

---
