---
title: 'Chapitre 3 — La PSSI : rédiger et faire vivre la politique de sécurité'
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/Gouvernance, risques et conformité (GRC).md
note: Gouvernance, risques et conformité (GRC)
up:
- - Gouvernance, risques et conformité (GRC)
  - ../index.md
- - Partie I — Gouvernance de la sécurité
  - index.md
---

## 3.1 Le document fondateur

La PSSI (Politique de Sécurité des Systèmes d'Information) est le « contrat social » de la sécurité dans l'organisation. Elle formalise l'engagement de la direction, les principes directeurs, les règles applicables à tous et l'organisation de la sécurité. Sans elle, il n'y a pas de référence : chacun fait ce qu'il pense être bien, sans cohérence ni autorité.

Elle a trois lecteurs, et chacun y cherche autre chose. La direction y lit ce à quoi elle s'engage. Les équipes y trouvent la règle à appliquer et le nom de celui qui tranche en cas de doute. Les tiers, qu'il s'agisse d'un auditeur, d'un client, d'un assureur ou d'un juge, y cherchent la preuve que l'organisation avait défini des règles avant que l'incident ne survienne. Une PSSI bien écrite sert les trois sans devenir un catalogue de configurations, qui serait périmé en six mois.

Pour les entités soumises à NIS 2, elle devient un attendu explicite. ReCyF demande une PSSI approuvée par le dirigeant exécutif, revue chaque année, qui décrit l'organisation, les objectifs stratégiques et l'engagement de la direction, et qui se décline au minimum en politiques sur le chiffrement, le contrôle d'accès physique et logique, la gestion des comptes et la revue des mesures de sécurité[^c3-recyf].

## 3.2 Structure type

Le sommaire varie peu d'une organisation à l'autre. L'annexe B en donne une version à recopier ; voici à quoi sert chaque partie.

- **Contexte et périmètre.** Quels systèmes, quelles données, quelles entités sont couverts. C'est aussi l'endroit où l'on dit ce qui ne l'est pas, par exemple une filiale étrangère ou un site industriel qui a sa propre politique.
- **Engagement de la direction.** La signature du directeur général n'est pas un détail. C'est l'acte qui donne son autorité au RSSI et qui engage l'entreprise.
- **Objectifs de sécurité.** Ce que l'organisation veut protéger, en disponibilité, en intégrité et en confidentialité, et pourquoi. Ces objectifs doivent découler de l'activité : « garantir l'accès aux dossiers patients 24 heures sur 24 » dit quelque chose, « assurer la sécurité du SI » ne dit rien.
- **Principes directeurs.** Défense en profondeur, moindre privilège, séparation des tâches, besoin d'en connaître, sécurité dès la conception.
- **Organisation et responsabilités.** Qui est responsable de quoi, entre le RSSI, la DSI, les métiers et les utilisateurs. Une matrice RACI évite de longs paragraphes.
- **Classification des données.** Les quatre niveaux et les mesures associées à chacun (Ch.5).
- **Règles par domaine.** Accès, réseau, postes de travail, cloud, données, tiers, incidents, continuité.
- **Gestion des exceptions.** Le processus formel de dérogation (Ch.14). Une politique qui ne prévoit pas d'exception sera contournée en silence.
- **Sanctions.** Les conséquences du non-respect, en renvoyant à la charte informatique et au règlement intérieur, qui seuls permettent de sanctionner (3.6).
- **Revue.** La fréquence de mise à jour, au minimum annuelle et après tout changement majeur.

La longueur est un bon indicateur. Quinze à vingt-cinq pages suffisent pour une ETI. Au-delà, le détail a sa place dans les politiques thématiques.

Le style compte autant que le plan. Une règle utile désigne un sujet, une obligation et un moyen de vérifier. « Les mots de passe doivent être robustes » ne peut être ni appliqué ni contrôlé. « Tout compte disposant de droits d'administration est protégé par une authentification multifacteur résistante au phishing ; la DSI en fournit la liste chaque trimestre au RSSI » peut l'être. On évite aussi d'écrire une règle que l'on sait inapplicable : elle affaiblit toutes les autres et se retourne contre l'organisation le jour où un auditeur ou un juge la compare à la réalité.

## 3.3 La hiérarchie documentaire

La PSSI est le sommet d'une pyramide. En dessous viennent les **politiques thématiques**, qui détaillent chacune un domaine : politique d'accès, politique de sauvegarde, politique de gestion des tiers. Puis les **procédures**, qui disent comment faire concrètement, par exemple comment se déroule la revue trimestrielle des accès ou la notification d'un incident. Puis les **guides et standards techniques**, qui fixent les configurations. À la base se trouvent les **enregistrements**, c'est-à-dire les preuves produites par l'application des procédures : comptes rendus, exports, tickets, procès-verbaux.

Chaque niveau est plus détaillé et change plus souvent que celui du dessus, et il n'est pas validé par la même personne. Le directeur général signe la PSSI une fois par an ; le RSSI approuve les politiques ; le responsable d'exploitation met à jour ses procédures quand un outil change. Cette répartition évite de remonter au COMEX pour modifier un paramètre de sauvegarde. Elle évite aussi l'inverse, plus grave : qu'une décision de principe, comme autoriser les postes personnels, soit prise au détour d'un guide technique.

## 3.4 Faire vivre la PSSI

Une PSSI dans un tiroir est pire qu'une absence de PSSI, car elle crée l'illusion d'une gouvernance. Quatre actions la maintiennent en vie.

**La diffuser**, et pas seulement par un courriel que personne n'ouvre : une présentation dédiée à chaque direction, un passage dans le parcours d'accueil, des rappels au moment où une règle sert vraiment, par exemple avant les départs en vacances pour le nomadisme. **La référencer** : chaque procédure, chaque exception et chaque décision de sécurité renvoie à l'article concerné. C'est ainsi que l'on repère les règles que personne n'utilise, et celles qui manquent. **La maintenir**, par une revue annuelle au minimum et une mise à jour après un incident significatif, un changement d'architecture ou une nouvelle réglementation. **La rendre accessible**, sur l'intranet et en une seule version, au lieu d'un espace partagé oublié où trois fichiers portent la mention « définitif ».

Reste à vérifier qu'elle est appliquée. On choisit chaque trimestre quelques règles au hasard et l'on demande la preuve. Si la règle n'est pas suivie, trois explications sont possibles : elle est inconnue, elle est inapplicable ou elle est ignorée. La réponse n'est pas la même dans les trois cas, et c'est ce diagnostic qui fait progresser le document autant que les pratiques.

## 3.5 La PSSIE et le cadre de gouvernance de l'État

Pour un ministère, un service déconcentré ou un établissement public, la politique de sécurité ne part pas d'une page blanche. L'État a la sienne : la **PSSIE** (Politique de Sécurité des Systèmes d'Information de l'État), approuvée par la circulaire du Premier ministre n° 5725/SG du 17 juillet 2014[^c3-pssie]. Chaque ministère la décline dans sa propre politique, et ses établissements s'y conforment à leur tour. Les systèmes classifiés de défense relèvent d'un régime distinct. Les collectivités territoriales n'y sont pas soumises, mais peuvent s'en inspirer.

Le texte repose sur dix principes stratégiques. Le recours à des opérateurs de confiance lorsque la maîtrise des systèmes l'exige. Une analyse de risques pour tout système, entretenue pendant toute sa durée de vie. Des moyens humains et financiers planifiés et identifiés dans le budget. L'authentification forte des agents, avec une préférence pour la carte à puce. La traçabilité des opérations d'administration. L'application rigoureuse des règles. La formation des utilisateurs à leurs droits et devoirs. L'hygiène des administrateurs. L'usage de produits et services évalués par l'ANSSI. Enfin, l'hébergement des informations sensibles sur le territoire national.

Ces principes se traduisent en environ 180 règles, classées en treize familles : organisation, ressources humaines, gestion des biens, intégration de la sécurité dans les projets, sécurité physique, réseaux, architecture, exploitation, postes de travail, développement, incidents, continuité et contrôle. Chaque règle porte un code, ce qui en fait un support d'audit commode. Quelques-unes reviennent dans presque tous les contrôles :

| Règle | Ce qu'elle demande | Ce que l'on montre |
|---|---|---|
| INT-HOMOLOG-SSI | Homologuer tout système avant sa mise en exploitation | Décision signée, dossier, date de fin |
| INT-PRES-CS | Insérer des clauses de sécurité dans les marchés | Clauses et plan d'assurance sécurité |
| INT-REX-HB | Héberger les données sensibles sur le territoire national, sauf dérogation du haut fonctionnaire de défense et de sécurité | Contrat, localisation, dérogation éventuelle |
| RH-SSI | Disposer d'une charte opposable aux agents | Charte adoptée et diffusée |
| EXP-CONS-JOUR | Conserver douze mois glissants de journaux de sécurité | Politique de journalisation, extrait daté |
| EXP-OBSOLET | N'exploiter que des logiciels encore soutenus par leur éditeur | Liste des versions et dates de fin de support |
| TI-INC-REM | Remonter les incidents par la chaîne de sécurité jusqu'à l'ANSSI | Procédure et comptes rendus |

La PSSIE date de 2014 et son niveau technique a vieilli : pour les configurations, on s'appuie sur les guides récents de l'ANSSI. Son apport reste entier sur l'organisation. Elle cohabite aujourd'hui avec un **cadre de gouvernance de la sécurité numérique de l'État**, appelé à la remplacer à terme[^c3-cadre]. Celui-ci repose sur le décret n° 2019-1088 du 25 octobre 2019, modifié par le décret n° 2022-513 du 8 avril 2022, et sur l'instruction générale interministérielle n° 1337 du 26 octobre 2022.

Ce cadre a changé une chose essentielle : la responsabilité. Elle ne repose plus sur le spécialiste, mais sur celui qui dirige. L'homologation est étendue à l'ensemble des systèmes d'information de l'État et de ses établissements publics, et le dirigeant exécutif d'un établissement répond de sa sécurité numérique. La chaîne se lit ainsi, du ministre au terrain :

```mermaid
flowchart TB
    M["Ministre<br/>valide la politique ministérielle"] --> H["Haut fonctionnaire de défense<br/>et de sécurité (HFDS)"]
    H --> F["Fonctionnaire de sécurité des SI (FSSI)<br/>pilote la politique et les incidents graves"]
    M --> A["Autorité qualifiée (AQSSI)<br/>responsable des SI de sa direction"]
    A --> AH["Autorité d'homologation (AH)<br/>signe la décision d'emploi"]
    C["Conseiller à la sécurité<br/>numérique (CSN)"] -. conseille .-> A
    F -. anime .-> C
    A --> R["RSSI et équipes informatiques<br/>mettent en œuvre"]
```


L'**autorité qualifiée** (AQSSI) est le directeur d'administration ou le dirigeant d'établissement responsable de ses systèmes. Elle peut désigner des autorités d'homologation, sans se décharger de sa responsabilité. Le **conseiller à la sécurité numérique** (CSN) l'accompagne sur les risques, les homologations et les incidents. Le **fonctionnaire de sécurité des systèmes d'information** (FSSI) anime l'ensemble au niveau du ministère. Certains ministères publient leur politique, ce qui permet de voir cette organisation en vrai : celle du ministère de la Justice décrit chaque rôle, les comités, la typologie des systèmes et l'escalade des incidents[^c3-pmsn].

Une feuille de route de sécurité numérique de l'État pour 2026-2027, publiée le 9 avril 2026, fixe par ailleurs des échéances concrètes : authentification multifacteur sur les systèmes à enjeux d'ici au 28 février 2027 puis partout un an plus tard, suppression des comptes génériques, meilleure gestion des correctifs, outils de détection sur tous les postes et serveurs, prise en compte du cyber dans les plans de reprise et préparation à la cryptographie post-quantique[^c3-fdr]. Elle précise aussi que tout système migré dans le cloud est considéré comme un nouveau système, et doit donc être homologué à nouveau.

Pour un ingénieur, retenir ceci : quand un chef de projet d'une administration demande « peut-on mettre en production vendredi ? », la réponse n'est pas technique. Il faut une décision d'homologation signée par la bonne autorité. Pour une direction : cette signature l'engage, et il lui revient d'exiger un dossier qu'elle puisse comprendre.

## 3.6 La charte informatique : la règle opposable aux utilisateurs

La PSSI s'adresse à l'organisation. La **charte informatique** s'adresse aux personnes. Elle dit à chaque utilisateur ce qu'il peut faire, ce qu'il ne doit pas faire, ce que l'employeur contrôle et ce qui se passe en cas de manquement. Le guide de l'ANSSI consacré au sujet lui assigne un double rôle : faire de l'utilisateur un acteur de la sécurité et, si besoin, servir de support juridique à la collecte de preuves en cas de contentieux[^c3-charte].

**Ce qu'elle contient.** Le guide de l'ANSSI et les recommandations de la CNIL[^c3-cnil] se recoupent largement :

- l'objet du document et des définitions claires : utilisateur, administrateur, moyens d'authentification, système d'information ;
- le champ d'application, y compris pour les prestataires, les stagiaires et les intérimaires ;
- les usages autorisés : messagerie, Internet, supports amovibles, télétravail, stockage en ligne, intelligence artificielle générative ;
- la place de l'usage privé, qui peut être résiduel et raisonnable, mais doit être défini ;
- les devoirs de l'utilisateur : ne pas prêter son mot de passe, verrouiller sa session, ne pas installer de logiciel sans autorisation, signaler sans délai une perte, un vol ou un comportement suspect ;
- les contrôles effectués par l'employeur, leur finalité, la durée de conservation des traces et les personnes qui y ont accès ;
- les conditions d'intervention des administrateurs et la prise en main à distance ;
- le sort des données et des équipements au départ de la personne ;
- les sanctions encourues.

Les administrateurs méritent une charte à part, plus exigeante. Leurs droits leur donnent accès à presque tout, et ils sont tenus en contrepartie à des obligations renforcées de loyauté, de transparence et de confidentialité.

**Ce qui la rend opposable dans une entreprise privée.** Une charte simplement envoyée par courriel informe, mais ne permet pas de sanctionner. Pour qu'elle ait une portée disciplinaire, on l'annexe au règlement intérieur et l'on suit la même procédure que lui : consultation du comité social et économique, transmission à l'inspection du travail avec l'avis du comité, affichage ou mise à disposition de tous les salariés, puis entrée en vigueur un mois après l'accomplissement des formalités. Depuis le 28 mai 2026, le dépôt au greffe du conseil de prud'hommes n'est plus exigé : la loi n° 2026-403 du 26 mai 2026 l'a supprimé[^c3-greffe]. Les modèles antérieurs qui le mentionnent encore sont à corriger. La consultation du comité, elle, reste déterminante : sans elle, le document est inopposable.

**Dans une administration.** La logique est la même avec d'autres acteurs. La charte est en général adoptée par une décision ou un arrêté de l'autorité, après passage devant le comité social compétent, et les manquements relèvent du droit disciplinaire de la fonction publique. La PSSIE demande que la charte soit opposable et, si possible, intégrée au règlement intérieur. Le détail de la procédure dépend de chaque structure et se vérifie avec le service juridique.

**Ce que l'employeur peut consulter.** C'est la question qui revient à chaque enquête interne. Les fichiers créés par le salarié sur son poste professionnel sont présumés professionnels, et l'employeur peut les ouvrir sans lui. Une clé USB connectée à ce poste bénéficie de la même présomption. En revanche, les éléments identifiés comme « personnel » ou « privé » ne peuvent être consultés qu'en présence de l'intéressé ou après l'avoir appelé, sauf urgence ou risque particulier[^c3-usb]. Une preuve obtenue de façon illicite n'est pas toujours écartée par le juge, qui vérifie si elle était indispensable et si l'atteinte à la vie privée est restée proportionnée. Ce n'est pas une permission : c'est un rattrapage incertain, au cas par cas. Mieux vaut une charte précise, une information préalable des salariés et une procédure d'accès tracée, à deux personnes, avec le DPO.

**Les erreurs fréquentes.** Un texte copié sur Internet, qui interdit des usages que l'entreprise pratique tous les jours. Un document de vingt pages que personne ne lit : quatre à six pages claires suffisent, avec une affiche d'une page pour le quotidien. Une charte muette sur l'intelligence artificielle, alors que des collaborateurs y collent déjà des documents internes. Une surveillance jamais annoncée, donc inexploitable. Enfin, une charte appliquée à certains et pas à d'autres, ce qui la vide de sa force. L'annexe H propose un modèle à adapter.

[^c3-recyf]: ANSSI, [Référentiel Cyber France (ReCyF)](https://messervices.cyber.gouv.fr/nis2), version 2.5 du 17 mars 2026, objectif 2. Document de travail, susceptible d'évoluer avec les décrets.
[^c3-pssie]: [Circulaire n° 5725/SG du 17 juillet 2014](https://www.legifrance.gouv.fr/circulaire/id/38641) relative à la PSSIE. Le détail des familles et des règles est repris par Legiscope, [PSSIE en checklist](https://www.legiscope.com/blog/pssie-politique-securite-etat-checklist.html), décembre 2026.
[^c3-cadre]: ANSSI, [Cadre de gouvernance de la sécurité numérique de l'État](https://cyber.gouv.fr/cadre-de-gouvernance-de-la-securite-numerique-de-letat-pssie) ; [décret n° 2022-513 du 8 avril 2022](https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000045537693).
[^c3-pmsn]: Ministère de la Justice, [Politique ministérielle de sécurité numérique](https://www.justice.gouv.fr/sites/default/files/2026-02/Annexe_PMSN_2026.pdf), 2026 (PDF).
[^c3-fdr]: Banque des Territoires, Localtis, « La lutte contre les fuites de données, priorité de la nouvelle feuille de route SSI de l'État », avril 2026.
[^c3-charte]: ANSSI, [Guide d'élaboration d'une charte d'utilisation des moyens informatiques et des outils numériques](https://messervices.cyber.gouv.fr/guides/guide-delaboration-dune-charte-dutilisation-des-moyens-informatiques-et-des-outils).
[^c3-cnil]: CNIL, [Sécurité : définir un cadre pour les utilisateurs](https://cnil.fr/fr/securite-definir-un-cadre-pour-les-utilisateurs).
[^c3-greffe]: Éditions Tissot, [fin de l'obligation de dépôt du règlement intérieur au greffe](https://www.editions-tissot.fr/actualite/droit-du-travail/reglement-interieur-fin-de-lobligation-de-depot-au-greffe-en-2026), 2026.
[^c3-usb]: Éditions Tissot, [fichiers et clé USB du salarié : ce que l'employeur peut consulter](https://www.editions-tissot.fr/actualite/droit-du-travail/cle-usb-personnelle-une-preuve-illicite-recevable-si-elle-est-indispensable-a-lexercice-du-droit-a-la-preuve).

---
