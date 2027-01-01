---
title: Annexe L — Dix exercices corrigés
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/Gouvernance, risques et conformité (GRC).md
note: Gouvernance, risques et conformité (GRC)
up:
- - Gouvernance, risques et conformité (GRC)
  - ../index.md
- - Annexes
  - index.md
---

*Chaque exercice se traite en cinq à quinze minutes, avec le chapitre indiqué sous les yeux. Le corrigé est replié.*

**1. Reformuler un risque (Ch.6).** Une collègue a écrit au registre : « Risque : serveur de fichiers obsolète ». Proposez une formulation que la direction puisse comprendre.

??? success "Corrigé"

    L'énoncé décrit une vulnérabilité. Une formulation complète serait : *en raison d'un serveur de fichiers qui ne reçoit plus de correctifs, un attaquant entré par un poste pourrait chiffrer les documents partagés, et empêcher le service comptable de payer les fournisseurs pendant une semaine*. On y trouve la faiblesse, l'acteur et la conséquence pour l'activité.

**2. Qui notifie ? (Ch.10 et 22)** Un prestataire de paie perd un fichier contenant les salaires de ses 80 entreprises clientes. Qui prévient la CNIL, et dans quel délai ?

??? success "Corrigé"

    Le prestataire est sous-traitant. Il alerte ses clients dans les meilleurs délais, ou dans celui du contrat. Chaque entreprise cliente est responsable de traitement : elle dispose de 72 heures à partir du moment où elle a connaissance de la violation pour notifier. Des salaires et des coordonnées bancaires présentent un risque pour les personnes, qui peut être élevé, d'où l'information des salariés. Le prestataire est lui-même responsable pour la paie de ses propres employés.

**3. Essentielle ou importante ? (Ch.11)** Une entreprise de fabrication de produits alimentaires emploie 900 personnes. Une société d'infogérance en emploie 60. Quel est leur statut probable ?

??? success "Corrigé"

    L'alimentation figure dans les secteurs *critiques* et non *hautement critiques* : malgré ses 900 salariés, la première est une entité importante. La gestion de services informatiques entre entreprises est un secteur hautement critique, mais avec 60 salariés la seconde n'atteint pas le seuil des 250 : elle est aussi une entité importante. Elle suit le règlement d'exécution 2024/2690 et non ReCyF. Seuls les critères de la loi et des décrets font foi.

**4. Calculer des échéances (Ch.11).** Une entité essentielle découvre un incident important le lundi 4 à 9 h. Elle envoie sa notification intermédiaire le mercredi 6 à 18 h. Donnez les trois échéances.

??? success "Corrigé"

    Notification initiale : au plus tard le mardi 5 à 9 h. Notification intermédiaire : au plus tard le jeudi 7 à 9 h, donc respectée. Rapport final : un mois après la notification intermédiaire, donc le 6 du mois suivant. Si l'incident n'est pas terminé, on remet un rapport d'avancement à cette date.

**5. Juger une preuve (Ch.13).** Pour démontrer que les sauvegardes fonctionnent, l'équipe fournit une capture d'écran d'un tableau de bord vert. Que demandez-vous ?

??? success "Corrigé"

    Le tableau indique que des tâches se sont terminées. Il ne dit ni que les données sont lisibles, ni que l'application redémarre, ni que la copie survivrait à un rançongiciel. On demande un procès-verbal daté de restauration : serveur choisi, durée, âge des données, personne qui a vérifié l'application, et lieu de la copie.

**6. Lire un certificat (Ch.13 et 26).** Un fournisseur présente un certificat ISO 27001 dont le périmètre est : « activités commerciales du siège de Lyon ». Il hébergera vos données à Lille. Que concluez-vous ?

??? success "Corrigé"

    Le certificat est authentique et ne vous concerne pas. L'hébergement de Lille est hors périmètre. On demande la déclaration d'applicabilité, un éventuel autre certificat, ou l'on évalue l'hébergement comme s'il n'y avait pas de certificat.

**7. Accepter ou non une dérogation (Ch.14).** Une application médicale n'accepte pas la MFA. L'éditeur promet une version compatible « l'an prochain ». Le métier demande une dérogation permanente.

??? success "Corrigé"

    Une dérogation a toujours une fin. On peut l'accepter pour six mois, renouvelable, avec des compensations : accès seulement depuis le réseau interne ou à travers un portail qui, lui, impose la MFA, droits réduits, journaux surveillés. On demande à l'éditeur une date écrite. La décision est signée par le propriétaire du risque, côté métier.

**8. Interpréter un échantillon (Ch.37).** Vous contrôlez 10 comptes sur 500 et ne trouvez aucune anomalie. Pouvez-vous écrire « 100 % de conformité » ?

??? success "Corrigé"

    Non. Si 10 % des comptes étaient en défaut, la chance de n'en voir aucun en 10 tirages serait de 0,9 puissance 10, soit 35 %. On écrit : « aucune anomalie sur 10 comptes tirés au sort », et l'on augmente l'échantillon ou l'on automatise la vérification.

**9. Trier un projet (Ch.35 et 40).** Le service des ressources humaines veut un outil en ligne qui classe les CV par pertinence. Quel parcours, et quelles questions ?

??? success "Corrigé"

    Parcours renforcé. L'outil traite des données personnelles, il est hébergé chez un tiers et il influence une embauche, un usage à haut risque au sens du règlement sur l'IA (obligations au 2 décembre 2027). On demande notamment : qui décide au final, comment un candidat est informé, comment l'éditeur a recherché les biais, ce que deviennent les CV, combien de temps. Une AIPD est nécessaire, et les représentants du personnel sont informés.

**10. Parler à la direction (Ch.36 et annexe K).** On vous demande : « Si l'on vous donne 260 K€ sur trois ans, serons-nous protégés ? » Répondez en trois phrases.

??? success "Corrigé"

    Une réponse possible : « Non, aucune somme ne garantit l'absence d'attaque. Cette dépense divise par deux environ la chance qu'un rançongiciel nous arrête, et ramène le coût probable d'un arrêt de près de 2 M€ à moins de 700 K€. Il restera un risque que je vous demanderai d'accepter par écrit, et que nous mesurerons chaque année. »

---
