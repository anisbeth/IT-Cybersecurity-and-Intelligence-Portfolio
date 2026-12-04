# TCS Cybersecurity: IAM Readiness, Solution Design, and Implementation Plan

- **Program:** Tata Consultancy Services (TCS) *Cybersecurity Analyst* job simulation on Forage (December 2026)
- **Certificate:** [View certificate of completion](../../certificates/tcs-cybersecurity-analyst-forage.pdf)
- **Role:** IAM developer on TCS's identity and access management (IAM) team
- **Tools:** Microsoft Word, Microsoft PowerPoint, Graphviz (architecture diagram)
- **Frameworks and standards:** NIST SP 800-63 (digital identity), NIST SP 800-207 (Zero Trust), NIST Cybersecurity Framework, SAML 2.0, OpenID Connect, SCIM 2.0
- **Skills:** IAM readiness assessment, IAM solution design, RBAC and least-privilege design, MFA and SSO strategy, implementation planning, integration planning for legacy, third-party, and cloud systems
- **My level:** My third Forage simulation and my first on identity and access management. In the PwC simulation I tested access controls. In this one I designed them and planned the rollout.

**Note:** This is a simulation. TechCorp Enterprises and the people below are fictional. The products I named (SailPoint, Microsoft Entra ID, CyberArk, ServiceNow, Splunk/Sentinel) are my own recommendations, and the timelines, team sizes, and budget split are planning assumptions, not real data.

## The Scenario
TechCorp Enterprises is a global technology company with more than 150,000 employees in over 100 countries. It is in the middle of a digital transformation that keeps adding new software, cloud services, and data repositories. After a run of industry data breaches, leadership wanted to strengthen identity and access management. Our TCS team had three jobs: assess TechCorp's IAM readiness, design tailored IAM solutions, and plan the platform implementation.

| Person | Role |
|---|---|
| Priya | TCS IAM architect, project lead and my manager |
| Rajesh | IAM business analyst |
| Ankit | IAM engineer |
| Ravi | Sent the TechCorp brief for the readiness assessment |

## Quick Glossary (terms I used throughout)
- **IAM (Identity and Access Management):** making sure the right people get the right access to the right resources, for the right reasons, and only for as long as they need it.
- **Authentication vs. authorization:** authentication proves who you are (password, MFA). Authorization decides what you're allowed to do once you're in.
- **Least privilege:** give users only the minimum access their job needs.
- **RBAC / ABAC:** role-based access control grants access by job role. Attribute-based access control adds conditions like location, device, or data sensitivity.
- **JML (joiner–mover–leaver):** the identity lifecycle. Create access when someone joins, change it when they move roles, remove it when they leave.
- **IGA (Identity Governance and Administration):** the platform that automates JML, manages roles, runs access reviews, and enforces SoD rules.
- **SoD (segregation of duties):** no single person holds two conflicting permissions, such as creating a vendor and approving its payments.
- **SSO (single sign-on):** one sign-in gives access to many apps, using standards like **SAML 2.0** or **OpenID Connect (OIDC)**.
- **SCIM 2.0:** a standard for automatically creating, updating, and removing user accounts in other apps.
- **PAM (Privileged Access Management):** vaulting and monitoring admin accounts. **Just-in-time (JIT)** access grants admin rights only when needed, for a limited time.
- **Phishing-resistant MFA:** FIDO2 security keys or passkeys, which an attacker can't phish the way they can phish a one-time code.
- **Zero Trust:** "never trust, always verify." Every access request is checked, no matter where it comes from.

---

## Task 1: IAM Fundamentals

**What I did:** I studied the core IAM concepts and two case studies, then answered an 8-question quiz on them.

| Case study | Problem | IAM solution | Outcome |
|---|---|---|---|
| ABC Healthcare (hospital chain) | Unauthorized access to patient records | Role-based access controls and detailed audit trails | Big drop in unauthorized access incidents; stayed compliant with healthcare rules |
| XYZ Bank | Insider fraud and data breaches | MFA for all employees and real-time audit monitoring with alerts | Big drop in fraud and breaches; stronger customer trust |

**Takeaway:** The two cases solve different problems with different controls. RBAC and audit trails limit *who can see what*. MFA and monitoring make sure *the person signing in is real* and catch misuse quickly.

---

## Task 2: IAM Readiness Assessment

**What I did:** Ravi sent a brief on TechCorp's profile, challenges, and six IAM focus areas. I replied with a summary, the key considerations, a five-step assessment approach, and a readiness checklist.

**Key considerations I flagged:**
- **Scale:** 150,000+ identities across 100+ countries, with regional privacy laws like GDPR.
- **Different user types:** employees, contractors, partners, and customers each need a different identity model.
- **Hybrid environment:** legacy and proprietary systems sit next to cloud services, so integration is the biggest risk.
- **Security vs. user experience:** MFA and least privilege need to be balanced with SSO and self-service.

**Assessment approach:** Kickoff → Discovery → Current-state assessment → Gap analysis against NIST → Readiness report and roadmap

**Checklist areas (8):** strategy and business alignment, user lifecycle management, access control mechanisms, compliance and governance, integration with existing systems, cloud services integration, user experience, and scalability and security operations.

➡️ **Full response with the complete checklist:** [Task2_IAM_Readiness_Assessment.md](Task2_IAM_Readiness_Assessment.md)

---

## Task 3: IAM Solution Design

**What I did:** I wrote a 7-page solution design covering TechCorp's two priority areas: **user lifecycle management** and **access control mechanisms**. For each one I explained the design, the technology, how it fits TechCorp's business processes and objectives, and why I chose it.

![Target IAM architecture](iam-architecture.png)

### Solution 1: Automated user lifecycle management
The HR system drives everything. When HR records a hire, transfer, or termination, the IGA platform works out the correct access and applies it to every connected system. Nobody has to file an IT ticket.

| Event | What happens automatically | Target |
|---|---|---|
| Joiner | Accounts created, birthright and job roles assigned, MFA enrollment pass issued | Access ready on day one |
| Mover | New role's access granted, old role's access removed after a 14-day transition | New access within 24 hours |
| Leaver | Accounts disabled, sessions revoked, all apps deprovisioned | Within 1 hour (minutes if urgent) |
| Contractor | Sponsor required, mandatory end date, re-confirmed every 90 days | Disabled on the end date |

### Solution 2: Layered access control
- **RBAC with least privilege:** birthright roles, job roles, and application roles, refined by ABAC conditions. Default deny, SoD rules blocked at request time, and quarterly access certifications for sensitive apps.
- **Adaptive MFA and SSO:** MFA for 100% of users through Microsoft Entra ID. Phishing-resistant FIDO2 keys for admins. Risk-based conditional access: low risk gets seamless SSO, high risk gets blocked.
- **PAM:** no standing admin rights. Just-in-time elevation through CyberArk, tied to change tickets and recorded.
- **Monitoring:** IGA, Entra ID, and PAM logs feed a SIEM with behavior analytics.

**Key design choices:**
- **HR as the single source of truth.** Manual handoffs between HR and IT cause delays and leave old accounts behind.
- **Immediate deprovisioning.** Accounts still active after someone leaves are a common way in for attackers.
- **ABAC on top of RBAC.** With 150,000+ users, building a separate role for every regional variation would create thousands of roles ("role explosion").
- **Phishing-resistant MFA for high-risk access.** It holds up against MFA-fatigue attacks that can beat SMS codes and simple push prompts.

➡️ **Full design:** [TechCorp_IAM_Solution_Design.pdf](TechCorp_IAM_Solution_Design.pdf)

---

## Task 4: IAM Platform Implementation Plan

**What I did:** I turned the design into an 18-slide implementation plan covering stages, milestones, timelines, resources, integration challenges, testing, deployment, risks, and business alignment.

![Implementation plan preview](deck-preview.png)

### Eight stages over 18 months
| # | Stage | Months | Key output |
|---|---|---|---|
| 1 | Project initiation | 0–1 | Charter and steering committee (M1) |
| 2 | Needs assessment | 1–2 | App inventory and integration backlog (M2) |
| 3 | Detailed design | 2–3 | Signed-off low-level design (M3) |
| 4 | Resource planning | 1–3 | Team, licenses, environments, budget |
| 5 | Build and integrate | 3–15 | Three waves: foundation, core apps, legacy and proprietary |
| 6 | Testing and QA | 4–16 | Five quality gates before every go-live |
| 7 | Deployment | 7–16 | Pilot, then Americas, EMEA, APAC, then legacy apps |
| 8 | Monitor and optimize | 6 onward | KPIs, threat monitoring, handover to operations |

### Overcoming integration challenges
| Challenge | Obstacle | My approach |
|---|---|---|
| Legacy systems | On-prem ERP and Oracle systems lack modern authentication and APIs | JDBC/LDAP connectors, an app gateway that adds SSO and MFA without code changes, ServiceNow tasks where no connector exists |
| Third-party apps | SaaS and partner apps each use different protocols | Standard SAML/OIDC federation and SCIM provisioning, integration standards in vendor contracts, B2B federation for partners |
| Cloud platforms | AWS, Azure, GCP, and Microsoft 365 change fast and spread admin rights | All consoles federated through Entra ID, cloud roles mapped to RBAC, just-in-time cloud admin access through PAM |
| Data synchronization | Role changes have to reach every system | HR as the single source, event-driven updates, daily reconciliation |

**How the rollout avoids disrupting daily operations:** report-only mode for 2–4 weeks before enforcement, a rehearsed rollback plan for every wave, four weeks of hypercare after each go-live, and training four weeks ahead.

➡️ **Full deck:** [TechCorp_IAM_Implementation_Plan.pptx](TechCorp_IAM_Implementation_Plan.pptx) ([PDF version](TechCorp_IAM_Implementation_Plan.pdf))

---

## Why This Matters for an Analyst
Identity has become the main way attackers get in. Many intrusions use stolen but valid credentials (MITRE ATT&CK T1078, *Valid Accounts*) instead of exploits, and once inside they hunt for admin rights. Knowing how IAM is built helps me spot where it breaks: dormant accounts nobody removed, MFA that can be phished or fatigued, standing admin rights, and contractor access that never expired. These are the details that show up in threat reports and incident timelines.

## Files in This Folder
| File | What it is |
|---|---|
| [Task2_IAM_Readiness_Assessment.md](Task2_IAM_Readiness_Assessment.md) | My Task 2 response to Ravi, with the full readiness checklist |
| [TechCorp_IAM_Solution_Design.pdf](TechCorp_IAM_Solution_Design.pdf) | My Task 3 solution design (7 pages) |
| [TechCorp_IAM_Implementation_Plan.pptx](TechCorp_IAM_Implementation_Plan.pptx) | My Task 4 implementation plan (18 slides) |
| [TechCorp_IAM_Implementation_Plan.pdf](TechCorp_IAM_Implementation_Plan.pdf) | PDF version of the deck for viewing in the browser |
| [iam-architecture.png](iam-architecture.png) | Target IAM architecture diagram |
| [deck-preview.png](deck-preview.png) | Preview of six slides from the deck |

---

## What I Learned: My Notes

### IAM basics
- Lifecycle management is the foundation. If accounts aren't created and removed correctly, the best access controls are still protecting the wrong people.
- RBAC alone doesn't scale to a global company. Attributes like location and employment type handle the variations without creating thousands of roles.
- Least privilege is a principle. RBAC, approvals, expiry dates, and access reviews are the mechanisms that enforce it.
- A good rollout plan is mostly about not breaking the business: pilot first, run in report-only mode, and have a rollback ready.

### Interesting finds
- **A quiz question with no correct option:** one Task 3 question asked which principle means "minimum level of access." The answer is least privilege, but it wasn't one of the choices. I picked RBAC as the closest, since it's how least privilege gets enforced.
- **Forage's example answer** used SailPoint for lifecycle management and Oracle Identity Manager for RBAC. I kept SailPoint but used Microsoft Entra ID for SSO and MFA, added CyberArk for privileged access, and added a SIEM for monitoring. Access control at TechCorp's scale needs more than a role engine.

### Changes I made along the way
- My first solution design was 10 pages. I cut it to 7 by removing the cover page and moving the rollout roadmap and risk table into the Task 4 deck, where they fit better.
- I removed all bold formatting from the design document and the deck.

### Files I did not upload
Forage's source materials (the TechCorp briefs, reading content, quiz questions, and the example answer) aren't in this repo. They belong to Forage and TCS, so I summarized them here instead.
