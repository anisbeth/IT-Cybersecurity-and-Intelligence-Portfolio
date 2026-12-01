# Mastercard Cybersecurity: Phishing Simulation & Awareness Training

- **Program:** Mastercard *Cybersecurity* job simulation on Forage (December 2026)
- **Certificate:** [View certificate of completion](../../certificates/mastercard-cybersecurity-forage.pdf)
- **Role:** Analyst on Mastercard's Security Awareness Team
- **Tools:** Microsoft PowerPoint
- **Skills:** Phishing simulation design, security awareness training, results analysis, data interpretation
- **My level:** My second Forage simulation and my first on the human side of security — social engineering and awareness rather than packet analysis.

**Note:** This is a training simulation. The company data below is fictional, and the sample "phishing" email was built for an internal awareness test, not to deceive anyone.

## The Scenario
I played an analyst on the Security Awareness Team. Phishing is one of the most common threats a company like Mastercard faces, and one successful attempt can cost millions. The team reduces that risk by running a monthly phishing simulation — sending staff a safe fake phishing email, then using the results to target training where it's needed most.

## Task 1: Design a Phishing Email Simulation
I was given an "obvious fake" and asked to make it believable enough to be a useful test. A good simulated phishing email needs real-looking context, a hyperlink masked inside text, clean spelling and grammar, and small points of legitimacy.

**The original obvious fake:** sent from a Gmail address, addressed to "(insert name)," with sloppy grammar, an "URGENT!" subject, a one-hour deadline, and a raw Wikipedia link.

**My improved version:**

```
From:    it-support@mastercard.com
To:      employee@mastercard.com
Subject: Please Reset Your Mastercard Password

Hi John,

This is a message from the Mastercard IT Support team. We recently
updated our security system and noticed some unusual login activity
on your account.

To keep your account safe, please reset your password by the end of
today. You can reset your password here using your normal work login.
                        ^-- link text masks the real (benign) destination

If you don't do this, your account may be locked and you will have to
call the help desk to get back in.

Thanks,
Mike Johnson
IT Support Team, Mastercard
```

**What makes it work:** a believable corporate sender, a plausible reason (a security update), a link hidden behind friendly text, correct grammar, and a soft "end of today" deadline instead of a panicky one-hour threat. The urgency is subtle, which is exactly what makes a real campaign more convincing than the obvious fake.

## Task 2: Interpret the Results
After the campaign ran, I reviewed the per-team results to find who needed training. The metric that matters most is **phishing success rate** — the share of staff who clicked *and* entered personal information, i.e. a real compromise.

| Team | Email open rate | Click-through rate | Phishing success rate |
|---|---|---|---|
| IT | 80% | 2% | 0% |
| **HR** | **100%** | **85%** | **75%** |
| Card Services | 60% | 50% | 10% |
| Reception | 40% | 10% | 0% |
| Engineering | 70% | 4% | 1% |
| **Marketing** | **65%** | **40%** | **38%** |
| R&D | 50% | 5% | 2% |
| **Company average** | 66% | 28% | 18% |

**My conclusion:** **HR and Marketing** are the most at-risk. Both sit far above the 28% click and 18% success averages, and both actually handed over credentials at a high rate. Card Services clicked a lot (50%) but only 10% gave up information, so its real exposure is below average. IT, Reception, Engineering, and R&D barely engaged. HR and Marketing get trained first.

## Task 3: Awareness Training Presentation
I built a short (4-slide) awareness deck for the HR and Marketing teams, kept clear, concise, and visual because employees tend to tune out dense training.

![Phishing awareness deck preview](deck-preview.png)

The deck covers what phishing is (tied back to each team's own failure rate so it feels relevant), the common tactics to recognize — urgency and threats, fake senders, masked links, and too-good-to-be-true offers — and five practical habits that end on "when in doubt, report it."

➡️ **Full deck:** [Phishing_Awareness_Training.pptx](Phishing_Awareness_Training.pptx)

## Why This Matters for an Analyst
Phishing is the entry point for a large share of real intrusions, and the defense is as much human as technical. The same instinct a social engineer exploits — urgency, authority, a plausible story — is what analysts and employees have to learn to catch. Reading campaign results to find the weakest teams, then communicating the risk in plain language a non-technical audience will act on, is core security-awareness work.

## Files in This Folder
| File | What it is |
|---|---|
| [Phishing_Awareness_Training.pptx](Phishing_Awareness_Training.pptx) | My Task 3 awareness deck for the HR and Marketing teams |
| [deck-preview.png](deck-preview.png) | Preview image of the four slides |

**Source materials:** Forage's scenario documents and templates belong to Forage and Mastercard, so I summarized them here rather than republishing them.
