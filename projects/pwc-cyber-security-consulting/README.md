# PwC Cyber Security Consulting: SOX Controls Assessment

- **Program:** PwC US *Cyber Security Consulting* job simulation on Forage (November to December 2026)
- **Certificate:** [View certificate of completion](../../certificates/pwc-cyber-security-consulting-forage.pdf)
- **Tools:** Microsoft Excel, Microsoft PowerPoint
- **Frameworks and references:** Sarbanes-Oxley (SOX), IT General Controls (ITGCs), NIST SP 800-64 Rev. 2 (security in the system development life cycle)
- **My level:** My first audit and compliance project. My first four projects were packet analysis. This one is the governance side of cybersecurity: checking whether a company's controls are designed well and actually followed.

**Note:** This is a simulation. MedTech Industries, CorpLaw, and every person named below are fictional, and the tasks don't reflect actual PwC client work.

## Why I Did This Project
I'm building hands-on cybersecurity skills as I work toward a cyber intelligence analyst
role. Most of my practice so far has been technical, but a lot of real security work is
about controls: who can approve a payment, who can push code to production, and whether
anyone checks. I wanted to see how a Big Four consulting team assesses those controls for
a client, and how they report what they find. I wrote this page as a record of what I did,
so I can repeat the process later.

## The Scenario
I played a new associate in PwC's Enterprise Risk and Control Solutions group. The client,
**MedTech Industries**, is a healthcare start-up planning to go public next year. Once it's
public, it has to comply with **Sarbanes-Oxley (SOX)**, and leadership already suspected
its processes wouldn't pass.

| Person | Role |
|---|---|
| Sheryl | PwC senior associate, my lead |
| Bob | MedTech IT manager for the new payroll system |
| CorpLaw IT manager | Walked us through change management for CorpLaw, MedTech's legal case system |
| Tim White | MedTech Compliance Program Manager, the audience for my final slide |

## Quick Glossary (terms I had to learn first)
- **SOX (Sarbanes-Oxley Act):** a U.S. law passed after the Enron and WorldCom scandals.
  Public companies have to prove their financial numbers come from processes with working controls.
- **Control:** a check that stops a mistake or fraud (preventive) or catches it afterward (detective).
  A lock on a door is preventive. A security camera is detective.
- **Procure-to-pay (P2P):** the steps from "we need something" to "the vendor got paid."
- **Three-way match:** paying an invoice only after it matches the purchase order (what we ordered)
  and the goods receipt (what actually arrived). Like checking your receipt against your order and
  what's in the bag.
- **Segregation of duties (SoD):** no single person handles a transaction from start to finish.
  It's the reason a bank vault needs two keys.
- **ITGCs (IT General Controls):** controls over the IT systems themselves. The big three are
  access to programs and data, program changes, and computer operations.
- **SDLC (System Development Life Cycle):** the phases a system goes through, from the idea to
  retirement. NIST lists five: Initiation, Development/Acquisition, Implementation, Operations
  and Maintenance, and Disposal.
- **Change management:** the process for requesting, testing, approving, and moving a system change into production.
- **Emergency change:** a change pushed to production right away. The approvals come after.
- **CAB (Change Advisory Board):** the group that gives final approval for changes.
- **UAT (User Acceptance Testing):** the person who asked for the change tests it and confirms it works.
- **Walkthrough:** a meeting where the client explains a process step by step so the auditor can understand it.
- **Test of Design (ToD):** "If people follow this control, would it work?"
- **Test of Operating Effectiveness (ToE):** "Did people actually follow it?" You prove this by inspecting evidence.
- **Exception vs. gap:** an *exception* means a control exists but failed when tested. A *gap*
  means a control is missing or poorly designed.

---

## Task 1: P2P Risk Assessment

**What I did:** I read MedTech's P2P standard operating procedure (SOP) and compared it to
two reference documents from Sheryl (UCSF's *ITGCs 101* slides and an HHS article on cash
disbursement controls), plus outside articles on P2P controls. Then I wrote up the gaps, the
risk each one creates, and questions for the client.

**The process as the SOP describes it:**
Requisition → vendor quote → purchase order → goods receipt → invoice check → check payment

**My biggest finding:** one purchasing coordinator can make the request, pick the vendor,
create the PO, and write and sign the check. No one else checks their work at any point.

### Business process gaps

| # | Gap | Risk |
|---|---|---|
| 1 | Every requisition from any employee is approved automatically. No manager or budget check. | Unneeded or unauthorized purchases |
| 2 | Only one vendor quote, no approved vendor list, no bidding rule, no vendor vetting. | Fake vendors, kickbacks, unqualified suppliers |
| 3 | The only "approval" of a PO is the supplier confirming they got it. | The company commits to purchases nobody inside approved |
| 4 | Goods go straight to storage. Nobody counts them or checks quality against the PO. | Paying for wrong or bad items, which matters more for a medical company |
| 5 | Warehouse staff match the invoice to the goods receipt only, not the PO. The same team receives goods and approves invoices. No AP team and no duplicate check. | Overpaying, paying twice, paying for items never ordered |
| 6 | The coordinator who handled the request and quote can also write and sign the check. No second signature on large checks. | One person can commit fraud from start to finish. **Highest risk in the SOP.** |
| 7 | No one is assigned to record payments, reconcile the bank account, or review disbursements. Checks can go out up to 90 days after delivery. | Wrong financial records, missed fraud, late fees |

### System control gaps

| # | Gap | Risk |
|---|---|---|
| 1 | The Procurement System auto-approves requests. No approval workflow. | Spending no one approved |
| 2 | No system three-way match. Payment is triggered by a manual "Invoice Validated" checkbox. | Invoices paid without a real check |
| 3 | The General Ledger (GL) uses a **shared password**. | No one can tell who did what |
| 4 | Anyone can get access by emailing a request. No manager approval and no removal process. | Too much access, and old accounts that stay active |
| 5 | Admin rights are granted on **verbal phone approval**, and the phone number is printed in the SOP. | An attacker could call and talk their way into admin rights |
| 6 | Procurement owns and controls access to its own system. No set access review schedule. | No independent check on who has access |
| 7 | One user can create a request, create a PO, and start a payment. | One person controls a whole purchase |
| 8 | Procurement, warehouse, and GL systems aren't connected. Data is retyped. | Errors no one catches |
| 9 | Nothing limits who can add vendors or change their bank details. | Fake vendors or redirected payments |
| 10 | No mention of logging, password rules, MFA, change management, backups, or incident response. | Problems go unnoticed, data could be lost |

**Questions I'd ask the client (top five of eleven):**
1. Is the automatic approval on purpose? Is there a dollar limit or an approval chart?
2. Who can sign checks, and do large checks need two signatures?
3. Why do invoices go to the warehouse and not to an accounts payable team?
4. How many people share the GL password? Is any activity logged?
5. Does this SOP match how the work is really done?

**What I'd fix first:** the payment segregation of duties problem, the shared GL password,
and admin access by phone.

**Why this matters for an analyst:** Weak access controls and missing segregation of duties
are how insider fraud and vendor payment fraud happen. Granting admin rights over the phone
is the same weakness attackers exploit when they call a help desk pretending to be an employee.

---

## Task 2: SDLC Walkthrough with Bob

**What I did:** I compared MedTech's SDLC SOP for its new payroll system (replacing Excel)
to NIST's SDLC guidance, made a list of questions, and then worked through a six-question
simulated meeting with Bob, the IT manager. Bob only had 30 minutes and is known for short answers.

### Gaps between MedTech's SOP and NIST

MedTech said it adopted NIST and modified it. Most of the SOP copies NIST almost word for
word, so I looked for what was left out.

| NIST phase | What MedTech's SOP left out |
|---|---|
| Disposal | **The whole phase.** NIST has five phases and the SOP has four. This matters because the old Excel payroll files hold sensitive data and will be retired. |
| Initiation | Naming an Information System Security Officer (ISSO), and rating the data for confidentiality, integrity, availability, and privacy |
| Development | Security plans, and the type of testing (NIST says functional and security testing; the SOP just says "conduct testing") |
| Implementation | **The requirement to do design reviews and system tests before go-live.** The SOP still says to document the results of design reviews, but it never says to perform them. |
| Operations and Maintenance | Configuration management: documenting each change and its security impact |

The SOP also says "should" throughout and names no owners or sign-offs. The only role it names is the Payroll System Owner.

### My walkthrough strategy
- Tell Bob up front that we read the SOP, so his 30 minutes go to the gaps.
- Start with open "walk me through" questions tied to something in the SOP.
- When he gives a short answer, ask him to elaborate.
- Present gaps as leading practices, not as rule violations.
- Plan for an email or short follow-up meeting, because we probably wouldn't get through everything.

### How the meeting went

| # | Bob said | My response | Why |
|---|---|---|---|
| 1 | Walked through the phases, said "it's all in the SOP." He named **five** phases, including Decommission. | "We read the SOP and have a good understanding, but we were hoping to get some clarity on a few things." | Shows we did the prep and moves straight to the gaps. (Also, his five phases don't match the SOP's four.) |
| 2 | "What would be your first question?" | "After reading through your development process, can you expand on what kind of system testing is performed?" | Open, based on the SOP, and not accusatory like "Why is there no mention of testing?" |
| 3 | "We perform functional and security testing." | "Could you elaborate on the functional and security testing?" | His answer only confirmed testing happens. It didn't say who, what, or who signs off. |
| 4 | "No" to design reviews before go-live: "We take the requirements at face value." | "Leading practices recommend performing design reviews... this may be an area for you to consider." | NIST is a leading practice for a private company, not a law. "But NIST requires it" would be wrong and confrontational. |
| 5 | "Did you find any gaps in the maintenance section?" | "Yes. I didn't see configuration management for changes to the system. Is this something you have in place?" | Honest and specific. Bob said they do it but left it out of the SOP. |
| 6 | Out of time and standing up. | "I'll send my last questions by email. May we schedule a quick meeting to go through the last two?" | Respects his time without leaving gaps open. |

**Result:** Bob confirmed that no design reviews happen before go-live. That became the
SDLC gap on my final slide.

**Why this matters for an analyst:** Walkthroughs are interviews. The same skills I used as
an Army intelligence analyst apply: prepare from documents first, ask open questions, and
follow up when the answer is thin.

---

## Task 3: ITGC Test of Design and Operating Effectiveness

**What I did:** Using Sheryl's notes from the CorpLaw walkthrough and her finished example
for Control 1.1, I documented the Test of Design and Test of Operating Effectiveness for
Controls 1.2 and 1.3 in the testing workbook. I inspected the evidence the client provided:
a change request form and the developer and implementer user lists.

| Control | What it should do | Evidence | Result |
|---|---|---|---|
| 1.1 Changes are authorized, tested, and approved | Management approves before development and before production. Testing is independent. | Change request (CR) 123 | No exceptions (Sheryl's example) |
| 1.2 Emergency changes | IT Director approves within 24 hours of implementation. CAB approves within 5 days. | Emergency CR 150 | **Exception noted** |
| 1.3 Segregation of duties | No user has both the developer role (CorpLawDev) and the implementer role (CorpLawImp). | Full user lists, 4 users per role | **Exception noted** |

### Control 1.2: Emergency changes
**Test of Design:** The design is reasonable: skip CAB approval before an emergency change,
then get approvals quickly after. One issue: the written control says all approvals happen
within **one business day**, but the walkthrough said CAB approval can take up to **five days**.
MedTech should update the control description to match.

**Test of Operating Effectiveness:** CR 150 added a new VP as an approver in CorpLaw and was
requested and implemented on the same day. I found four deviations:
1. No evidence the IT Director approved the change within 24 hours.
2. No evidence of CAB approval. The "Change Control Committee" box was signed by the
   requestor himself, and it wasn't dated. **He approved his own change.**
3. The test plan describes a "sort feature," which had nothing to do with this change. The
   test results only say "Pass," with no name or date.
4. The priority and impact fields were blank.

### Control 1.3: Segregation of duties
**Test of Design:** Two separate roles for developers and implementers keep anyone from
promoting their own change.

**Test of Operating Effectiveness:** I compared the two user lists. **Martin France (MFra11)
is active in both roles**, so he could build a change and push it to production himself.

I also flagged a follow-up: the implementer who promoted both sampled changes, and the
developer of CR 123, don't appear on either list. That means the lists might be incomplete,
and an incomplete list can't prove segregation of duties.

**Why this matters for an analyst:** The change process is how code gets into production.
A developer who can also deploy could slip in a backdoor with no second person looking.
Emergency changes are the easiest place to hide that, because the approvals come after the fact.

---

## Task 4: Controls Testing Summary Presentation

**What I did:** I built a one-slide summary for Tim White, MedTech's Compliance Program
Manager, starting from Sheryl's template. We only had 30 minutes with him, and she expected
most of the time to go to the two CorpLaw exceptions.

![Summary of Results slide](04-summary-of-results-slide.png)

**Design choices:**
- Three rows only: the two CorpLaw exceptions and the one SDLC gap.
- Red "Exception noted" and amber "Gap noted" labels, so Tim can tell a failed control from a missing one at a glance.
- Every recommendation has two parts: a fix, plus a **review control** that would catch the
  next failure (a monthly review of emergency changes and a quarterly access review). Sheryl
  pointed out that when a control fails, a later review should catch it, and MedTech didn't
  seem to have any review controls.

**Why this matters for an analyst:** A senior leader reads the slide, not the workbook.
Intelligence briefings work the same way: bottom line first, and only what the decision-maker needs.

---

## Files in This Folder

| File | What it is |
|---|---|
| [MedTech_Summary_of_Results.pdf](MedTech_Summary_of_Results.pdf) | My Task 4 summary slide |
| [CorpLaw_ToD_and_ToE_Workbook.xlsx](CorpLaw_ToD_and_ToE_Workbook.xlsx) | My Task 3 testing workbook. Control 1.1 is Sheryl's example. I wrote 1.2 and 1.3. |
| [04-summary-of-results-slide.png](04-summary-of-results-slide.png) | Image of the slide for this page |

---

## What I Learned: My Notes

### Audit basics
- A control can pass the Test of Design and still fail the Test of Operating Effectiveness. Control 1.2 did exactly that.
- An exception (a control that failed) is different from a gap (a control that's missing). The slide shows both.
- Every fix for a failed control should include a review that would catch the next failure.
- Evidence has to be complete before you can trust it. A user list missing the people who actually did the work can't prove anything.
- Real testing of a daily control uses 30 to 60 samples. The simulation used one, just to practice the format.

### Interesting finds
- **The missing sentence:** MedTech's SDLC SOP copied NIST almost word for word but dropped the one sentence requiring design reviews and system tests before go-live. Bob then confirmed they don't do them.
- **Five phases vs. four:** Bob said MedTech has five SDLC phases, including Decommission, but the SOP only lists four.
- **A phone number for admin rights:** the P2P SOP printed the number to call for administrator access right in the procedure.
- **Approving your own change:** in CR 150, the requestor signed the approval box himself.
- **Name mismatch:** the implementer is recorded as both "Rex Jones" and "Rex Johnson," which should be confirmed.

### Mistakes I made (and what fixed them)
- My first Task 1 write-up was long and formal. I rewrote it in short, simple sentences and fit
  it to Forage's plain text response box instead of email format.

### Files I did not upload
Forage's source documents (the client SOPs, change request forms, user lists, walkthrough
notes, and slide template) aren't in this repo. They belong to Forage and PwC, so I
summarized them here instead.
