---
title: Chapitre 29 — SolarWinds/SUNBURST
source: Cyber/01 CTI & renseignement/Menace cyber/APT — synthèse.md
note: APT — synthèse
up:
- - APT — synthèse
  - ../index.md
- - Partie VIII — Études de cas intégrées
  - index.md
---

la supply chain comme vecteur d'espionnage

Le paradigme de l'espionnage via supply chain — le cas le plus sophistiqué documenté publiquement.

**Acteur :** APT29 / Cozy Bear / Midnight Blizzard (SVR). **Attribution publique :** « probablement russe » en janvier 2021, puis SVR nommé en avril 2021 par les États-Unis et leurs alliés. Confiance : élevée.

**Timeline complète :** septembre-octobre 2019 — activité suspecte dans l'environnement SolarWinds, modifications de « test » dans le code Orion. Février 2020 — SUNBURST est injectée dans la compilation. À partir de mars 2020 — la mise à jour piégée est distribuée ; ~18 000 organisations l'installent. Mars-décembre 2020 — APT29 sélectionne ~100 cibles de haute valeur (Trésor US, Commerce, Homeland Security, Microsoft, FireEye) et déploie des outils supplémentaires (TEARDROP, RAINDROP, GoldMax). Décembre 2020 — FireEye/Mandiant détecte l'intrusion en enquêtant sur le vol de ses propres outils Red Team. Divulgation publique.

**TTP détaillées :** Supply Chain Compromise (T1195.002), Code Signing (T1553.002 — le malware est signé avec Orion), Masquerading (T1036 — premier contact par DNS, puis HTTPS imitant l'Orion Improvement Program), Application Layer Protocol (T1071 — C2 HTTPS), Account Discovery (T1087), Forge Web Credentials (T1606.002 — GoldenSAML pour forger des tokens SAML et accéder à Azure AD/O365 sans credentials), Email Collection (T1114 — accès aux boîtes mail via Graph API), Exfiltration Over C2 (T1041).

**Leçons :** la supply chain logicielle est un vecteur APT majeur, le monitoring du plan de contrôle identity (SAML, OAuth, tokens) est indispensable, l'intégrité du build pipeline est un enjeu stratégique, et Zero Trust s'impose (la confiance implicite dans un fournisseur ne protège pas).

**Comment SUNBURST a été découvert.** L'alerte n'est pas venue d'un outil sophistiqué. Chez FireEye, une personne chargée de la sécurité a remarqué qu'un employé semblait avoir enregistré un second téléphone pour son authentification. Elle l'a appelé. L'employé n'avait rien enregistré. De cet appel est née l'enquête qui a mis au jour l'une des plus vastes opérations d'espionnage connues. Retenez-en une règle facile à appliquer : l'ajout d'un nouveau moyen d'authentification mérite toujours une confirmation par un autre canal.

---
