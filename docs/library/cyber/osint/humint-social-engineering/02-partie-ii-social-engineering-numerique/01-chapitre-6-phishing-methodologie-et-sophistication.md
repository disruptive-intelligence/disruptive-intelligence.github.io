---
title: 'Chapitre 6 — Phishing : méthodologie et sophistication'
source: Cyber/02 OSINT/Facteur humain/HUMINT & social engineering.md
note: HUMINT & social engineering
up:
- - HUMINT & social engineering
  - ../index.md
- - Partie II — Social engineering numérique
  - index.md
---

## 6.1 Anatomie d'un email de phishing

Un email de phishing est un système de composantes interdépendantes, chacune contribuant à la crédibilité globale du leurre. Comprendre ces composantes est essentiel pour le praticien — qu'il construise un test autorisé ou qu'il analyse une attaque en cours.

![E-mail annoté : en-tête, objet, pièce jointe, salutation, corps, signature](../../../../assets/humint-social-engineering-anatomie-email.webp)

*Les parties d’un e-mail où chercher un indice : en-tête, objet, pièce jointe, salutation, corps, signature, mention finale. Figure : NIST, [TN 2276](https://nvlpubs.nist.gov/nistpubs/TechnicalNotes/NIST.TN.2276.pdf), figure 1 (recadrée).*

**L'expéditeur.** C'est le premier élément évalué par le destinataire — souvent le seul, sur mobile. L'attaquant dispose de plusieurs techniques pour simuler un expéditeur légitime. Le spoofing d'adresse exploite l'absence ou la mauvaise configuration de SPF/DKIM/DMARC pour envoyer un email qui affiche une adresse légitime dans le champ « From ». Le typosquatting utilise un domaine visuellement similaire (helios-aero.fr → helios-aer0.fr avec un zéro, ou heIios-aero.fr avec un « I » majuscule à la place du « l » : l'illusion tient dans un email, mais la barre d'adresse du navigateur affiche les domaines en minuscules, donc « heiios »). Le display name spoofing modifie le nom affiché sans toucher à l'adresse réelle : « Marc Tessier - DG Helios » <attaquant@domaine-malveillant.com> — sur mobile, seul le display name est visible par défaut. La compromission d'email légitime (reply-chain attack) est la technique la plus difficile à détecter : l'attaquant compromet une boîte mail réelle et s'insère dans un fil de conversation existant.

**L'objet.** L'objet détermine l'ouverture de l'email. Les objets les plus efficaces combinent pertinence contextuelle et urgence modérée : « Mise à jour obligatoire — Portail RH » est plus efficace que « URGENT !!! Votre compte sera supprimé !!! » (trop agressif, signaux d'alerte). Les objets qui exploitent la curiosité (« Résultats de l'évaluation annuelle ») ou l'intérêt professionnel (« Invitation keynote — Congrès Aéronautique Lyon ») ont des taux d'ouverture supérieurs.

**Le corps.** Le corps doit être cohérent avec l'expéditeur et l'objet, utiliser la terminologie de l'entreprise cible, et inclure un appel à l'action clair mais non agressif. Les erreurs de langue, autrefois marqueur fiable de phishing, sont en voie de disparition grâce aux LLM qui génèrent des textes grammaticalement parfaits et stylistiquement adaptés au contexte culturel.

**Le lien ou la pièce jointe.** C'est le vecteur technique, et ses formats ont changé. Le lien vers une page de collecte d'identifiants reste le cas le plus courant. La page est souvent hébergée sur un service légitime (partage de fichiers, formulaire en ligne), pour passer les filtres.

Les documents à macros, longtemps la référence, sont en net recul : Office bloque par défaut les macros des fichiers venus d'Internet depuis 2022. Les attaquants sont passés aux archives, aux images disque, aux raccourcis Windows et aux fichiers HTML ou SVG. Le QR code placé dans l'image ou le PDF s'est aussi répandu, parce que la lecture se fait sur le téléphone, hors des protections du poste (Ch.8).

Une pièce jointe peut enfin être inoffensive. Dans une réponse à un fil existant, elle sert à installer la confiance avant la vraie demande (BEC). Et certains messages n'en contiennent aucune, seulement une consigne à suivre : c'est ClickFix.

**ClickFix : faire exécuter la commande par la victime.** Une page affiche un faux contrôle « Vérifiez que vous êtes humain » ou une fausse erreur, et demande de copier-coller une commande dans la fenêtre Exécuter, un terminal ou la barre d'adresse de l'explorateur (variante FileFix).

![Fausse page de vérification qui demande d’ouvrir Exécuter, de coller et de valider](../../../../assets/humint-social-engineering-clickfix-exemple.webp)

*Une maquette de page ClickFix, inoffensive. Le signal d’alarme : aucun vrai contrôle ne demande d’ouvrir « Exécuter » ni de coller quoi que ce soit. Image : contributeurs de Wikimedia, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:ClickFix_Example_English.png), domaine public.*

La méthode fonctionne parce qu'aucun fichier n'est téléchargé par le navigateur, et que l'utilisateur lance lui-même l'action. L'antivirus voit une commande légitime. Elle s'est imposée très vite : plus de la moitié des attaques détectées par Push Security au deuxième trimestre 2026[^pushq2], et des détections en hausse de 108 % entre le second semestre 2025 et le premier semestre 2026 chez ESET.[^esetcf] Les victimes arrivent surtout par des recherches web et des sites compromis, pas par email.

Une consigne unique suffit à la contrer : aucun site ni aucun support ne demande de coller une commande. Celui qui le demande est l'attaquant. Côté technique, on restreint la fenêtre Exécuter et PowerShell pour les postes qui n'en ont pas besoin, on surveille les interpréteurs lancés par l'explorateur Windows, et l'on filtre les domaines récents.

**La landing page.** Pour le credential harvesting, la landing page reproduit l'interface de connexion de la cible (Microsoft 365, Google Workspace, VPN d'entreprise, portail RH). Les kits de phishing modernes reproduisent ces interfaces pixel par pixel, y compris les certificats TLS (le cadenas prouve seulement que la connexion est chiffrée jusqu'au site affiché, pas que ce site est le bon ; Chrome l'a d'ailleurs retiré en 2023). Les techniques de reverse proxy (Evilginx, Modlishka) capturent non seulement les identifiants mais aussi les tokens de session, contournant ainsi le MFA classique (voir Ch.10 pour le détail).

## 6.2 Niveaux de sophistication

Le phishing n'est pas une technique unique — c'est un spectre de sophistication dont chaque niveau a ses techniques, ses cibles et ses contre-mesures.

**Le phishing de masse (spray & pray).** Campagnes non ciblées envoyées à des dizaines de milliers d'adresses. Faible taux de réussite individuel, mais rentable par le volume : en simulation, la médiane est de 1,4 % de clics.[^dbir-3] Les leurres sont génériques : notification de livraison, facture impayée, mise à jour de sécurité bancaire. Contre-mesures : filtrage email, sensibilisation de base, DMARC strict.

**Le spear-phishing.** Campagnes ciblées sur un groupe restreint (une entreprise, un service, un groupe de projet). Les leurres sont personnalisés : terminologie interne, noms de projets, références aux supérieurs hiérarchiques. Taux de réussite bien supérieur quand le leurre colle au contexte : jusqu'à 30 % dans une grande étude de terrain[^ucsd-3], 54 % sur un petit groupe de volontaires.[^heiding-2] Contre-mesures : filtrage avancé avec analyse comportementale, sensibilisation ciblée, bannières « email externe », simulation de phishing régulière.

**Le BEC/whaling.** Attaques ciblées de haute valeur (dirigeants, DAF, comptabilité). Pas de malware, pas de lien malveillant — pure manipulation par email. L'attaquant usurpe l'identité d'un dirigeant, d'un avocat ou d'un fournisseur pour obtenir un virement ou une information sensible. Taux de réussite variable mais impact unitaire très élevé (dizaines de milliers à dizaines de millions d'euros par incident). Contre-mesures : processus de double validation pour les virements, callback sur numéro connu, culture de la vérification. Le BEC est traité en détail au Ch.9.

## 6.3 Construction d'un lure crédible

La crédibilité d'un lure de phishing repose sur quatre piliers : le contexte, le timing, la personnalisation et l'urgence calibrée.

**Le contexte.** Le meilleur lure s'inscrit dans un contexte que la cible attend ou connaît. Si l'entreprise est en pleine migration vers Microsoft 365, un email sur la mise à jour des identifiants sera perçu comme normal. Si une conférence sectorielle approche, une invitation de dernière minute sera crédible. La reconnaissance OSINT (Ch.5) fournit ces contextes.

**Le timing.** Le lundi matin (accumulation d'emails du week-end, traitement rapide), le vendredi après-midi (fatigue, volonté de conclure la semaine), la veille de vacances (stress de dernière minute, départs précipités), la période de clôture comptable (pression, urgence des validations) sont les moments les plus cités par les praticiens. Aucune étude solide n'établit un créneau universel : ce qui compte est que la demande paraisse normale à ce moment-là et que la vérification soit difficile.

**La personnalisation.** L'utilisation du nom du destinataire, de son service, de son manager, d'un projet sur lequel il travaille, d'un événement récent (formation, séminaire, réorganisation) augmente nettement la crédibilité. Un email qui mentionne « suite à votre réunion avec Frédéric Morin hier » est perçu comme interne avant même d'être analysé.

**L'urgence calibrée.** L'urgence doit être suffisante pour déclencher une action rapide mais insuffisante pour paraître suspecte. « Veuillez valider avant fin de journée » est plus efficace que « URGENT — action immédiate requise !!!». L'urgence fonctionne en réduisant le temps disponible pour la réflexion et la vérification.

## 6.4 L'infrastructure de phishing

La construction d'une infrastructure de phishing crédible est un savoir-faire technique qui évolue rapidement.

**Domaines lookalike et typosquatting.** L'enregistrement de domaines similaires à celui de la cible (helios-aer0.fr, helios-aero.com, helios-aeronautique.fr) permet de créer des adresses email et des URLs visuellement proches de l'original. Les domaines internationalisés (IDN — utilisant des caractères Unicode visuellement identiques aux caractères ASCII) ajoutent une couche de sophistication. Contre-mesure : surveillance proactive des enregistrements de domaines similaires, DMARC en mode « reject ».

**Compromission d'email légitime (reply-chain attack).** L'attaquant compromet une boîte mail réelle (par phishing préalable, credential stuffing ou achat sur le darkweb) et s'insère dans un fil de conversation existant. Cette technique est extrêmement difficile à détecter car l'email provient d'une adresse légitime, dans un fil de conversation légitime, avec un historique de conversation réel.

**Ce que SPF, DKIM et DMARC arrêtent, et ce qu'ils laissent passer.** SPF liste les serveurs autorisés à envoyer pour un domaine. Il contrôle l'expéditeur technique, pas l'adresse affichée. DKIM signe le message : une signature valide prouve l'origine du domaine signataire, qui peut être celui de l'attaquant.

DMARC ajoute le contrôle qui manque. Le domaine validé par SPF ou DKIM doit correspondre à l'adresse affichée, c'est ce qu'on appelle l'alignement. DMARC indique aussi quoi faire en cas d'échec : rien (`none`), courrier indésirable (`quarantine`) ou rejet (`reject`). Avec `p=reject`, l'usurpation directe du domaine est bloquée chez les destinataires qui appliquent DMARC.

Ces protocoles ne protègent en revanche ni contre un domaine ressemblant, qui peut avoir un DMARC parfait, ni contre un nom affiché trompeur, une boîte réellement compromise ou un envoi depuis un service légitime détourné. La protection email est une défense en profondeur, pas une solution unique.

## 6.5 Red team phishing vs attaquant réel

Le red teamer et l'attaquant réel utilisent les mêmes techniques — mais dans un cadre radicalement différent. Le red teamer documente chaque étape (emails envoyés, taux de clic, identifiants collectés, temps avant signalement), s'en tient à ce que prévoit la lettre de mission (idéalement, la page de test enregistre qu'une saisie a eu lieu sans conserver le mot de passe), produit un rapport factuel et constructif, et forme les employés sur les mécanismes exploités. L'attaquant réel exploite immédiatement les identifiants collectés, latéralise dans le réseau, exfiltre des données et peut persister pendant des mois. Cette différence de finalité est fondamentale, mais les techniques sont identiques — ce qui permet au red team d'évaluer la vulnérabilité réelle de l'organisation.

[^pushq2]: Push Security, [Browser threat landscape, mid-year update 2026](https://pushsecurity.com/blog/browser-threat-landscape-mid-year-update-2026).
[^esetcf]: ESET, chiffres du premier semestre 2026 cités par [ITmedia](https://www.itmedia.co.jp/enterprise/articles/2607/30/news071.html), 30 juillet 2026.
[^dbir-3]: Verizon, [2026 Data Breach Investigations Report](https://www.verizon.com/business/resources/reports/dbir/), sections « Social Engineering » et « Results and analysis », mai 2026.
[^ucsd-3]: G. Ho et al., [Understanding the Efficacy of Phishing Training in Practice](https://sysnet.ucsd.edu/~voelker/pubs/phishtrain-oakland25.pdf), IEEE Symposium on Security and Privacy, 2025 ; [présentation de l'université](https://today.ucsd.edu/story/cybersecurity-training-programs-dont-prevent-employees-from-falling-for-phishing-scams).
[^heiding-2]: F. Heiding et al., [Evaluating Large Language Models' Capability to Launch Fully Automated Spear Phishing Campaigns](https://arxiv.org/abs/2412.00586), 2024.

---
