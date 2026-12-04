# Task 2: IAM Readiness Assessment (my response to Ravi)

This is the reply I submitted in Forage's text box. Ravi sent the TechCorp brief and asked for a summary of key considerations, the assessment steps, and a checklist.

---

**Subject:** RE: TechCorp Brief – IAM Readiness Summary and Assessment Checklist

Hi Ravi,

Thanks for the brief. Below is my summary of TechCorp's situation, the key considerations, the approach I'd take, and a checklist for the readiness assessment.

## Summary
TechCorp is a global IT services company with 150,000+ employees in 100+ countries and a large estate of proprietary software, systems and data. It is in the middle of a digital transformation, and its main concerns are data breaches and cyber threats. It wants a seamless, secure experience for employees, partners and customers, and less manual work in access management. TechCorp already has an IAM strategy, but it needs to be checked against the company's changing needs.

## Key considerations
- **Scale and global reach:** The solution must support 150,000+ workforce identities plus partners and customers, run in multiple regions with high availability, and respect regional data-residency and privacy laws (e.g., GDPR, CCPA).
- **Different user types:** Employees, contractors, partners and customers need different access levels, lifecycles and identity models (workforce IAM, B2B federation and customer IAM).
- **Hybrid environment:** Proprietary and legacy systems will sit alongside cloud services, so integration is a major risk area.
- **Security vs. user experience:** Controls such as MFA and least privilege have to be balanced with SSO, self-service and low-friction authentication.
- **Efficiency:** Manual provisioning and access approvals should be automated wherever possible.

## Assessment steps
1. **Kickoff:** Confirm scope, business goals and success criteria with TechCorp leadership. Identify stakeholders in IT, security, HR, compliance and application ownership.
2. **Discovery:** Gather the current IAM strategy, policies, architecture diagrams, tool inventory, identity stores and application inventory.
3. **Current-state assessment:** Run interviews, workshops and a technical review against the checklist below.
4. **Gap analysis:** Compare findings to best practice (NIST CSF, NIST SP 800-63, Zero Trust/NIST SP 800-207). Rate maturity (1–5) and risk for each focus area.
5. **Readiness report:** Deliver findings and a prioritized roadmap of quick wins and long-term initiatives to feed the solution design phase.

## IAM readiness checklist

### 1. Strategy and business alignment
- Does the IAM strategy support the digital transformation, security, user-experience and efficiency goals?
- Is there an executive sponsor and an IAM governance body?
- Are KPIs defined (e.g., MFA coverage, % of apps on SSO, provisioning time, orphaned accounts)?
- Are budget and staffing adequate, and when was the strategy last updated?

### 2. User lifecycle management
- Is there an authoritative identity source (e.g., the HR system) integrated with IAM?
- Is joiner provisioning automated, and how long does it take for new hires to get access?
- When people change roles, is old access removed to prevent privilege creep?
- Are leavers deprovisioned across all systems promptly (e.g., within 24 hours)?
- Do contractor and partner accounts have sponsors and expiration dates?
- Are orphaned, dormant and service accounts inventoried and cleaned up?
- Are self-service password reset and access-request workflows with approvals in place?

### 3. Access control mechanisms
- Is there a defined RBAC role model, with ABAC used where context matters?
- Is least privilege enforced and are entitlements documented?
- How much MFA coverage is there (all users, remote access, privileged accounts), and does it include phishing-resistant methods?
- How widely is SSO used, and does it run on standard protocols (SAML, OAuth 2.0, OIDC)?
- Is there privileged access management (PAM) with a privileged account inventory, vaulting, just-in-time access and session monitoring?
- Are segregation-of-duties (SoD) rules defined and enforced?
- Is adaptive/risk-based access in place, and is the company moving toward Zero Trust?

### 4. Compliance and governance
- Have the regulations that apply in each region been identified (GDPR, CCPA, SOX, ISO 27001, SOC 2, PCI DSS where relevant)?
- Are IAM policies and standards documented and approved?
- Are periodic access reviews and certifications done? How often, and what is the completion rate?
- Are access logs centralized (e.g., in a SIEM), retained and protected from tampering?
- Can the company produce audit-ready reports on demand?

### 5. Integration with existing systems
- Is there a full inventory of applications and identity stores (AD, LDAP, proprietary directories)?
- What % of applications are integrated with central IAM?
- Can legacy and proprietary apps use modern protocols, or will they need connectors or gateways?
- Are HR, ITSM and SIEM integrated with IAM?
- Are there duplicate identities across directories that need consolidating?
- How will integration avoid disrupting business operations?

### 6. Cloud services integration
- Is there an inventory of IaaS, PaaS and SaaS services, including any shadow IT?
- Are cloud apps federated with the central identity provider?
- Is SCIM used for automated SaaS provisioning?
- Is hybrid identity synchronization working (e.g., AD to Entra ID)?
- Are cloud entitlements governed and kept to least privilege?
- Does IAM match TechCorp's cloud strategy? Has identity as a service (IDaaS) been evaluated?

### 7. User experience
- How many separate credentials does each user manage? Is there a unified SSO portal?
- Is MFA low-friction (push, passwordless, adaptive)?
- What is the help-desk ticket volume for passwords and access requests?
- Is partner onboarding efficient?
- Do customers get easy registration, social login and consent management?
- Is the experience localized and accessible for a global workforce?

### 8. Scalability, security operations and resilience
- Can the platform scale to TechCorp's workforce and customer base, with high availability and disaster recovery?
- Are identity-based threats monitored (anomalous logins, credential misuse)?
- Is there an incident response process for compromised accounts?

Next, I'd like to schedule stakeholder interviews and send TechCorp a documentation request list. Two questions:
1. Which regulations and regions should we prioritize?
2. Which cloud providers does TechCorp use?

Best regards,
Arthur Nisbeth
IAM Developer, Tata Consultancy Services (TCS)
