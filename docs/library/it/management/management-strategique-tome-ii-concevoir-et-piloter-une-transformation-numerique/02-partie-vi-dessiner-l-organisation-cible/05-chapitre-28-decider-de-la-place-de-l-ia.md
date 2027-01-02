---
title: Chapitre 28 — Décider de la place de l'IA
source: IT/10 Management & stratégie/Management stratégique — Tome II, Concevoir et piloter une transformation numérique.md
note: Management stratégique — Tome II, Concevoir et piloter une transformation numérique
up:
- - Management stratégique — Tome II, Concevoir et piloter une transformation numérique
  - ../index.md
- - Partie VI — Dessiner l'organisation cible
  - index.md
---

## 28.1 « Il trouve 95 % des cas »

M8. L'éditeur ajoute une fonction à son offre : une IA lit les demandes des hôpitaux et signale les pannes critiques. *« Elle en trouve 95 % »*, annonce la plaquette. Olivier Sarre est conquis : une bonne partie de son équipe passe ses matinées à trier.

La même plaquette précise, en plus petit, que l'outil classe correctement 90 % des demandes non critiques.

HELIOMED reçoit 1 000 demandes par mois, dont 60 critiques. Quand l'IA dira « critique », aura-t-elle raison ? Faites une estimation avant de lire.

## 28.2 Le calcul que la plaquette ne fait pas

Posons les nombres.

- Sur **60** demandes critiques, l'IA en signale 95 %, soit **57**. Elle en manque **3**.
- Sur **940** demandes ordinaires, elle se trompe dans 10 % des cas, soit **94** fausses alertes.
- Elle signale donc 57 + 94 = **151** demandes, dont 57 vraies. Quand elle dit « critique », elle a raison **38 fois sur 100**.

Le chiffre de 95 % est exact. Il répond à la question *« parmi les vraies pannes critiques, combien sont trouvées ? »* (la **sensibilité**). Celui qui traite l'alerte se pose l'autre : *« parmi celles qui sont signalées, combien sont vraies ? »* (la **précision**). Quand l'événement est rare, l'écart entre les deux est considérable, et il l'est pour n'importe quel détecteur, humain, règle ou modèle. Les équipes de sécurité le connaissent bien : c'est l'origine de la fatigue des alertes.

Est-ce un mauvais outil ? Cela dépend de ce que l'on en fait. Relire 151 demandes au lieu de 1 000 est un progrès considérable. Traiter les 849 autres comme sans danger signifie que **trois pannes critiques par mois** passeront en file normale. Toute la décision est là, et elle n'est pas technique.

## 28.3 Trois niveaux, du plus simple au plus risqué

**La règle.** « Si l'hôpital coche *tout le service est privé de surveillance*, la demande est critique. » Elle est transparente, vérifiable, presque gratuite, et stupide hors des cas prévus. **On commence toujours par elle** : elle fixe le niveau que l'IA doit dépasser pour se justifier.

**L'assistance.** L'outil propose, une personne décide. Il classe, résume, rédige un brouillon. Le risque principal est que la personne cesse de décider.

**La délégation à un agent.** L'outil *agit* : il ouvre un accès, commande une pièce, répond à l'hôpital. Il n'y a plus personne entre l'erreur et sa conséquence.

Le passage d'un niveau à l'autre se décide selon trois questions. *Une erreur se voit-elle ? Peut-on la réparer ? Combien peut-il s'en produire avant qu'on s'en aperçoive ?*

| | Erreur visible et réparable | Erreur discrète ou irréversible |
|---|---|---|
| **Règle claire, cas fréquents** | Règle automatique | Règle, puis contrôle par échantillon |
| **Jugement nécessaire** | Assistance ; délégation limitée à l'essai | **Assistance seulement**, avec vérification réelle |

Pour HELIOMED : règle pour les cas évidents, assistance pour le reste, et aucune délégation pour l'ouverture d'un accès à un dispositif médical.

## 28.4 L'humain dans la boucle, et pourquoi il ne suffit pas

« Il y aura toujours un humain qui valide » est la phrase la plus rassurante et la moins vérifiée de ces projets. Le **biais d'automatisation** est la tendance à suivre la proposition d'une machine, y compris contre son propre jugement. Une revue de la littérature portant surtout sur l'aide à la décision en santé conclut que des conseils erronés augmentent le risque d'erreur par rapport à l'absence de conseil[^c28-goddard].

Une validation humaine n'est réelle que si quatre conditions sont réunies.

- La personne a **le temps** : combien de secondes par décision ?
- Elle a **l'information** : voit-elle la demande d'origine, ou seulement le résumé produit par l'outil ?
- Elle a **le pouvoir** : peut-elle dire non sans se justifier davantage que pour dire oui ?
- Elle garde **la compétence** : saurait-elle faire le travail sans l'outil ?

Un contrôle simple le vérifie : glisser chaque mois quelques erreurs connues parmi les propositions, **en l'annonçant à l'avance**, et compter celles qui sont arrêtées. Si personne ne les voit, il n'y a pas d'humain dans la boucle. Il y a une signature.

## 28.5 Qui répond de l'erreur ?

L'organisation qui se sert de l'outil. Au Canada, un passager a obtenu réparation après avoir suivi l'information fausse donnée par l'assistant conversationnel d'Air Canada. L'entreprise avait soutenu que l'outil était responsable de ses propres propos ; le tribunal a rejeté l'argument[^c28-moffatt]. La décision est celle d'une petite juridiction et ne lie personne en Europe. Le raisonnement est difficile à contester.

Dans l'Union européenne, le règlement sur l'IA impose des obligations selon le niveau de risque du système et le rôle de chacun, fournisseur ou **déployeur** (celui qui l'utilise). Son calendrier a été modifié par un règlement publié en juillet 2026 : les exigences applicables aux systèmes à haut risque sont reportées au 2 décembre 2027 pour ceux de l'annexe III, et au 2 août 2028 pour ceux qui sont intégrés à des produits déjà réglementés, dont les dispositifs médicaux[^c28-aiact]. D'autres obligations s'appliquent déjà, notamment de transparence. Une IA qui trie des demandes de maintenance n'a pas le même statut qu'une IA intégrée à la pompe, et la frontière se vérifie avec Hélène Fabre et un juriste.

Le calendrier juridique ne doit pas masquer l'essentiel. Même sans aucun texte, HELIOMED répond vis-à-vis de l'hôpital d'une panne critique mal classée.

## 28.6 Deux lectures de l'effet sur le travail

Pour les uns, l'IA enlève les tâches répétitives et rend du temps pour le jugement. Pour les autres, elle retire aux débutants les tâches simples par lesquelles on apprenait le métier, et laisse aux confirmés la vérification, qui fatigue sans former.

Les deux effets sont observables, parfois dans la même équipe. Le fait qui les départage est l'**organisation du travail qui accompagne l'outil**. Si les heures libérées servent à former et si les débutants traitent encore une part des cas sans assistance, la première lecture a une chance. Si l'on réduit l'effectif en proportion du gain annoncé, la seconde est certaine.

## 28.7 Une méthode : la fiche de délégation

Avant toute mise en service, huit lignes.

1. **Tâche** exacte confiée à l'outil, et tâches exclues.
2. **Comparaison** : que fait une règle simple ? que font nos agents aujourd'hui, erreurs comprises ?
3. **Essai** sur *nos* données, avec les cas rares et graves.
4. **Coût d'une erreur** de chaque type : alerte manquée, fausse alerte.
5. **Limites d'action** : ce que l'outil ne peut techniquement pas faire.
6. **Recours** : comment une personne conteste, et auprès de qui.
7. **Arrêt** : qui peut le couper, en combien de temps, et comment travaille-t-on ensuite ?
8. **Savoir-faire** : comment garde-t-on des gens capables de s'en passer ?

Application à HELIOMED. La règle simple, essayée sur trois mois d'historique, trouve 54 pannes critiques sur 60 et produit 188 fausses alertes. L'IA en trouve 57 et en produit 94. Elle est donc meilleure. Décision : elle **classe** les demandes, sans en écarter aucune. Les 151 signalées sont lues en premier. Les 849 autres sont lues aussi, plus tard dans l'heure. On ne gagne pas de temps de lecture. On gagne un **ordre**, donc du délai sur les cas graves. C'est un bénéfice plus modeste que celui de la plaquette, et il est réel.

```mermaid
flowchart TD
    R["Une règle simple suffit-elle ?"] -- oui --> G["Garder la règle"]
    R -- non --> E{"L'erreur se voit-elle<br/>et se répare-t-elle ?"}
    E -- non --> H["Assistance seulement :<br/>une personne décide, avec du temps"]
    E -- oui --> N{"Combien d'erreurs<br/>avant que l'on s'en aperçoive ?"}
    N -- "beaucoup" --> H
    N -- "très peu" --> D["Délégation limitée,<br/>avec un arrêt essayé"]
    H --> S["Recours, mesure régulière,<br/>compétence entretenue"]
    D --> S
```


*On part de la règle la plus simple. Chaque niveau supplémentaire doit prouver ce qu'il apporte de plus que le précédent.*

**Là où la méthode se retourne.** Pour un usage sans conséquence, comme reformuler un courriel interne, huit lignes sont excessives : une règle de bon usage et l'interdiction d'y coller des données sensibles suffisent. Chez Atelier Martin, le patron fait rédiger ses devis par un assistant et les relit en entier, parce qu'il connaît ses prix. Son contrôle humain est bien meilleur que celui de beaucoup de grandes organisations. Il signe, et c'est son argent.

## 28.8 Exercice : la détection de fraude aux aides

On propose à Rivemont une IA qui repère les dossiers frauduleux. Elle détecte 80 % des fraudes et signale à tort 5 % des dossiers honnêtes. Les vérifications antérieures laissent penser qu'environ 1 % des 4 800 demandes annuelles sont frauduleuses. Un dossier signalé est suspendu en attendant une vérification de trois semaines.

**À produire :** le nombre de fraudes trouvées, le nombre de familles suspendues à tort, et votre recommandation.

??? success "Corrigé"

    *Fraudes :* 1 % de 4 800 = 48. Détectées : 80 %, soit **38**. Manquées : 10.
    *Dossiers honnêtes :* 4 752. Signalés à tort : 5 %, soit **238**.
    *Précision :* 38 / (38 + 238) = **14 %**. Six dossiers suspendus sur sept sont honnêtes.

    La conséquence n'est pas symétrique : 238 familles privées d'une aide pendant trois semaines, pour 38 fraudes.

    *Recommandation possible.* Ne pas suspendre. Utiliser le signalement, au plus, pour demander une pièce complémentaire *pendant* que l'aide est versée, et comparer ses résultats à un tirage au hasard. Vérifier qui sont les 238 : si certains quartiers ou situations familiales y sont surreprésentés, l'outil pose un problème d'égalité. Une décision administrative individuelle fondée sur un traitement algorithmique ouvre en outre des obligations d'information de l'usager, à examiner avec un juriste.

    Refuser complètement est également solide : 48 fraudes supposées par an justifient peut-être une amélioration du formulaire plutôt qu'un modèle.

    **Erreur fréquente.** Dire que l'outil « se trompe 5 % du temps ».

## 28.9 À retenir

Un bon taux de détection peut donner une majorité de fausses alertes quand l'événement est rare. On compare l'IA à une règle simple et au travail actuel. On choisit entre règle, assistance et délégation selon la visibilité et la réversibilité des erreurs. Une validation humaine se vérifie. L'organisation répond de ce que fait l'outil.

**Question de transfert.** Parmi les alertes que votre équipe reçoit chaque jour, quelle part est vraie ? Qui le sait ?

**Pour continuer.** Chapitre 55 pour le maintien des savoir-faire, chapitre 74 pour la généralisation d'un assistant. Le cours [IA et sécurité](../../../../cyber/ia/ia-et-securite/index.md) traite les attaques contre ces systèmes et leur mise en service.

**Bibliographie commentée.** *Revue systématique :* Goddard, Roudsari et Wyatt, 2012, en accès libre ; 74 études retenues, de contextes variés. *Décision :* Moffatt, 2024, quelques pages. *Texte applicable :* règlement 2024/1689, à lire dans sa version consolidée, car il a changé.

[^c28-goddard]: K. Goddard, A. Roudsari et J. C. Wyatt, « Automation Bias: A Systematic Review of Frequency, Effect Mediators, and Mitigators », *Journal of the American Medical Informatics Association*, vol. 19, n° 1, 2012, p. 121-127. [Texte](https://pmc.ncbi.nlm.nih.gov/articles/PMC3240751).
[^c28-moffatt]: *Moffatt v. Air Canada*, 2024 BCCRT 149, Civil Resolution Tribunal de Colombie-Britannique, 14 février 2024.
[^c28-aiact]: Règlement (UE) 2024/1689, modifié par le [règlement (UE) 2026/1744](https://eur-lex.europa.eu/eli/reg/2026/1744/oj), publié le 24 juillet 2026. Ce dernier a aussi réécrit l'article 4 sur la maîtrise de l'IA. Dates relevées dans des analyses juridiques concordantes ; à confirmer sur le texte pour tout usage réel.

---
