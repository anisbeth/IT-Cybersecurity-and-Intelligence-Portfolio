# Datacom Cyber Security Operations: Ransomware Breach Report and Risk Assessment

- **Program:** Datacom *Cyber Security Operations* job simulation on Forage (December 2026)
- **Certificate:** [View certificate of completion](../../certificates/datacom-cyber-security-operations-forage.pdf)
- **Role:** Cybersecurity analyst on an internal security team (Task 1) and a cyber security consultant reviewing a client (Task 2)
- **Tools:** Microsoft Word, MITRE ATT&CK
- **Frameworks and standards:** MITRE ATT&CK, ASD Essential Eight, Australia's Notifiable Data Breaches scheme (Privacy Act 1988), New Zealand Privacy Act 2020, 5x5 likelihood × consequence risk matrix
- **Skills:** Breach investigation, attack chain reconstruction, ATT&CK mapping, business impact analysis (legal, financial, reputational, operational), threat and vulnerability identification, inherent and residual risk rating, risk treatment planning
- **My level:** In the Deloitte simulation (P008) I found the attacker in the logs. This one starts after the breach: explaining to executives what it means for the business, then rating a client's risks before the next one happens.

**Note:** This is a simulation. Orion Health Services and RetailNova are fictional. The Australian and New Zealand legal points are what I researched for the scenario, not legal advice. Risk owners in Task 2 are job titles I suggested, because the brief didn't name any staff.

## The Scenario
| Task | Company | What I had to produce |
|---|---|---|
| 1. Introduction to cyber security | **Orion Health Services**: 250-person healthcare tech provider running cloud software for clinics in Australia and New Zealand | A breach impact report for the executive team after a ransomware attack |
| 2. Cybersecurity risk assessment | **RetailNova Pty Ltd**: Melbourne retailer with 1,200 staff, 85 stores, an online store, Salesforce, SAP and AWS | A threat and vulnerability identification table and a risk assessment on Datacom's template |

## Quick Glossary
- **Ransomware / double extortion:** malware that encrypts files for a ransom. "Double extortion" means the attacker also steals the data and threatens to leak it.
- **IOC (indicator of compromise):** evidence that an attack happened, such as a bad IP address, a hacking tool, or a file extension.
- **Mimikatz:** a tool that pulls passwords and login tokens out of Windows memory.
- **MITRE ATT&CK:** a public catalog of attacker techniques, each with an ID (for example, T1566.001 is a phishing attachment).
- **Essential Eight:** the Australian Signals Directorate's eight baseline controls, including macro blocking, MFA, restricting admin rights and backups.
- **Inherent vs. residual risk:** inherent is the risk with no controls; residual is the risk left after the controls already in place.
- **Risk rating:** likelihood (1–5) × consequence (1–5), read off a colour-coded matrix as LOW, MEDIUM, HIGH or EXTREME.

---

## Task 1: Orion Health Services Ransomware Breach Report

**What I did:** I worked from the IT team's observations and three IOCs to rebuild how the attack happened, then wrote an executive report covering the findings, the weaknesses exploited, the business ramifications, and recommendations.

![Orion attack chain](orion-attack-chain.png)

### What I found
- **Entry point:** a phishing email with a malicious Excel attachment, opened by a finance team member.
- **Attack path:** macro runs → Mimikatz steals credentials → login from an overseas IP → spread to the file server, HR and finance systems, and the backup server → data sent out → files encrypted with `.orionlock`.
- **Data exposed:** employee payroll records, patient appointment schedules, and internal system credentials. The unusual outbound traffic before encryption means the data should be treated as stolen, not just locked.

### Seven weaknesses that lined up
| # | Weakness | How the attacker used it |
|---|---|---|
| 1 | Staff not equipped to spot phishing | Got a foothold |
| 2 | Macros in internet files allowed to run | Ran attacker code |
| 3 | Weak or missing MFA, no location checks on logins | Logged in as a real employee from overseas |
| 4 | Passwords readable in memory, too many admin accounts | Gained admin-level access |
| 5 | Flat network | Moved freely between servers |
| 6 | Backups online, on the same credentials | Encrypted part of the backups, raising pressure to pay |
| 7 | Limited monitoring and no outbound traffic controls | Took data and encrypted systems without being stopped |

### Business ramifications
- **Legal:** very likely notifiable in both countries. In Australia, the Notifiable Data Breaches scheme requires an assessment within 30 days. New Zealand's regulator expects notice within 72 hours of knowing a breach is notifiable. Any ransom payment must be reported to ASD within 72 hours (for businesses with turnover of A$3 million or more).
- **Financial:** forensics, legal costs, rebuilding, notifying and supporting affected people, lost contracts, and possible penalties.
- **Reputational:** clinics trusted Orion with their patients' data, and patients may blame their clinic.
- **Operational:** payroll, invoicing and supplier payments were down, and recovery was slower because the backups were partly encrypted.

### Recommendations (17 actions in three phases)
| Phase | Examples |
|---|---|
| Immediate (0–7 days) | Isolate systems, reset every credential (including KRBTGT twice), report to ASD's ACSC, start the breach assessment, don't pay the ransom |
| Short term (30–90 days) | Phishing-resistant MFA, block internet macros, EDR with credential protection, separate admin accounts, offline/immutable backups |
| Long term (6–12 months) | Network segmentation, SIEM alerting, phishing simulations, a tested ransomware response plan, Essential Eight Maturity Level Two |

I also mapped each stage to MITRE ATT&CK (T1566.001, T1204.002, T1003.001, T1078, T1021, T1041, T1486, T1490) in the report's appendix.

➡️ **Full report (11 pages):** [Orion_Health_Ransomware_Incident_Report.pdf](Orion_Health_Ransomware_Incident_Report.pdf)

---

## Task 2: RetailNova Cybersecurity Risk Assessment

**What I did:** I used Datacom's template to identify nine assets with their threats, vulnerabilities and mitigation ideas. I then completed a full risk assessment for four priority risks, rated them on the 5x5 matrix, and plotted them.

**Assets reviewed:** the e-commerce site and app, payment integrations (PayPal, Afterpay), customer data in Salesforce, POS systems in 85 stores, SAP ERP, AWS, staff identities with BYOD and VPN, Microsoft Teams and Slack, and third-party vendors.

### The four risks
| ID | Risk | Inherent | Residual | Target after treatment |
|---|---|---|---|---|
| R01 | Credential compromise through phishing and vishing | EXTREME | HIGH | MEDIUM |
| R02 | Ransomware outage across stores, e-commerce and SAP | EXTREME | HIGH | MEDIUM |
| R03 | Customer data breach through a third-party vendor | HIGH | HIGH | MEDIUM |
| R04 | Account takeover and web attacks on the e-commerce platform | HIGH | HIGH | MEDIUM |

![RetailNova risks plotted on the 5x5 matrix](retailnova-risk-matrix.png)

### Why the ratings came out this way
- **Each risk ties to RetailNova's own history:** phishing of customer service staff (2023), a ransomware attempt that still caused two hours of downtime (2024), and a marketing vendor leak of 5,000 customer emails (2025).
- **R03 stays HIGH after controls** because the brief describes no vendor controls at all. Residual risk can't drop below inherent when nothing is in place.
- **Biggest gaps:** only basic awareness training, no MFA described, unmanaged BYOD devices on the VPN, and no vendor risk management.
- **Highest-value fixes:** phishing-resistant MFA with device checks, EDR with tested offline backups, a vendor security program, and a WAF with bot protection for the online store.

➡️ **Full report:** [RetailNova_Risk_Report.docx](RetailNova_Risk_Report.docx) ([PDF version](RetailNova_Risk_Report.pdf))

---

## Why This Matters for an Analyst
Threat intelligence only helps if decision-makers act on it. Task 1 was about turning IOCs and an attack chain into consequences executives care about: legal deadlines, costs, and trust. Task 2 was the reverse direction: using a company's incident history and threat trends to predict where the next attack will land and rank what to fix first. Both are the same skill I used as an Army all-source analyst: answering "so what?" for the person who has to decide.

## Files in This Folder
| File | What it is |
|---|---|
| [Orion_Health_Ransomware_Incident_Report.pdf](Orion_Health_Ransomware_Incident_Report.pdf) | My Task 1 breach impact report for Orion's executive team |
| [orion-attack-chain.png](orion-attack-chain.png) | Attack chain diagram from the Task 1 report |
| [RetailNova_Risk_Report.docx](RetailNova_Risk_Report.docx) | My Task 2 risk report on Datacom's template |
| [RetailNova_Risk_Report.pdf](RetailNova_Risk_Report.pdf) | PDF version for viewing in the browser |
| [retailnova-risk-matrix.png](retailnova-risk-matrix.png) | The four risks plotted on the 5x5 matrix |

---

## What I Learned: My Notes

### Breach reporting
- An executive report leads with what happened, what was taken, and what to do. ATT&CK IDs and IOCs go in an appendix.
- "Encrypted" and "stolen" are different findings. Outbound traffic before encryption means planning for a data breach, not just an outage.
- Partly encrypted backups are a finding of their own: they show the backups shared the network and credentials with everything else.

### Risk assessment
- Residual risk only drops when a control actually works against that threat. Antivirus helps with ransomware but does nothing about a vendor leak.
- A company's own incident history is the best evidence for likelihood. Three incidents in three years made "Likely" easy to justify.

### Interesting finds
- **Payroll data and the employee records exemption:** Australia's Privacy Act has an exemption for employee records, but it doesn't cover tax file numbers, so payroll data still needs to be treated as notifiable.
- **Vishing against Salesforce:** in 2025, attackers phoned staff and talked them into approving malicious apps in Salesforce, with retailers among the targets. That fit RetailNova's 2023 attack on customer service staff.

### Changes I made to the template
- The template had a "Risk Monitoring and Review" heading with no box under it, so I added a Monitoring row to each risk.
- I filled in the template's email block as a short cover note to RetailNova's leadership.

### Files I did not upload
Forage's source materials (the scenario briefs, the blank template, and the quiz questions) aren't in this repo. They belong to Forage and Datacom, so I summarized them here instead.
