"""Flag automated API polling in the Daikibo dashboard web_activity.log.

The dashboard has no auto-refresh, so a person only hits the status API when
they click or reload. A script, though, tends to fire on a fixed timer. This
tool measures the gap between each IP's API requests and flags any IP whose
most common gap repeats far more often than a person's would.

Usage:
    python3 find_suspicious_requests.py web_activity.log
"""

import re
import sys
from collections import Counter
from datetime import datetime

IP_LINE = re.compile(r"^(\d+\.\d+\.\d+\.\d+):")
REQUEST_LINE = re.compile(
    r'\s+(\S+Z)\s+(GET|POST)\s+"([^"]*)"'
    r'(?:\s+\{authorizedUserId: "([^"]+)"\})?\s+(\d{3})'
)
MIN_REPEATS = 5  # same gap seen this many times = machine-like rhythm


def parse(path):
    """Return {ip: [(time, method, path, user_id, status), ...]}."""
    blocks, ip = {}, None
    with open(path) as f:
        for line in f:
            m = IP_LINE.match(line)
            if m:
                ip = m.group(1)
                blocks[ip] = []
                continue
            m = REQUEST_LINE.match(line)
            if m and ip:
                when = datetime.strptime(m.group(1), "%Y-%m-%dT%H:%M:%S.%fZ")
                blocks[ip].append((when, m.group(2), m.group(3), m.group(4), m.group(5)))
    return blocks


def score(requests):
    """Most common gap (seconds) between distinct API request times, and its count."""
    times = sorted({r[0] for r in requests if r[2].startswith("/api/")})
    gaps = Counter((b - a).total_seconds() for a, b in zip(times, times[1:]))
    return gaps.most_common(1)[0] if gaps else (None, 0)


def main(path):
    blocks = parse(path)
    results = []
    for ip, reqs in blocks.items():
        gap, repeats = score(reqs)
        users = sorted({r[3] for r in reqs if r[3]})
        unauthorized_api = sum(1 for r in reqs if r[2].startswith("/api/") and r[4] == "401")
        results.append((repeats, ip, gap, len(reqs), users, unauthorized_api))
    results.sort(reverse=True)

    print(f"Parsed {len(blocks)} IP blocks, {sum(len(v) for v in blocks.values())} requests\n")
    print(f"{'IP':<15} {'Requests':>8} {'Top gap':>9} {'Repeats':>7} {'API 401s':>8}  User ID")
    for repeats, ip, gap, total, users, unauth in results[:5]:
        gap_txt = f"{gap:.0f}s" if gap is not None else "-"
        flag = "  <-- SUSPICIOUS" if repeats >= MIN_REPEATS else ""
        print(f"{ip:<15} {total:>8} {gap_txt:>9} {repeats:>7} {unauth:>8}  {', '.join(users)}{flag}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
