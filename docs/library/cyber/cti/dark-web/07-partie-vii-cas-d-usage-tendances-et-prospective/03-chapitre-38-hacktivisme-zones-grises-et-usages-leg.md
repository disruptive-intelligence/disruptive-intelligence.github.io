---
title: Chapitre 38 — Hacktivisme, zones grises et usages légitimes
source: Cyber/01 CTI & renseignement/Menace cyber/Dark Web.md
note: Dark Web
up:
- - Dark Web
  - ../index.md
- - Partie VII — Cas d'usage, tendances et prospective
  - index.md
---

Le **hacktivisme** — action cyber à motivation idéologique ou politique — occupe une zone grise importante du dark web. Ce chapitre distingue ses formes, ses acteurs, et aborde les usages légitimes qui partagent l'infrastructure.

## 38.1 Les grandes traditions hacktivistes

**Anonymous (depuis 2003)**. Mouvement décentralisé, symbole Guy Fawkes. Opérations cibles variées — Église de Scientologie (Project Chanology 2008), PayPal/Visa (Operation Payback 2010), campagnes contre l'État islamique (2015), KKK, polices accusées d'abus, régimes autoritaires. Actions : DDoS, defacement, leaks, doxing. Pas de hiérarchie formelle — opérations revendiquées par qui veut.

**WikiLeaks (depuis 2006)**. Julian Assange, plateforme de publication de documents classifiés ou secrets. Cablegate (2010), Vault 7 (2017 — outils CIA), multiples leaks politiques. Plateforme plutôt qu'acteur. Assange a plaidé coupable d'un chef aux États-Unis en juin 2024 et retrouvé la liberté.

**LulzSec (2011)**. Spin-off Anonymous, opérations médiatiquement marquantes (PBS, Sony, Nintendo, InfraGard FBI). Courte durée de vie, arrestations rapides (Sabu retourné informateur FBI).

**Chaos Computer Club (depuis 1981)**. Plus ancien, allemand, plus institutionnel. Activisme éthique, recherche sécurité, positions sur politique numérique.

**Telecomix**. Support technique aux révolutionnaires du printemps arabe (2011-2012), contournement de censure.

**Cult of the Dead Cow (depuis 1984)**. Très ancien collectif, influence sur éthique hacker, outils historiques (Back Orifice).

## 38.2 Les hacktivismes contemporains (2022-2026)

**Contexte de la guerre en Ukraine** a relancé massivement l'hacktivisme, des deux côtés.

**IT Army of Ukraine**. Créé par le gouvernement ukrainien (Mykhailo Fedorov, ministre) fin février 2022 après l'invasion russe. Plus de 200 000 volontaires déclarés. Operations : DDoS contre cibles russes (gouvernement, banques, médias), défacement, leaks de données russes.

**Caractéristique unique** : mouvement hacktiviste **officiellement soutenu par un État** — ligne parfois floue entre volontaires citoyens et coordination étatique.

**KillNet**. Côté russe, pro-Kremlin. Né début 2022 d'un service de DDoS à louer. Très médiatisé, techniquement limité, puis miné par les disputes et le retour aux activités payantes.

**NoName057(16)**. Groupe pro-russe, le plus constant contre l'Europe. Son outil DDoSia **récompense en cryptomonnaie** les volontaires. L'opération Eastwood (juillet 2025) a coupé plus de 100 serveurs et donné lieu à sept mandats d'arrêt[^eastwood], sans arrêter le groupe. Sanctionné par l'UE le 16 novembre 2026[^noname-2].

**CARR et Z-Pentest**. Pro-russes, passés du DDoS à la manipulation d'**automates industriels** accessibles en ligne, notamment dans l'eau. Z-Pentest et deux personnes liées à CARR sont sous sanctions européennes depuis juillet 2026[^carr].

**Cyber Av3ngers**. Se présente comme hacktiviste ; les États-Unis l'attribuent aux **Gardiens de la révolution** iraniens. Cibles : infrastructures eau US (compromission PLC Unitronics 2023-2024 — exploitation default passwords, impact symbolique).

**Groupes pro-palestiniens et anti-israéliens** (post-7 octobre 2023). Intensification des opérations, DDoS contre cibles israéliennes, fuites, défacement. **Handala**, l'un des plus actifs, est rattaché par plusieurs chercheurs à l'appareil iranien. Composition diverse — certains soutenus par Iran (via IRGC), d'autres hacktivistes indépendants.

**Anonymous actuels**. Fragmentés, opérations sporadiques. La marque est libre, donc trompeuse : « Anonymous Russia » était **pro-russe**, proche de KillNet, tandis que d'autres comptes Anonymous soutenaient l'Ukraine.

**Ghost Security**. Connu d'abord contre l'État islamique ; le nom a ensuite servi à des groupes sans lien, dont un collectif passé par le rançongiciel.

## 38.3 La zone grise : hacktivisme ou cybercrime ?

La frontière entre hacktivisme sincère et cybercrime déguisé est **floue**.

**Cas mixtes** :

- **Lapsus$ (2021-2022)**. Groupe d'adolescents, motivation mixte (argent + gloire + idéologie floue). Compromissions majeures (Okta, Microsoft, Nvidia, Samsung). Arrestations 2022-2023.
- **CyberVolk** : discours pro-russe et rançongiciel vendu en service.
- **Revendications opportunistes** : un groupe qui change de cause selon l'actualité cherche surtout l'attention.

**Instrumentalisation**. Des États utilisent l'apparence hacktiviste pour opérations étatiques (plausible deniability). Trois questions aident : les cibles suivent-elles l'agenda diplomatique ? L'outil dépasse-t-il les moyens affichés ? Des données volées par un service apparaissent-elles sur ce canal ?

**Recrutement**. Des groupes cybercriminels recrutent des hacktivistes motivés idéologiquement comme collaborateurs — travail pour une cause, mais avec bénéfices financiers.

**Hacktivisme mercenaire**. Prestataires qui vendent piratage et campagnes de dénigrement sous un faux drapeau militant. « Team Jorge », révélé en 2023 par Forbidden Stories, en donne une idée.

## 38.4 Les usages légitimes du dark web

Au-delà du crime et de l'hacktivisme (qui peut être contesté), le dark web sert **d'autres usages, parfaitement légitimes et essentiels**.

**Journalisme et protection des sources**. SecureDrop est utilisé par une vingtaine de rédactions et d'ONG (New York Times, Guardian, Washington Post, Der Spiegel, Forbidden Stories…)[^sd-annuaire-2]. Aucun média français n'y figurait fin 2026 ; d'autres outils existent, comme GlobaLeaks. Plateforme permettant à des sources de transmettre documents aux journalistes de manière anonyme. Sans ces canaux, beaucoup de journalisme d'investigation serait impossible.

![Ordinateur affichant l’activité d’un relais Tor dans une bibliothèque universitaire](../../../../assets/dark-web-relais-tor-bibliotheque.webp)

*Un relais Tor hébergé par une bibliothèque universitaire canadienne, dans le cadre du Library Freedom Project. Image : Gogerr, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:The_Tor_Node_at_the_FIMS_Graduate_Library.jpg), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.fr).*

**Contournement de censure**. Dans régimes autoritaires (Chine, Iran, Russie post-2022, Biélorussie, Myanmar, Érythrée) :

- Accès à médias bloqués (BBC, Deutsche Welle, qui ont chacune une adresse .onion).
- Wikipédia, lue à travers Tor : elle n'a **pas** d'adresse .onion officielle, malgré des demandes anciennes[^wiki-onion]. L'édition y est bloquée.
- Plateformes sociales bloquées (X, Facebook, Instagram) accessibles.
- Outils de communication chiffrée.

**Lanceurs d'alerte**. Plateformes type GlobaLeaks, réseaux nationaux comme PubLeaks aux Pays-Bas. Protection de l'anonymat pour signaler actes illégaux depuis une organisation.

**Défense des droits humains**. ONG opérant dans régions hostiles (Reporters Sans Frontières, Amnesty International, Human Rights Watch) utilisent Tor et .onion pour coordination sécurisée, transmission de rapports, accès aux victimes.

**Communications d'activistes**. Dissidents politiques, opposants dans régimes autoritaires, manifestants. Tor permet communication sans traçage étatique.

**Recherche en cybersécurité**. Chercheurs accédant à marchés/forums pour investigation, threat intelligence, collecte d'indicators.

**Protection de la vie privée**. Utilisateurs simples qui veulent naviguer sans traçage commercial, sans profiling publicitaire. Argument philosophique valide indépendamment de toute activité « sensible ».

**Services légitimes hébergés en .onion**. ProPublica, DuckDuckGo, Facebook, Proton Mail, BBC, Deutsche Welle, New York Times. Celle de Twitter, lancée en 2022, n'a pas été maintenue. Vérifier l'adresse à la source (Ch.45).

## 38.5 Les défenses et réponses

**Côté acteurs** (journalistes, dissidents, activistes) : formations à l'OPSEC, usage de Tails, Whonix, Signal, PGP. Écosystème d'outils et de guides (Freedom of the Press Foundation, Tactical Tech, EFF).

**Côté plateformes** : SecureDrop (Freedom of the Press Foundation), GlobaLeaks, OnionShare — infrastructures dédiées.

**Côté sensibilisation** : éducation à la protection de la vie privée, à la reconnaissance de la surveillance.

**Côté régulation** : équilibre délicat entre sécurité (contre-terrorisme, lutte contre cybercrime) et libertés publiques (vie privée, liberté d'expression, protection sources). Débat vivant et loin d'être résolu.

## 38.6 La nuance éthique pour l'analyste

Un analyste CTI qui travaille sur le dark web doit maintenir une **nuance éthique**.

**Ne pas assimiler** tout ce qui est sur .onion à du cybercrime. Beaucoup d'activité légitime.

**Respecter les acteurs légitimes**. Un journaliste qui utilise Tor pour protéger sa source n'est pas une cible d'investigation. Un dissident en exil qui communique via .onion n'est pas un criminel.

**Différencier les cibles d'investigation**. Vrais cybercriminels (forums de vente de données, leak sites ransomware, marchés illicites) = cibles légitimes. Journalistes, activistes, dissidents = **non-cibles**.

**Protéger l'anonymat des sources légitimes**. Si l'investigation révèle incidemment l'identité de sources légitimes (d'un journaliste, d'un dissident), ces informations ne sont pas exploitées ni partagées.

**Considérer les motivations**. Un hacktiviste qui cible un régime autoritaire n'a pas les mêmes motivations qu'un ransomware qui chiffre un hôpital. L'analyste peut observer les deux, mais les qualifie différemment.

**Éviter le prisme idéologique**. Un analyste ne favorise pas un camp parce qu'il y adhère idéologiquement. Factualité et neutralité.

## 38.7 Implications pratiques

Pour une entreprise, l'hacktivisme représente un risque selon les contextes.

**Profil à risque hacktiviste** :

- Entreprise avec position politique visible.
- Secteur controversé (défense, fossiles, pharma sur sujets sensibles).
- Présence dans pays / contextes sensibles.
- Dirigeants exposés médiatiquement.

**Mitigations** :

- Monitoring mentions de l'organisation dans canaux hacktivistes.
- Protection DDoS robuste (CDN, services anti-DDoS professionnels).
- Protection des dirigeants (monitoring VIP sur dark web).
- Plans de communication de crise adaptés aux revendications idéologiques.
- Segmentation des ressources critiques pour résister à leaks possibles.

Pour la plupart des organisations, l'hacktivisme est un risque **modéré** comparé aux cybercriminels et APT. Il monte d'un coup lors d'un vote, d'un sommet ou d'une livraison d'armes : les dates se **prévoient**. Un DDoS gêne quelques heures ; une prise de main sur un automate exposé, bien plus.

[^eastwood]: Eurojust, [opération contre NoName057(16)](https://www.eurojust.europa.eu/news/hacktivist-group-responsible-cyberattacks-critical-infrastructure-europe-taken-down), juillet 2025.
[^noname-2]: Cyble, [l'UE sanctionne Social Design Agency et NoName057(16)](https://cyble.com/blog/eu-sanctions-social-design-agency-noname05716/), novembre 2026.
[^carr]: Brussels Times, [l'UE sanctionne des auteurs de cyberattaques liés à la Russie](https://www.brusselstimes.com/2229926/eu-targets-russian-linked-cyber-attackers-asset-freezes-coordinated-with-uk), juillet 2026.
[^sd-annuaire-2]: Freedom of the Press Foundation, [annuaire SecureDrop](https://securedrop.org/directory/), consulté en décembre 2026.
[^wiki-onion]: Wikimedia, [demande d'un service .onion](https://phabricator.wikimedia.org/T168218), jamais mise en service.

---
