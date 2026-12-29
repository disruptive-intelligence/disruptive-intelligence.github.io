---
title: Chapitre 29 — Validation d'éradication et surveillance post-nettoyage
source: Cyber/06 Détection & réponse/Réponse à incident/Réponse à incident.md
note: Réponse à incident
up:
- - Réponse à incident
  - ../index.md
- - Partie VI — Éradication, reconstruction et reprise
  - index.md
---

## 29.1 Comment savoir qu'on a vraiment éradiqué

L'éradication n'est pas un acte ponctuel (« on a supprimé le malware, c'est fini ») mais un processus qui se valide dans la durée. La question « l'attaquant est-il vraiment parti ? » ne peut jamais recevoir une réponse avec certitude absolue — mais la confiance se construit par accumulation de vérifications positives et absence de réapparition.

Cette confiance repose sur trois éléments. La porte d'entrée est connue et fermée : tant qu'on ignore par où il est entré, on ne peut pas affirmer qu'il ne reviendra pas. Les contrôles passent sur **tout** le parc, et pas sur un échantillon. Et rien ne réapparaît pendant la période de surveillance, alors que l'on cherche activement.

## 29.2 Checklist de validation technique

Après l'éradication, une checklist de contrôle est exécutée sur l'ensemble du parc. Aucun processus malveillant actif (scan EDR complet — tous les endpoints, pas un échantillon). Aucune tâche planifiée non légitime (script de vérification exécuté via Velociraptor sur tout le parc). Aucun service Windows non répertorié. Aucun compte non autorisé dans les groupes privilégiés (audit AD complet). Aucune GPO non légitime (revue de toutes les GPO). Aucune règle de forwarding email non légitime (audit de toutes les boîtes mail M365). Aucun flux réseau vers les destinations C2 identifiées (monitoring continu proxy + pare-feu). Intégrité vérifiée des fichiers système critiques.

Sous forme de liste à cocher, avec quelques contrôles supplémentaires que l'expérience a rendus indispensables :

- [ ] agent EDR présent et actif sur chaque machine, exceptions listées ;
- [ ] indicateurs de l'attaque recherchés partout : hash, noms, domaines, adresses ;
- [ ] tâches, services et clés de démarrage comparés à une référence ;
- [ ] membres des groupes privilégiés justifiés un par un ;
- [ ] stratégies de groupe et droits de l'annuaire relus ;
- [ ] règles de messagerie et applications cloud revues ;
- [ ] aucun flux vers les destinations de l'attaquant ;
- [ ] équipements de bordure à jour, secrets changés ;
- [ ] audit d'annuaire refait (PingCastle, Purple Knight) et comparé au précédent ;
- [ ] exclusions antivirus vérifiées.

Chaque exception se note. « Quatorze machines n'ont pas pu être contrôlées, hors service depuis l'incident » est une information honnête et utile. Les passer sous silence revient à les reconnecter dans six mois sans que personne ne s'en souvienne.

## 29.3 Hunts post-nettoyage

Pendant quatre semaines au moins après l'éradication, un threat hunting ciblé est mené en continu. Les hypothèses de hunting sont dérivées directement de l'attaque observée. « L'attaquant utilisait des scheduled tasks pour la persistence → chercher toute nouvelle scheduled task créée depuis le jour J. » « L'attaquant utilisait rclone pour l'exfiltration → chercher tout processus rclone ou tout flux vers S3/Blob/Cloud storage. » « L'attaquant avait un Golden Ticket → surveiller les anomalies Kerberos (ticket de service sans demande de TGT correspondante, compte privilégié utilisé depuis une machine inattendue). »

L'idée est de chercher ce que **cet** attaquant referait, pas ce que les attaquants font en général :

| Il a utilisé | On cherche |
|---|---|
| Des tâches planifiées | Toute tâche créée depuis le jour J (4698) |
| `rclone` | L'outil, même renommé, et tout volume sortant inhabituel |
| Un Golden Ticket | 4769 sans 4768 correspondante, comptes privilégiés depuis une machine inattendue |
| Le VPN d'un prestataire | Toute connexion depuis un nouvel appareil ou un nouveau pays |
| Des comptes au nom crédible | Toute création de compte (4720), tout ajout à un groupe (4728, 4732, 4756) |

Si le hunting révèle des traces, l'éradication est incomplète et le cycle recommence (investigation complémentaire → éradication complémentaire → validation).

La méthode est développée dans [Threat hunting — introduction et méthodes](../../threat-hunting-introduction-et-methodes/index.md).

## 29.4 Seuil de confiance

Après 3 à 4 semaines de surveillance renforcée sans détection de réapparition, l'éradication est déclarée réussie avec un niveau de confiance « élevé — risque résiduel faible ». Ce seuil est documenté : il ne signifie pas « certitude absolue » mais « confiance suffisante pour un retour à la normale, avec un monitoring standard ». Le risque résiduel (un mécanisme de persistance non détecté, une porte d'entrée secondaire non identifiée) est accepté explicitement et géré par la surveillance continue.

Cette acceptation a un auteur et une date. Le document de clôture indique le niveau de confiance, le risque restant formulé concrètement, la surveillance conservée et sa durée, et le nom de la personne qui accepte. Ce n'est pas une formalité administrative : le jour où une trace réapparaît, il faut pouvoir retrouver ce qui était connu et ce qui avait été assumé.

## 29.5 Fil rouge — BLACKTIDE : la validation

> **🔍 BLACKTIDE — Épisode 29**
>
> 3 semaines de surveillance renforcée post-éradication. Hunting quotidien sur les IoC PhantomCrypt (hash, domaines C2, patterns de beaconing). Monitoring continu des flux réseau vers les IP/domaines identifiés. Audit AD hebdomadaire via PingCastle (score passé de D à B après le durcissement). Scan EDR approfondi de tout le parc (100 % — y compris les 8 % auparavant non couverts, sur lesquels l'EDR a été déployé en urgence pendant l'incident).
>
> Résultat : aucun indicateur de réapparition après 3 semaines. Marc (RSSI) déclare l'éradication réussie avec un niveau de confiance « élevé ».

---
