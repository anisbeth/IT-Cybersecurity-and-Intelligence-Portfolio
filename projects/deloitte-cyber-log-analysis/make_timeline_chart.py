"""Draw the API request timeline for the suspicious user (192.168.0.101).

Usage:
    python3 make_timeline_chart.py web_activity.log api-request-timeline.png
"""

import re, sys
from datetime import datetime
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

LOG, OUT = sys.argv[1], sys.argv[2]
TARGET = "192.168.0.101"
rows, cur = [], None
for line in open(LOG):
    m = re.match(r'^(\d+\.\d+\.\d+\.\d+):', line)
    if m: cur = m.group(1); continue
    if cur != TARGET: continue
    m = re.match(r'\s+(\S+Z)\s+(GET|POST)\s+"([^"]*)".*?(\d{3}) \(', line)
    if m: rows.append((datetime.strptime(m.group(1), '%Y-%m-%dT%H:%M:%S.%fZ'), m.group(2), m.group(3), m.group(4)))

api = {}
for t, meth, path, st in rows:
    if path.startswith('/api/'):
        api.setdefault((t, st), 0); api[(t, st)] += 1
logins = [t for t, meth, path, st in rows if meth == 'POST' and path == '/login']

BLUE, ORANGE = "#257de0", "#f47230"
TXT, TXT2, GRID, SURF = "#191919", "#666666", "#e6e6e6", "#ffffff"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10})
fig, ax = plt.subplots(figsize=(11, 4.6), dpi=150)
fig.patch.set_facecolor(SURF); ax.set_facecolor(SURF)

def minute(t): return t.minute + t.second / 60
for st, color, label in [("200", BLUE, "Accepted (200)"), ("401", ORANGE, "Rejected, session expired (401)")]:
    pts = [(t, minute(t)) for (t, s) in api if s == st]
    ax.scatter([p[0] for p in pts], [p[1] for p in pts], s=46, color=color, edgecolor=SURF, linewidth=1.5, zorder=3, label=label)

exp_start = datetime(2021, 6, 26, 0, 0); exp_end = logins[1]
ax.axvspan(exp_start, exp_end, color="#f3f3f3", zorder=0)
ax.text(exp_start + (exp_end - exp_start) / 2, 27, "New day: login expired at midnight,\nbut the script kept polling every hour",
        ha="center", va="center", color=TXT2, fontsize=9)
for t in logins:
    ax.axvline(t, color=TXT2, linestyle=(0, (3, 3)), linewidth=1, zorder=1)
    ax.text(t, 57, " Login " + t.strftime("%H:%M:%S"), color=TXT2, fontsize=8.5, va="top", ha="left")

ax.annotate("Manual clicks after login", xy=(datetime(2021, 6, 25, 16, 17), 16.5), xytext=(datetime(2021, 6, 25, 18, 30), 42),
            color=TXT, fontsize=9, arrowprops=dict(arrowstyle="-", color=TXT2, lw=0.8))
ax.annotate("Automated: every hour at :00:48, all 4 factories in the same second",
            xy=(datetime(2021, 6, 25, 19, 0, 48), 0.8), xytext=(datetime(2021, 6, 25, 18, 20), 8),
            color=TXT, fontsize=9, ha="left", arrowprops=dict(arrowstyle="-", color=TXT2, lw=0.8))

ax.set_ylim(-2, 60); ax.set_yticks([0, 15, 30, 45, 60])
ax.set_ylabel("Minutes past the hour", color=TXT2)
ax.xaxis.set_major_locator(mdates.HourLocator(byhour=[0, 6, 12, 18]))
ax.xaxis.set_major_formatter(mdates.DateFormatter("%b %d\n%H:%M"))
ax.set_xlabel("Request time (UTC)", color=TXT2)
ax.grid(axis="y", color=GRID, linewidth=0.8); ax.set_axisbelow(True)
for s in ["top", "right", "left"]: ax.spines[s].set_visible(False)
ax.spines["bottom"].set_color("#bbbbbb")
ax.tick_params(colors=TXT2, length=0)
ax.legend(loc="upper right", bbox_to_anchor=(1, 1.13), ncol=2, frameon=False, fontsize=9)
fig.suptitle("API requests from user mdB7yD2dp1BFZPontHBQ1Z (192.168.0.101)", x=0.07, ha="left", fontsize=12, color=TXT, weight="bold")
fig.tight_layout()
fig.savefig(OUT, facecolor=SURF)
print("saved", OUT, len(api), "dots", logins)
