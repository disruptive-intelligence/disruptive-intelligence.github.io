---
title: Chapitre 42 — La souveraineté sans slogan
source: IT/06 Infrastructure & architecture/Cloud/Cloud — briques, flux et rattachement.md
note: Cloud — briques, flux et rattachement
up:
- - Cloud — briques, flux et rattachement
  - ../index.md
- - Partie VII — Décider et gouverner
  - index.md
---

## 42.1 Quatre questions différentes

Le mot « souverain » mélange quatre sujets. Les séparer éclaire presque tous les débats.

**Où sont les données ?** C'est la localisation. Tous les grands fournisseurs proposent des régions européennes.

**Quel droit peut obliger le fournisseur ?** Une société américaine reste soumise au droit américain, même pour des données conservées à Paris. Devant une commission du Sénat, en juin 2025, un responsable juridique de Microsoft France a reconnu sous serment ne pas pouvoir *garantir* que des données ne seraient jamais transmises aux autorités américaines sans l'accord des autorités françaises, en précisant que cela ne s'était jamais produit[^c42-senat].

**Qui peut éteindre ?** Un fournisseur peut suspendre un service pour une raison commerciale, technique ou politique. Cette crainte, longtemps théorique, est devenue un sujet de direction.

**Qui maîtrise la technologie ?** Un service exploité par une société française avec un logiciel étranger dépend encore de ses mises à jour.

## 42.2 Les réponses du marché

| Type d'offre | Exemple | Répond à |
|---|---|---|
| Région européenne d'un fournisseur étranger | Régions de Paris ou Francfort | Localisation |
| Cloud européen séparé, filiale d'un groupe étranger | AWS European Sovereign Cloud, ouvert en Allemagne en janvier 2026 | Localisation, exploitation, en partie l'arrêt |
| Technologie étrangère, exploitant français | S3NS (Thales et Google), Bleu (Orange, Capgemini et Microsoft) | Localisation, droit, exploitation |
| Fournisseur et technologie européens | OVHcloud, Scaleway, Outscale, Cloud Temple et d'autres | Les quatre, à des degrés variables |

Le tableau classe des catégories ; il ne juge pas chaque produit. Un même fournisseur peut avoir une offre qualifiée et dix qui ne le sont pas.

## 42.3 SecNumCloud

En France, l'ANSSI délivre la qualification **SecNumCloud**. Elle vérifie la sécurité technique et l'organisation, et exige depuis sa version 3.2 une protection contre les droits extérieurs à l'Union européenne, par des critères de siège, de capital et de contrôle.

Fin 2026, plusieurs offres d'OVHcloud, d'Outscale, de Cloud Temple et de S3NS figuraient parmi les services qualifiés, tandis que Bleu visait une qualification pour la fin de l'année[^c42-bleu]. La liste change vite. On consulte donc le catalogue de l'ANSSI[^c42-snc] et l'on vérifie que la qualification couvre *le service précis* que l'on veut acheter, et non seulement la marque.

La qualification ne fait pas tout. Vos droits trop larges, vos stockages ouverts et vos sauvegardes absentes restent les vôtres.

## 42.4 L'Europe

Le schéma européen de certification du cloud, l'**EUCS**, est discuté depuis des années et n'est toujours pas adopté, faute d'accord sur la souveraineté. La Commission a proposé le 3 juin 2026 un règlement sur le cloud et l'intelligence artificielle, le **CADA**, avec quatre niveaux d'assurance croissants[^c42-cada]. Le texte est en négociation. On n'achète pas aujourd'hui sur la base d'une proposition, mais on évite un engagement de cinq ans qui l'ignorerait.

## 42.5 Décider

On classe d'abord les *données et les services*, puis on choisit le niveau. Le plan des menus de la cantine et le dossier d'un brevet n'ont pas les mêmes besoins. Tout placer au niveau le plus élevé coûte cher et prive les équipes d'outils. Tout placer au plus bas expose l'essentiel.

## 42.6 Classer avant de choisir

HELIOMED a rangé ses traitements en trois familles, avec les métiers et non entre informaticiens.

| Famille | Exemples | Exigence retenue |
|---|---|---|
| Ordinaire | Menus, catalogue public, réservation de salles | Union européenne, bonne sécurité |
| Sensible | Données de santé, ressources humaines, contrats | Hébergeur certifié si nécessaire, clés contrôlées, transfert encadré |
| Critique | Procédés de fabrication, dossiers de brevets, plans de crise | Protection contre les droits extérieurs, ou conservation en interne |

La troisième famille ne représentait que 4 % du volume. En la traitant à part, on a évité deux erreurs coûteuses : tout enfermer, ou tout exposer.

## 42.7 Ce que peut le chiffrement, et ce qu'il ne peut pas

On entend que « le chiffrement règle la question du droit américain ». C'est vrai pour un *entrepôt* : si le client garde seul la clé, le fournisseur ne peut remettre que des données illisibles. C'est beaucoup moins vrai pour un *traitement* : une messagerie qui affiche, cherche et filtre les messages doit pouvoir les lire à un moment ou à un autre.

On demande donc, pour chaque service, à quel endroit exact et pendant combien de temps les données apparaissent en clair. La réponse sépare les solutions sérieuses des arguments de brochure.

## 42.8 L'arrêt, un risque à préparer sobrement

Imaginez que votre principal fournisseur vous annonce une interruption dans trente jours, pour une raison que vous ne maîtrisez pas. Quels services s'arrêtent ? Lesquels ont une solution de remplacement ? Où est la dernière copie utilisable *sans lui* ?

L'exercice se fait sur table, en deux heures, et n'exige aucune prise de position politique. Il révèle généralement que l'annuaire et la messagerie sont les deux dépendances les plus profondes, bien avant les machines virtuelles, dont tout le monde parlait.

> **À retenir.** Localisation, droit, arrêt, technologie : demandez à laquelle des quatre questions une offre « souveraine » répond, et ce qu'elle laisse ouvert.

[^c42-senat]: The Register, *Microsoft exec admits it 'cannot guarantee' data sovereignty*, juillet 2025. https://www.theregister.com/2025/07/25/microsoft_admits_it_cannot_guarantee/
[^c42-bleu]: Next, *SecNumCloud : Bleu vise désormais une qualification pour la fin d'année*, octobre 2026. https://next.ink/260765/secnumcloud-bleu-vise-desormais-une-qualification-pour-la-fin-dannee/
[^c42-snc]: ANSSI, *SecNumCloud*. https://cyber.gouv.fr/secnumcloud
[^c42-cada]: Jones Day, *European Commission's Proposed Cloud Sovereignty Framework*, juin 2026. https://www.jonesday.com/en/insights/2026/06/european-commissions-proposed-cloud-sovereignty-framework-creates-new-compliance-tiers-for-software-providers
