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

Le Wi-Fi public (café, hôtel, aéroport, train) est **moins dangereux qu'il y a dix ans**, parce que presque tous les sites et applications chiffrent désormais leurs échanges.[^q11-eff] Il reste un réseau que vous ne contrôlez pas : le danger est passé de l'écoute au **piège**.

## Ce qui peut encore arriver

- **Le jumeau malveillant (Evil Twin)** : un faux point d'accès porte le même nom que le vrai. Rien ne les distingue à l'écran.
- **Le portail captif piégé** : la page d'accueil du Wi-Fi réclame un mot de passe Google, un numéro de carte ou l'installation d'un « certificat ». C'est le risque le plus concret.
- **La redirection** : le réseau peut vous envoyer vers une copie de site. Le navigateur affiche alors une **alerte de certificat** : ne jamais passer outre.
- **La curiosité du réseau** : l'exploitant voit quels services vous contactez, même s'il n'en lit pas le contenu.
- **L'accès direct à votre ordinateur** : dossiers partagés ou services ouverts, visibles des autres clients si le réseau n'isole pas les appareils.

## Les bons réflexes

- **Premier choix : le partage de connexion 4G/5G**, surtout pour la banque et les démarches.
- **Portail captif** : une adresse email secondaire à la rigueur, jamais un mot de passe existant, jamais une carte bancaire pour « vérifier l'identité ».
- **Alerte de sécurité du navigateur** : on quitte le réseau, on ne clique pas sur « continuer quand même ».
- **Sur Windows** : classer le réseau en **Public**, ce qui coupe la découverte et le partage.
- **Oublier le réseau** après usage, pour que le téléphone ne s'y reconnecte pas tout seul.
- **Appareils à jour** : c'est la meilleure protection contre un réseau hostile.

## Et le VPN ?

- **Ce qu'il fait** : il chiffre le trafic jusqu'au serveur du VPN. Le café ou l'hôtel ne voit plus les services contactés.
- **Ce qu'il ne fait pas** : il ne protège ni de l'hameçonnage, ni des logiciels malveillants, ni d'un faux conseiller. Il ne rend pas anonyme.
- **Ce qu'il déplace** : c'est le fournisseur du VPN qui voit désormais vos connexions. Un VPN gratuit inconnu est souvent pire que pas de VPN.
- **Si besoin** : un fournisseur payant réputé (Proton VPN, Mullvad). Proton propose aussi une offre gratuite sérieuse.

Pour aller plus loin (DNS chiffré, métadonnées, niveaux de protection) : voir le cours *OPSEC & Privacy*.

[^q11-eff]: Electronic Frontier Foundation, [Why Public Wi-Fi is a Lot Safer Than You Think](https://www.eff.org/deeplinks/2020/01/why-public-wi-fi-lot-safer-you-think), 2020.

---

<a id="chapitre-12"></a>
