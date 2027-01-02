---
title: 'Chapitre 51 — Mesures 7.1 à 7.14 : les lieux et le matériel'
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome III, Comprendre et appliquer les normes.md
note: GRC — Tome III, Comprendre et appliquer les normes
up:
- - GRC — Tome III, Comprendre et appliquer les normes
  - ../index.md
- - Partie IX — ISO 27002, les 93 mesures expliquées
  - index.md
---

Une entreprise peut dépenser 300 000 euros en outils de détection et laisser la porte du local technique ouverte avec un extincteur. Les quatorze mesures physiques paraissent démodées. Elles sont pourtant les seules qui arrêtent quelqu'un qui marche.

## 51.1 Les limites et les entrées : 7.1 à 7.4

**7.1 Périmètres physiques.** Le but est de savoir où commence la zone à protéger. On dessine des zones sur un plan : public, bureaux, sensible. Chaque passage vers une zone plus sensible demande un contrôle de plus. *Preuve :* le plan, puis une visite qui le confirme. *Erreur fréquente :* une porte blindée dans une cloison de plâtre, avec un faux plafond qui passe au-dessus.

**7.2 Entrées physiques.** Le but est que seules les bonnes personnes entrent, et que l'on sache qui est venu. Badge nominatif, registre des visiteurs, accompagnement, surveillance des livraisons. *Preuve :* la liste des badges rapprochée des présents, les badges des personnes parties désactivés. *Erreur fréquente :* tenir la porte par politesse. On ne demande pas aux gens d'être impolis, on leur donne une phrase : « Je vous accompagne à l'accueil. »

**7.3 Bureaux, salles et équipements.** Le but est que l'usage d'un local ne se devine pas et ne se voie pas. Pas de pancarte « Salle serveurs » sur la rue, pas d'écran tourné vers une vitre au rez-de-chaussée. *Preuve :* un tour du bâtiment, à pied, de l'extérieur. *Erreur fréquente :* le plan d'évacuation affiché dans le hall, qui indique l'emplacement de chaque local technique.

**7.4 Surveillance des locaux.** Le but est de détecter une intrusion, pas seulement de la décourager. Alarme, caméras, rondes, journaux du contrôle d'accès. En France, filmer des salariés ou le public obéit à des règles précises (chapitre 73). *Preuve :* une alarme testée, et quelqu'un qui reçoit l'alerte la nuit. *Erreur fréquente :* des caméras qui enregistrent parfaitement et que personne ne consulte.

## 51.2 Le feu, l'eau, le courant : 7.5, 7.8, 7.11 à 7.13

**7.5 Menaces physiques et environnementales.** Le but est de tenir compte du lieu réel : rivière, entrepôt voisin, chaleur, manifestation. En mars 2021, un incendie a détruit un centre de données d'OVHcloud à Strasbourg. Des clients ont perdu leurs données parce que leur copie se trouvait sur le même site, ou qu'ils n'en avaient pas. *Preuve :* l'étude du site et les dispositifs testés. *Erreur fréquente :* consulter la carte des inondations après l'achat.

**7.8 Emplacement et protection du matériel.** Le but est de réduire les dommages et les accès opportunistes. On ne place pas un commutateur dans un placard à balais, sous une arrivée d'eau. *Preuve :* la visite des locaux techniques d'étage, toujours plus parlante que celle de la belle salle principale. *Erreur fréquente :* n'avoir jamais visité les sites secondaires.

**7.11 Services généraux.** Le but est de survivre à une coupure d'électricité, d'eau, de climatisation ou de télécommunications. Onduleurs, groupe électrogène, double arrivée, contrats d'entretien. *Preuve :* un essai en charge, pas un simple démarrage à vide. *Erreur fréquente :* un groupe électrogène en parfait état et un réservoir vide.

**7.12 Câblage.** Le but est d'éviter l'écoute, la coupure et le branchement discret. Chemins séparés, baies fermées, prises inutilisées désactivées. *Preuve :* une prise réseau de salle d'attente, essayée devant l'auditeur. *Erreur fréquente :* deux liaisons « redondantes » qui passent dans la même tranchée. La pelleteuse coupe les deux.

**7.13 Maintenance du matériel.** Le but est que l'équipement dure et que le technicien de passage ne reparte pas avec des données. *Preuve :* le calendrier d'entretien, l'identité et l'accompagnement des intervenants. *Erreur fréquente :* renvoyer en garantie un disque plein.

## 51.3 Le travail au quotidien : 7.6, 7.7, 7.9

**7.6 Travail dans les zones sécurisées.** Le but est que les règles continuent une fois la porte passée : pas de travail isolé sans que quelqu'un le sache, pas de photo, pas de visiteur seul. *Preuve :* les consignes affichées et connues. *Erreur fréquente :* la salle serveurs qui sert aussi de stock de chaises.

**7.7 Bureau propre et écran verrouillé.** Le but est qu'un passant ne lise ni n'emporte rien. Verrouillage automatique, imprimante qui attend le badge, tableau blanc effacé. *Preuve :* une ronde à 19 heures. *Erreur fréquente :* en faire une affaire de rangement et humilier les gens. Un mot discret suffit : « Votre écran était ouvert, je l'ai verrouillé. »

**7.9 Matériel hors des locaux.** Le but est de protéger ce qui voyage : portables, téléphones, prototypes, mais aussi équipements installés chez un client ou sur un poteau. Chiffrement, effacement à distance, déclaration de perte sans reproche. *Preuve :* le taux de chiffrement et le traitement d'une perte réelle. *Erreur fréquente :* attendre le lundi pour signaler un vol du vendredi, par crainte du chef.

## 51.4 Les supports et leur fin : 7.10 et 7.14

**7.10 Supports de stockage.** Le but est de maîtriser une clé, un disque ou une bande pendant toute sa vie : achat, usage, transport, destruction. *Preuve :* la règle et la liste des supports autorisés. *Erreur fréquente :* interdire les clés USB et oublier la machine-outil qui ne reçoit ses programmes que par clé. L'exception se traite, avec une station de contrôle.

**7.14 Mise au rebut et réutilisation.** Le but est qu'aucune donnée ne parte avec l'appareil. On efface selon une méthode adaptée au support, on détruit ce qui ne peut pas l'être, et l'on garde l'attestation avec les numéros de série. *Preuve :* dix numéros de série du bordereau retrouvés dans l'inventaire. *Erreur fréquente :* oublier les photocopieurs et les pare-feu. Ils ont eux aussi une mémoire.
