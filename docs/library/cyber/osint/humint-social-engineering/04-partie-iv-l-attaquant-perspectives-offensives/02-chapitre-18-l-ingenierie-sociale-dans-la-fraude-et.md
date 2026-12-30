---
title: Chapitre 18 — L'ingénierie sociale dans la fraude et la criminalité organisée
source: Cyber/02 OSINT/Facteur humain/HUMINT & social engineering.md
note: HUMINT & social engineering
up:
- - HUMINT & social engineering
  - ../index.md
- - 'Partie IV — L''attaquant : perspectives offensives'
  - index.md
---

## 18.1 La fraude au président : modèle opérationnel

La fraude au président est une industrie criminelle structurée. En France, le mode opératoire a été popularisé dans les années 2000 par des équipes francophones installées à l'étranger. Les groupes actuels sont dispersés et se louent des services (données, voix, comptes bancaires), avec une répartition des rôles : les « researchers » collectent l'OSINT sur les cibles, les « callers » exécutent les appels de vishing, les « email operators » gèrent les communications email, et les « money mules » blanchissent les fonds via des chaînes de comptes bancaires.

Le modèle opérationnel suit une séquence : reconnaissance OSINT (identification de la cible et du circuit de validation financière) → approche initiale (email et/ou appel) → manipulation (urgence, confidentialité, autorité) → exfiltration des fonds (virement vers un compte contrôlé) → blanchiment (transfert rapide vers d'autres comptes, conversion en crypto-monnaie). La chaîne complète peut se dérouler en quelques heures — la vitesse est critique pour devancer les mécanismes de rappel de virement.

## 18.2 Les romance scams et le pig butchering

Les romance scams (arnaques sentimentales) ont évolué vers un modèle industriel appelé « pig butchering » (sha zhu pan) : la victime est « engraissée » (cultivée pendant des semaines ou des mois) avant d'être « abattue » (escroquée de sommes importantes, souvent en investissements crypto frauduleux).

Le modèle repose sur des « compound » en Asie du Sud-Est (Cambodge, Myanmar, Laos) où des victimes de traite humaine sont forcées d'opérer comme scammers. Les conversations sont gérées via des scripts et, de plus en plus, assistées par des chatbots IA qui maintiennent des conversations cohérentes sur la durée. Les pertes individuelles vont de quelques milliers d'euros aux économies d'une vie. L'ONUDC estime que les réseaux d'Asie du Sud-Est coûtent jusqu'à 114 milliards de dollars par an.

**La réponse a changé d'échelle.** En octobre 2025, les États-Unis et le Royaume-Uni ont sanctionné 146 personnes et sociétés liées au conglomérat cambodgien Prince Group. Son dirigeant, qui conteste les accusations, a été extradé vers la Chine en janvier 2026.[^onudc] Les centres se déplacent plus vite qu'ils ne ferment.

**Conséquence pour l'entreprise** : une victime de ce type d'arnaque est une personne ruinée, honteuse et parfois tenue par un chantage. Elle devient aussi un risque interne. L'accompagner vaut mieux que la sanctionner.

## 18.3 Le SIM swapping

Le SIM swapping est une technique de social engineering ciblant les opérateurs télécom. L'attaquant contacte l'opérateur mobile de la victime (par téléphone ou en boutique) et, en utilisant des informations personnelles collectées par OSINT (nom, adresse, date de naissance, dernier montant facturé), convainc l'opérateur de transférer le numéro de téléphone vers une nouvelle carte SIM contrôlée par l'attaquant.

L'objectif est de prendre le contrôle du numéro de téléphone pour intercepter les codes MFA envoyés par SMS. Une fois le numéro transféré, l'attaquant peut reset les mots de passe de tous les comptes liés au numéro (email, banque, réseaux sociaux, crypto). Le signe d'alerte est une perte soudaine de réseau, sans panne dans la zone. Les pertes financières peuvent être considérables, en particulier dans le monde des crypto-monnaies.

**Défense.** La première mesure est de ne pas utiliser le SMS comme second facteur pour les comptes critiques, et de lui préférer une application d'authentification ou, mieux, une clé FIDO2. Il faut aussi le retirer des méthodes de récupération, sinon le contournement reste possible. L'espace client de l'opérateur se protège par un mot de passe unique et un second facteur, car une carte eSIM se commande en ligne.

En cas de coupure suspecte, on appelle l'opérateur depuis un autre téléphone, puis la banque. Les établissements français peuvent d'ailleurs savoir si une carte SIM vient d'être changée avant de faire confiance à un code reçu par SMS.[^osmp-3]

## 18.4 L'évolution avec l'IA

L'IA transforme l'industrie du social engineering criminel de trois manières convergentes.

**La personnalisation à l'échelle.** Les LLM permettent de générer des emails de phishing personnalisés pour chaque cible à partir de données OSINT, dans n'importe quelle langue, avec une qualité linguistique native. Ce qui nécessitait auparavant un opérateur humain qualifié est maintenant automatisable.

**Les voix et visages truqués.** Le clonage d'une voix est à la portée de tous, et l'image suit. Dans les cas publics, la vidéo est plus souvent préparée que vraiment interactive (7.5), mais l'écart se réduit. L'usage le plus rentable reste modeste : rassurer une cible qui doute.

**Les agents conversationnels.** Ils tiennent des échanges écrits cohérents pendant des semaines, dans la langue de la victime, et s'emploient déjà dans les arnaques sentimentales et à l'investissement. Pour l'élicitation ciblée, un humain garde la main : c'est le tri et le premier contact qui s'automatisent.

[^onudc]: ONUDC, estimations reprises par [Decrypt](https://decrypt.co/374140/southeast-asian-scam-networks-cost-victims-up-to-114b-in-a-year-un), 2026 ; Global Initiative, [Will Chen Zhi's arrest and extradition be a wake-up call for scam bosses in the Mekong?](https://globalinitiative.net/analysis/will-chen-zhis-arrest-and-extradition-be-a-wake-up-call-for-scam-bosses-in-the-mekong/), 2026.
[^osmp-3]: Observatoire de la sécurité des moyens de paiement, [Rapport annuel 2025](https://www.banque-france.fr/system/files/2026-09/Rapport_2025_de_l_OSMP.pdf), septembre 2026, p. 24 à 35 ; [communiqué](https://www.banque-france.fr/system/files/2026-09/Communique_de_presse_du_rapport_2025.pdf).

---
