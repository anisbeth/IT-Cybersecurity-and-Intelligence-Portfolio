# Deloitte Cyber: Investigating a Data Leak Through Web Activity Logs

- **Program:** Deloitte Australia *Cyber* job simulation on Forage (December 2026)
- **Certificate:** [View certificate of completion](../../certificates/deloitte-cyber-forage.pdf)
- **Role:** Member of Deloitte's cyber team supporting a client during a suspected breach
- **Tools:** Python (log parsing and interval analysis), Matplotlib
- **Skills:** Web log analysis, spotting automated activity, network access reasoning, incident triage
- **My level:** My fourth Forage simulation. P001–P004 had me reading packets; this one was about reading application logs to find one bad actor among 77 users.

**Note:** This is a training simulation. Daikibo Industrials and all the log data are fictional.

## The Scenario
Daikibo Industrials, a manufacturer, had sensitive information about its production problems published by a major news outlet. Its assembly lines had stopped, and the leak threatened supply chains that depend on it. Daikibo suspected its new **telemetry dashboard**, a web page showing the live status of machines in four factories (Meiyo, Seiko, Shenzhen and Berlin), had been breached. My job was to answer two questions:

1. Could an attacker on the internet have reached the dashboard directly, without Daikibo's VPN?
2. Does the dashboard's web activity log show a suspicious user, and if so, which one?

## Quick Glossary
- **Intranet:** a company's private internal network. Pages on it can't be reached from the public internet.
- **VPN:** an encrypted tunnel that puts a remote employee's device onto that private network.
- **Private IP address:** addresses like `192.168.x.x` that are reserved for internal networks and are never routed across the internet.
- **API request:** the dashboard page asking the server for data (here, machine statuses) behind the scenes.
- **401 Unauthorized:** the server's reply when a request comes without a valid login.

## Task 1: Could the Attack Come Straight From the Internet?
**No.** The dashboard lives on Daikibo's intranet, and every request in the log came from a static internal `192.168.0.x` address. Someone outside the network can't even load the login page, so stolen passwords or brute-forcing wouldn't help an outsider on their own. Whoever pulled the data had to be **inside**: a VPN connection, a compromised internal device, or an insider.

That narrows the investigation from "anyone on the internet" to "someone with internal access," which is why the log was the right next place to look.

## Task 2: Finding the Suspicious User
The log holds 1,920 requests from 77 internal IP addresses over five days (June 25–29, 2021), one block per IP. A normal visit follows the same pattern every time:

**Login → page resources (`index.css`, `index.js`) → API requests for machine statuses**

The dashboard has **no auto-refresh**; a person has to reload or click to get new data. So any API traffic that keeps arriving on a perfect schedule, without the page being loaded, isn't a person.

### How I searched
Instead of scrolling 2,000 lines by eye, I wrote a short script ([find_suspicious_requests.py](find_suspicious_requests.py)) that, for each IP, measures the gaps between API requests and counts how often the most common gap repeats. People click at irregular times, so their gaps rarely repeat more than two or three times. A timer repeats every time.

```
IP              Requests   Top gap Repeats API 401s  User ID
192.168.0.101        138     3600s      28       68  mdB7yD2dp1BFZPontHBQ1Z  <-- SUSPICIOUS
192.168.0.82          42       57s       3        0  dUU1wKpH4atg3s2Qt2fHiP
192.168.0.79          25       48s       3        0  fWPTR1mentky5va4gVrHdo
192.168.0.127         25       39s       3        0  7APyke68cLKDTTgbST6dgp
192.168.0.94          35       25s       2        0  qCawrWS8RYWxfuo9paJuVc
```

One IP stood far apart from everyone else.

### The finding
**Suspicious user ID: `mdB7yD2dp1BFZPontHBQ1Z` (IP `192.168.0.101`)**

![Timeline of API requests from the suspicious user](api-request-timeline.png)

What the timeline shows:

1. **It starts like a normal visit.** On June 25 at 16:14 the user logs in, loads the page, and clicks through a few machines by hand (the scattered dots near minute 15).
2. **Then the rhythm turns mechanical.** From 17:00:48 on, the account requests the status of **all four factories in the same second, every hour, at exactly :00:48**, 28 identical one-hour gaps in a row, with no page load in between. No person can do that, and the dashboard has no feature that does it.
3. **The script didn't notice its login had expired.** Sessions end when the date changes. From midnight on June 26, every hourly request came back **401 Unauthorized**, and the script kept firing anyway: 17 hourly runs in a row, 68 rejected requests. A person would have seen the login screen and stopped.
4. **Someone logged back in to keep it running.** At 16:04 on June 26 the account logged in again, but this time the page load triggered **no** status requests of its own. Then the hourly polling succeeded again from 17:00:48. The login looks like it was done only to refresh the session for the script.
5. **Even the logins look scripted.** Both logins ran on an identical clock: page at :00, login form at :01–:02, password submitted at :54, dashboard files at :54–:56. Matching a human's typing time to the second on two different days is very unlikely.

A short, trimmed excerpt of the hourly polling:

```
2021-06-25T18:00:48.000Z GET "/api/factory/machine/status?factory=meiyo&machine=*"    200
2021-06-25T18:00:48.000Z GET "/api/factory/machine/status?factory=seiko&machine=*"    200
2021-06-25T18:00:48.000Z GET "/api/factory/machine/status?factory=shenzhen&machine=*" 200
2021-06-25T18:00:48.000Z GET "/api/factory/machine/status?factory=berlin&machine=*"   200
...
2021-06-26T00:00:48.000Z GET "/api/factory/machine/status?factory=meiyo&machine=*"    401
```

**My conclusion:** an automated process, running under account `mdB7yD2dp1BFZPontHBQ1Z` from inside Daikibo's network, was collecting the status of every machine in every factory once an hour. That is the same kind of production information that ended up in the press. Next steps I'd recommend to the client: disable the account and reset its credentials, image and investigate the device at `192.168.0.101`, check VPN logs for who was connected from that address, and find out whether the account's owner knows about the activity. Longer term, the API should rate-limit and alert on fixed-interval requests.

## Why This Matters for an Analyst
Most real intrusions don't announce themselves. They hide inside normal-looking traffic from valid accounts. The skill here is knowing what normal looks like (login, page, data, irregular human timing) and then hunting for the thing that breaks the pattern: a perfect interval, requests without page loads, or activity that keeps going after the session dies. It's the same beaconing logic analysts use to spot malware calling home to a command-and-control server, applied to an internal web app.

## Files in This Folder
| File | What it is |
|---|---|
| [find_suspicious_requests.py](find_suspicious_requests.py) | My script that ranks each IP by how regular its API requests are |
| [make_timeline_chart.py](make_timeline_chart.py) | Script that draws the timeline chart from the log |
| [api-request-timeline.png](api-request-timeline.png) | Timeline of every API request from the suspicious user |

**Source materials:** Forage's scenario, the `web_activity.log` file and the log-reading guide belong to Forage and Deloitte, so I summarized and briefly excerpted them here rather than republishing them.
