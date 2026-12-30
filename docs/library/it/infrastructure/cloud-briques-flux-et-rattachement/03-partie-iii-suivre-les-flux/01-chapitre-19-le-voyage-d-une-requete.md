---
title: Chapitre 19 — Le voyage d'une requête
source: IT/06 Infrastructure & architecture/Cloud/Cloud — briques, flux et rattachement.md
note: Cloud — briques, flux et rattachement
up:
- - Cloud — briques, flux et rattachement
  - ../index.md
- - Partie III — Suivre les flux
  - index.md
---

## 19.1 Une cliente ouvre le portail

Une pharmacienne ouvre le portail client de HELIOMED pour télécharger une notice. Il se passe environ trois cents millisecondes entre son clic et l'affichage. Voici ce qui a lieu pendant ce temps.

```mermaid
flowchart TB
  N["Navigateur"] -->|1. adresse ?| D["DNS"]
  D -->|2. la plus proche| N
  N -->|3. requête chiffrée| C["CDN et pare-feu applicatif<br/>copie disponible ? requête suspecte ?"]
  C -->|4. transmission à la région| R["Répartiteur de charge"]
  R -->|5. un exemplaire en bonne santé| A["Application"]
  A -->|6. cette cliente a-t-elle le droit ?| B["Base gérée"]
  A -.->|7. page et lien signé, 5 minutes| N
  N -->|8. téléchargement direct| S["Stockage objet<br/>notice de 20 Mo"]
```


## 19.2 Étape par étape

**Le nom.** Le navigateur demande une adresse au DNS. La réponse le conduit vers un point de présence proche, et non vers la région où se trouve l'application.

**L'entrée.** Le CDN termine la connexion chiffrée. S'il possède une copie de l'élément demandé, il répond aussitôt et le voyage s'arrête là. Sinon, le WAF examine la requête, puis la transmet.

**La répartition.** Le répartiteur choisit un exemplaire en bonne santé. Il ajoute un en-tête contenant l'adresse d'origine de la visiteuse, car l'application ne voit plus que lui.

**Le traitement.** L'application vérifie la session, interroge la base et construit la réponse. Elle utilise sa propre identité, sans mot de passe écrit.

**Le fichier.** La notice pèse vingt mégaoctets. L'application ne la transporte pas : elle remet un lien signé, valable cinq minutes, et le navigateur va chercher le fichier directement dans le stockage.

## 19.3 Ce que ce voyage apprend

À chaque étape, on peut poser les trois mêmes questions : *qui parle à qui, comment prouve-t-il son identité, et où cela laisse-t-il une trace ?*

L'exercice révèle vite des défauts. Chez HELIOMED, le répartiteur acceptait les connexions du monde entier et non celles du seul CDN. Un attaquant qui connaissait son adresse pouvait contourner le pare-feu applicatif. Le schéma officiel montrait une chaîne ; la réalité offrait un raccourci.

## 19.4 Lire une panne

La même chaîne sert à diagnostiquer. Un nom introuvable oriente vers le DNS. Une erreur *502* ou *503* indique que le répartiteur a répondu, mais n'a trouvé personne derrière. Une erreur *504* signifie que quelqu'un a mis trop longtemps. Une erreur *403* sur le téléchargement évoque un lien expiré ou un droit manquant. On sait ainsi où regarder avant même d'ouvrir la console.

## 19.5 Refaire l'exercice soi-même

Prenez une application que vous utilisez et complétez ce tableau. Il tient sur une feuille, et il est étonnamment difficile à remplir la première fois.

| Étape | De | Vers | Identité présentée | Chiffré ? | Trace |
|---|---|---|---|---|---|
| 1 | Navigateur | CDN | Session de l'utilisatrice | Oui | Journal d'accès |
| 2 | CDN | Répartiteur | En-tête secret | Oui | Journal du répartiteur |
| 3 | Répartiteur | Application | *Aucune* | *Non* | Journal d'application |
| 4 | Application | Base | Identité managée | Oui | Journal de la base |
| 5 | Navigateur | Stockage | Lien signé | Oui | Journal d'accès aux objets |

Les cases en italique sont les plus intéressantes. Elles ne signalent pas forcément une faute, mais une hypothèse : « le réseau interne est sûr ». Une hypothèse se discute et s'écrit.

## 19.6 Les flux invisibles

Le voyage visible n'est qu'une partie de l'histoire. Autour de lui circulent des flux que les schémas omettent : la mise à jour des bibliothèques, l'envoi des journaux, le renouvellement du certificat, l'appel à un service de paiement, la statistique de visite chargée depuis un tiers, la supervision qui interroge la page de contrôle.

Ce sont souvent eux qui surprennent. Un script de mesure d'audience placé sur la page peut lire ce que tape la cliente. Une dépendance téléchargée au démarrage peut empêcher tout redémarrage le jour où son site est en panne. On ajoute donc une seconde couleur sur le dessin, pour ces flux de service.
