---
title: Chapitre 40 — Gouverner l'intelligence artificielle
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/Gouvernance, risques et conformité (GRC).md
note: Gouvernance, risques et conformité (GRC)
up:
- - Gouvernance, risques et conformité (GRC)
  - ../index.md
- - Partie VIII — Les chantiers de la deuxième année
  - index.md
---

## 40.1 Le problème tel qu'il se présente

Dans la plupart des organisations, l'intelligence artificielle n'est pas arrivée par un projet. Un salarié colle un contrat dans un assistant gratuit pour en obtenir le résumé. Un éditeur active une fonction « intelligente » dans un logiciel déjà installé. Un service des ressources humaines essaie un outil qui trie les candidatures. Aucune de ces décisions n'est passée par un comité, et chacune déplace des données ou influence une décision.

Gouverner l'IA consiste à savoir quels usages existent, à décider lesquels sont admis, et à pouvoir expliquer ces choix. Les attaques propres à ces systèmes, comme l'injection de consignes ou l'empoisonnement de données, sont traitées dans le cours « IA et sécurité ». Ce chapitre s'occupe de l'organisation.

L'affaire Deloitte en Australie montre que le risque n'est pas seulement la fuite de données. En octobre 2025, ce cabinet a accepté de rembourser une partie d'un rapport facturé 440 000 dollars australiens au gouvernement. Le document contenait des références à des études inexistantes et une citation inventée d'une décision de justice. Une version corrigée a révélé l'emploi d'un modèle de langage pour combler des « lacunes de traçabilité »[^c40-deloitte]. Personne n'avait relu les sources, et le client ignorait l'usage de l'outil. Une règle interne de deux lignes aurait traité les deux points.

## 40.2 Ce que dit le règlement européen, en partant de son rôle

Le règlement (UE) 2024/1689 attribue les obligations selon le rôle joué. Le **fournisseur** développe un système ou le fait développer et le met sur le marché sous son nom. Le **déployeur** l'utilise dans son activité professionnelle. Une entreprise qui achète un outil est déployeur. Elle devient fournisseur si elle vend à ses clients une fonction fondée sur l'IA.

Les obligations dépendent ensuite de l'usage, réparti en quatre situations.

| Situation | Exemples | Conséquence |
|---|---|---|
| **Pratiques interdites** | Notation sociale, manipulation exploitant une vulnérabilité, déduction des émotions au travail hors raisons médicales ou de sécurité | Interdiction depuis le 2 février 2025 |
| **Haut risque** | Tri de candidatures, accès à un crédit, notation d'élèves, composants de sécurité de certains produits | Gestion des risques, données de qualité, documentation, contrôle humain, journaux, cybersécurité |
| **Transparence** | Agent conversationnel, contenu de synthèse, hypertrucage | Informer la personne, marquer le contenu |
| **Autres usages** | Filtre antispam, correction orthographique | Pas d'obligation propre dans ce règlement ; le RGPD et le droit commun s'appliquent |

Le calendrier a été modifié en juillet 2026 par le règlement (UE) 2026/1744[^c40-omnibus]. Les obligations relatives au haut risque s'appliqueront le **2 décembre 2027** pour les usages listés à l'annexe III, comme le recrutement, et le **2 août 2028** pour l'IA intégrée à des produits déjà réglementés. Les règles de transparence s'appliquent depuis le 2 août 2026. Les générateurs de contenu déjà sur le marché à cette date avaient jusqu'au 2 décembre 2026 pour le marquage lisible par une machine. Le même texte a interdit les systèmes destinés à produire des images intimes d'une personne identifiable sans son consentement.

L'obligation de former a changé de nature. L'article 4 demandait de garantir la maîtrise de l'IA par le personnel. Il demande désormais de prendre des mesures pour la favoriser. Une formation reste attendue, adaptée au métier de chacun.

Pour un déployeur de système à haut risque, l'article 26 dresse une liste concrète[^c40-art26] : suivre la notice du fournisseur, confier le contrôle humain à des personnes compétentes et habilitées à passer outre, surveiller le fonctionnement, conserver les journaux au moins six mois, informer les salariés et leurs représentants avant l'usage au travail, signaler les incidents graves.

En France, la désignation complète des autorités de contrôle attendait encore un texte de loi à l'été 2026[^c40-france]. La CNIL reste compétente, dans tous les cas, lorsque des données personnelles sont traitées.

## 40.3 Le registre des usages

Le registre est à l'IA ce que l'inventaire est à la sécurité. On le construit en posant la question à chaque service, sans menace : « Qu'utilisez-vous, pour faire quoi ? » Une semaine d'amnistie annoncée par la direction donne de meilleurs résultats qu'une interdiction. On complète avec les journaux du proxy, les notes de frais et les options activées dans les logiciels existants.

| Champ | Exemple |
|---|---|
| Usage et service | Résumé de comptes rendus de réunion, direction commerciale |
| Outil et fournisseur | Assistant intégré à la suite bureautique, offre professionnelle |
| Notre rôle | Déployeur |
| Données traitées | Noms de clients, montants ; aucune donnée de santé |
| Devenir des données | Conservées 30 jours, non utilisées pour l'entraînement, contrat du 12 mars |
| Effet sur une personne | Aucun |
| Catégorie au sens du règlement | Autre usage |
| Contrôle humain | L'auteur du compte rendu relit et corrige |
| Décision et date de revue | Autorisé, revue dans 12 mois |

Deux colonnes concentrent l'attention. Le **devenir des données** distingue une offre professionnelle encadrée par un contrat d'une offre gratuite dont les conditions autorisent parfois la réutilisation. L'**effet sur une personne** signale les cas qui demandent une vraie analyse : embauche, évaluation, accès à un service, soin.

## 40.4 Des règles que l'on peut retenir

Une politique de vingt pages sur l'IA ne sera pas lue. Une page affichée fonctionne mieux. Celle de Néoforma tient en six phrases :

1. Les outils autorisés figurent sur la liste de l'intranet. Une demande d'ajout reçoit une réponse sous cinq jours.
2. Aucune donnée de patient, aucun mot de passe et aucun code source non public ne sont saisis dans un outil hors de cette liste.
3. La personne qui utilise un résultat en est responsable et l'a vérifié, sources comprises.
4. Un document remis à un client indique si l'IA a contribué à son contenu.
5. Aucune décision concernant une personne n'est prise par un outil seul.
6. Un agent qui agit dans nos systèmes, et pas seulement qui répond, est traité comme un projet renforcé (Ch.35).

La sixième règle mérite une explication. Un assistant qui rédige un texte peut se tromper ; un **agent** relié à la messagerie ou à une base peut agir à la suite d'une erreur ou d'une consigne cachée dans un document. On lui donne donc une identité propre, des droits minimaux, des actions limitées et une validation humaine pour tout ce qui est irréversible.

## 40.5 La norme ISO/IEC 42001

Publiée en décembre 2023, **ISO/IEC 42001** décrit un système de management de l'IA[^c40-iso]. Elle reprend l'ossature d'ISO 27001 : contexte, direction, planification, fonctionnement, évaluation, amélioration. Son annexe A ajoute 38 mesures propres au sujet, comme l'évaluation des effets sur les personnes, la gestion des données d'entraînement et l'information des utilisateurs. Une organisation certifiée ISO 27001 possède déjà la gouvernance, l'audit interne et la revue de direction. Elle étend son système au lieu d'en créer un second.

Il faut comprendre ce que le certificat apporte. Il rassure un client et structure le travail. Il ne vaut pas conformité au règlement européen, qui s'appuiera sur ses propres normes harmonisées. Une entreprise qui utilise trois assistants bureautiques n'en a pas besoin : le registre et la page de règles suffisent.

[^c40-deloitte]: The Register, [Deloitte refunds Aussie gov after AI fabrications slip into $440K welfare report](https://www.theregister.com/2025/10/06/deloitte_ai_report_australia/), 6 octobre 2025.
[^c40-omnibus]: [Règlement (UE) 2026/1744](https://eur-lex.europa.eu/legal-content/FR/TXT/HTML/?uri=OJ:L_202601744), qui modifie notamment les articles 4, 5, 111 et 113 du règlement (UE) 2024/1689.
[^c40-art26]: Commission européenne, service d'assistance sur le règlement IA, [article 26](https://ai-act-service-desk.ec.europa.eu/fr/ai-act/article-26) et [article 50](https://ai-act-service-desk.ec.europa.eu/fr/ai-act/article-50).
[^c40-france]: DSIH, [Règlement IA : le 2 août 2026, entrée en application de nouvelles obligations](https://dsih.fr/articles/6369/reglement-ia-le-2-aout-2026-entree-en-application-de-nouvelles-obligations), août 2026.
[^c40-iso]: Cloud Security Alliance, [ISO 42001 requirements explained](https://cloudsecurityalliance.org/blog/2025/05/14/iso-42001-requirements-explained-what-you-need-for-compliance), 2025. Le texte de la norme est payant.

---
