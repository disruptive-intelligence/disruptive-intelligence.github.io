---
title: Sources
source: Cyber/06 Détection & réponse/Détection & SOC/Traiter les alertes de sécurité au quotidien.md
note: Traiter les alertes de sécurité au quotidien
up:
- - Traiter les alertes de sécurité au quotidien
  - index.md
---

Liens vérifiés en décembre 2026. Le tableau de Broadcom n'a pas pu être lu directement : ses valeurs sont recoupées par des sources secondaires.

**Rapports et recommandations**

- Microsoft, [Microsoft Digital Defense Report 2026](https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/msc/documents/presentations/CSR/Microsoft-Digital-Defense-Report-2026-v1.1.pdf), p. 44 et suivantes
- CERT-FR, fiches réflexes *Infostealer*, 11 décembre 2026 : [qualification](https://www.cert.ssi.gouv.fr/fiche/CERTFR-2026-RFX-001/) et [endiguement](https://www.cert.ssi.gouv.fr/fiche/CERTFR-2026-RFX-002/)
- CERT-FR, fiches réflexes *Compromission système*, version 2, 11 août 2025 : [qualification](https://www.cert.ssi.gouv.fr/fiche/CERTFR-2024-RFX-005/) et [endiguement](https://www.cert.ssi.gouv.fr/fiche/CERTFR-2024-RFX-006/)
- CERT-FR, fiches réflexes *Chiffrement en cours*, version 2, 11 août 2025 : [qualification](https://www.cert.ssi.gouv.fr/fiche/CERTFR-2024-RFX-001/) et [endiguement](https://www.cert.ssi.gouv.fr/fiche/CERTFR-2024-RFX-002/)
- CERT-FR, fiches réflexes *Compromission d'un compte de messagerie*, version 2, 11 août 2025 : [qualification](https://www.cert.ssi.gouv.fr/fiche/CERTFR-2024-RFX-003/) et [endiguement](https://www.cert.ssi.gouv.fr/fiche/CERTFR-2024-RFX-004/)
- CNIL, [Notifier une violation de données personnelles](https://www.cnil.fr/fr/notifier-une-violation-de-donnees-personnelles)
- CERT-FR, [Contact](https://www.cert.ssi.gouv.fr/contact/)
- [Cybermalveillance.gouv.fr](https://www.cybermalveillance.gouv.fr/)

**Microsoft : protection du poste**

- Microsoft, [How Microsoft names malware](https://learn.microsoft.com/en-us/defender-xdr/malware-naming)
- Microsoft, [Review event logs and error codes to troubleshoot issues with Microsoft Defender Antivirus](https://learn.microsoft.com/en-us/defender-endpoint/troubleshoot-microsoft-defender-antivirus)
- Microsoft, [Take response actions on a device in Microsoft Defender for Endpoint](https://learn.microsoft.com/en-us/defender-endpoint/respond-machine-alerts)
- Microsoft, [Address false positives/negatives in Microsoft Defender for Endpoint](https://learn.microsoft.com/en-us/defender-endpoint/defender-endpoint-false-positives-negatives)
- Microsoft, [Macros from the internet are blocked by default in Office](https://learn.microsoft.com/en-us/microsoft-365-apps/security/internet-macros-blocked)
- Microsoft, [Windows Sandbox](https://learn.microsoft.com/en-us/windows/security/application-security/application-isolation/windows-sandbox/)

**Microsoft : messagerie et identité**

- Microsoft, [Anti-spam message headers](https://learn.microsoft.com/en-us/defender-office-365/message-headers-eop-mdo)
- Microsoft, [Respond to a compromised email account in Microsoft 365](https://learn.microsoft.com/en-us/defender-office-365/responding-to-a-compromised-email-account)
- Microsoft, [Revoke user access in an emergency in Microsoft Entra ID](https://learn.microsoft.com/en-us/entra/identity/users/users-revoke-access)
- Microsoft, [How number matching works in multifactor authentication push notifications](https://learn.microsoft.com/en-us/entra/identity/authentication/how-to-mfa-number-match)
- Microsoft, [Inside an AI-enabled device code phishing campaign](https://www.microsoft.com/en-us/security/blog/2026/04/06/ai-enabled-device-code-phishing-campaign-april-2026/), 6 avril 2026
- Microsoft Threat Intelligence, [Think before you Click(Fix): Analyzing the ClickFix social engineering technique](https://www.microsoft.com/en-us/security/blog/2025/08/21/think-before-you-clickfix-analyzing-the-clickfix-social-engineering-technique/), 21 août 2025

**Microsoft : événements Windows**

- Microsoft, [4625(F): An account failed to log on](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4625)
- Microsoft, [4732(S): A member was added to a security-enabled local group](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4732)
- Microsoft, [4740(S): A user account was locked out](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4740)
- Microsoft, [6416(S): A new external device was recognized by the system](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-6416)

**Techniques d'attaque**

- The Hacker News, d'après Microsoft, [Microsoft Reveals ClickFix Campaign Using Windows Terminal to Deploy Lumma Stealer](https://thehackernews.com/2026/03/microsoft-reveals-clickfix-campaign.html), mars 2026
- MITRE ATT&CK, [T1003.001 OS Credential Dumping: LSASS Memory](https://attack.mitre.org/techniques/T1003/001/)
- MITRE ATT&CK, [T1091 Replication Through Removable Media](https://attack.mitre.org/techniques/T1091/)
- MITRE ATT&CK, [T1557 Adversary-in-the-Middle](https://attack.mitre.org/techniques/T1557/)
- MITRE ATT&CK, [T1562.001 Impair Defenses: Disable or Modify Tools](https://attack.mitre.org/techniques/T1562/001/)
- [Projet LOLBAS](https://lolbas-project.github.io/)
- [Projet LOLRMM](https://lolrmm.io/)
- [Projet LOLDrivers](https://www.loldrivers.io/)

**Outils et services**

- VirusTotal, [How it works](https://docs.virustotal.com/docs/how-it-works)
- urlscan.io, [FAQ](https://urlscan.io/docs/faq/)
- abuse.ch, [MalwareBazaar](https://bazaar.abuse.ch/browse/)
- abuse.ch, [URLhaus](https://urlhaus.abuse.ch/browse/)
- ICANN, [Registration data lookup tool](https://lookup.icann.org/en)
- Sectigo, [crt.sh](https://crt.sh/)
- GCHQ, [CyberChef](https://gchq.github.io/CyberChef/)
- Microsoft Sysinternals, [Sigcheck](https://learn.microsoft.com/en-us/sysinternals/downloads/sigcheck)
- Microsoft Sysinternals, [Autoruns](https://learn.microsoft.com/en-us/sysinternals/downloads/autoruns)
- Philippe Lagadec, [oletools](https://github.com/decalage2/oletools)
- Didier Stevens, [PDF Tools](https://blog.didierstevens.com/programs/pdf-tools/)
- EICAR, [Download Anti Malware Testfile](https://www.eicar.org/download-anti-malware-testfile/)
- Broadcom, [Action field values for Endpoint Protection](https://knowledge.broadcom.com/external/article/151266/action-field-values-for-endpoint-protect.html)
