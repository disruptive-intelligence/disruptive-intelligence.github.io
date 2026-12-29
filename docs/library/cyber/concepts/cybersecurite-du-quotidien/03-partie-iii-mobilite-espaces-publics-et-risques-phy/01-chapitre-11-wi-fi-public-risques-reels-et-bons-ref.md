---
title: 'Chapitre 11 — Wi-Fi public : risques réels et bons réflexes'
source: Cyber/11 Concepts/Au quotidien/Cybersécurité du quotidien.md
note: Cybersécurité du quotidien
up:
- - Cybersécurité du quotidien
  - ../index.md
- - Partie III — Mobilité, espaces publics et risques physiques
  - index.md
---

Le Wi-Fi public (café, hôtel, aéroport, train, coworking) est pratique, et il traîne une très mauvaise réputation. Il est pourtant **moins dangereux qu'il y a dix ans**, parce que presque tous les sites et applications chiffrent désormais leurs échanges : quelqu'un qui écoute le réseau ne lit plus vos messages ni vos mots de passe.[^q11-eff] Il reste un réseau que vous ne contrôlez pas. Le danger n'a pas disparu, il est passé de l'écoute au **piège** — ni paranoïa ni naïveté.

## Ce qui peut encore arriver

Le plus connu est le **jumeau malveillant**, ou *Evil Twin* : un faux point d'accès qui porte le même nom que le Wi-Fi légitime, « Starbucks_WiFi_Free » à côté du vrai « Starbucks WiFi ». Le téléphone s'y connecte, et tout le trafic passe par l'attaquant. Rien ne distingue les deux à l'écran.

Vient ensuite le **portail captif piégé**, qui est le risque le plus concret. La page d'accueil du Wi-Fi, celle qui demande d'accepter les conditions, est falsifiée pour réclamer un mot de passe Google, un numéro de carte ou l'installation d'un « certificat ». Le chiffrement n'y change rien, puisque c'est vous qui donnez l'information.

Un réseau hostile peut aussi vous **rediriger** vers une copie de site. Le navigateur s'en aperçoit et affiche une **alerte de certificat** : ne jamais passer outre, même si l'on est pressé de prendre son train.

Deux risques plus discrets complètent le tableau. L'exploitant du réseau voit **quels services vous contactez**, même s'il n'en lit pas le contenu. Et votre **ordinateur** peut être visible des autres clients, avec ses dossiers partagés, si le réseau n'isole pas les appareils les uns des autres.

## Les bons réflexes

Le premier choix reste le **partage de connexion 4G/5G** depuis le téléphone, surtout pour la banque et les démarches. Le réseau mobile est nettement plus difficile à piéger qu'un Wi-Fi de café, et la plupart des forfaits le permettent sans surcoût. C'est le premier réflexe à acquérir.

Si l'on utilise malgré tout le Wi-Fi public, quelques gestes ferment l'essentiel des pièges :

- **Portail captif** : une adresse email secondaire à la rigueur, jamais un mot de passe existant, jamais une carte bancaire pour « vérifier l'identité ».
- **Alerte de sécurité du navigateur** : on quitte le réseau, on ne clique pas sur « continuer quand même ».
- **Sur Windows** : classer le réseau en **Public**, ce qui coupe la découverte et le partage.
- **Après usage** : « oublier » le réseau, sinon le téléphone s'y reconnectera tout seul la prochaine fois, ou se connectera à n'importe quel réseau qui porte le même nom.

Un appareil **à jour** reste la meilleure protection contre un réseau hostile, puisque c'est par ses failles qu'une attaque directe devrait passer.

## Et le VPN ?

Un VPN chiffre le trafic entre l'appareil et le serveur du VPN. Le café ou l'hôtel ne voit alors plus les services que vous contactez, et un point d'accès piégé n'en apprend pas davantage. C'est utile, mais beaucoup moins que ne le promet la publicité.

Il ne protège en effet PAS contre l'hameçonnage, les logiciels malveillants, les sites frauduleux ni un faux conseiller, et il ne rend pas anonyme. Le faux sentiment de sécurité est son principal défaut : « j'ai un VPN donc je suis protégé ». Le VPN protège le canal, pas l'utilisateur.

Il déplace aussi la confiance. C'est désormais le fournisseur du VPN qui voit vos connexions. Un VPN gratuit inconnu est donc souvent pire que pas de VPN du tout, car il faut bien qu'il gagne sa vie, et votre trafic peut être ce qu'il vend. Si vous en avez besoin, choisir un fournisseur payant réputé (Proton VPN, Mullvad). Proton propose aussi une offre gratuite sérieuse.

Pour aller plus loin (DNS chiffré, métadonnées, niveaux de protection) : voir le cours *OPSEC & Privacy*.

[^q11-eff]: Electronic Frontier Foundation, [Why Public Wi-Fi is a Lot Safer Than You Think](https://www.eff.org/deeplinks/2020/01/why-public-wi-fi-lot-safer-you-think), 2020.

---

<a id="chapitre-12"></a>
