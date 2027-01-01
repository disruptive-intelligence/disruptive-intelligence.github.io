---
title: Chapitre 17 — Bâtir le dossier d'investissement
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/Stratégie et pilotage de la cybersécurité.md
note: Stratégie et pilotage de la cybersécurité
up:
- - Stratégie et pilotage de la cybersécurité
  - ../index.md
- - Partie IV — Le budget
  - index.md
---

## 17.1 Ce que le lecteur cherche

Un **dossier d'investissement** (*business case*) répond à une question : pourquoi mettre cet argent ici plutôt qu'ailleurs ? La personne qui le lit compare la demande à une nouvelle machine, à deux commerciaux, au remboursement d'un emprunt. Elle cherche le montant, le gain, le délai, l'incertitude, et ce qui se passe si l'on ne fait rien.

## 17.2 L'exemple complet : reprise et accès

Sofia Renard regroupe deux chantiers de trois ans, « identités et accès » et « sauvegarde et reprise ». Coût total : 270 K€ + 250 K€, soit 520 K€, ou environ **173 K€ par an**.

Elle estime ensuite le scénario d'arrêt général, avec la production et la finance.

| | Sans le projet | Avec le projet |
|---|---:|---:|
| Durée d'arrêt | 12 jours | 4 jours |
| Perte d'activité, à 300 K€ par jour | 3,6 M€ | 1,2 M€ |
| Reconstruction | 1,2 M€ | 0,6 M€ |
| **Coût si l'incident survient** | **4,8 M€** | **1,8 M€** |
| Chance de survenir dans l'année | 10 % | 5 % |
| **Perte moyenne par an** | **480 K€** | **90 K€** |

Le projet évite en moyenne 390 K€ par an pour 173 K€ dépensés. Il reste juste au-dessous du plafond de Gordon et Loeb : 37 % de 480 K€ font 178 K€.

## 17.3 Attaquer son propre calcul

Le chiffre fragile est la probabilité de 10 %. Personne ne la connaît. Plutôt que de la défendre, on cherche le point où la conclusion bascule. Le projet évite 3,9 M€ multipliés par la probabilité initiale, si l'on garde l'hypothèse d'un risque divisé par deux. Il est rentable tant que ce produit dépasse 173 K€, donc tant que la probabilité dépasse **4,4 % par an**, soit un incident tous les 23 ans.

La question posée à la direction devient : « pensez-vous qu'une entreprise comme la nôtre subit un arrêt général moins d'une fois tous les vingt-trois ans ? » Chacun peut y répondre avec son expérience. La conclusion ne repose plus sur la parole de l'experte.

On présente aussi le cas extrême. Trente jours d'arrêt coûteraient 9 M€ et 1,5 M€ de reconstruction. La moitié du résultat annuel de l'entreprise disparaîtrait, et sa trésorerie serait dépassée. Une moyenne ne montre pas cela.

## 17.4 Le retour sur investissement, avec prudence

Le **ROSI** (*Return on Security Investment*) divise le gain net par la dépense. Ici : (390 − 173) / 173, soit environ 125 %. Le calcul est juste et le chiffre est dangereux. Il donne l'apparence d'un placement dont les revenus tomberaient chaque année, alors que le gain prend la forme d'un événement qui n'arrive pas.

Un directeur financier expérimenté accueille mal un ROSI à trois chiffres. Il accueille bien une fourchette, un point de bascule et une hypothèse reconnue comme fragile. On ajoute les gains certains, même modestes, parce qu'ils se vérifient : 40 K€ de licences supprimées, 900 heures de création de comptes économisées, une franchise d'assurance réduite.

## 17.5 Les trois options

Le dossier présente toujours une option « ne rien faire », décrite honnêtement avec son coût. Il présente ensuite l'option recommandée et une option intermédiaire réellement viable. Une fausse option, placée là pour faire paraître raisonnable celle que l'on veut, se remarque et coûte la confiance.

---
