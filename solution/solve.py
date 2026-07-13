import os
import json
import re
from collections import Counter

paths, ips, total = Counter(), set(), 0

# Determine log path dynamically to support both local execution and the Docker environment
log_path = "/app/access.log"
if not os.path.exists(log_path):
    # Fallback to local files if /app/access.log is not present
    for fallback in ["environment/access.log", "access.log", "../environment/access.log"]:
        if os.path.exists(fallback):
            log_path = fallback
            break

with open(log_path) as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        total += 1
        ips.add(line.split()[0])
        m = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
        if m:
            paths[m.group(1)] += 1

# Output report JSON. Write both to `/app/report.json` and a local fallback if /app does not exist or isn't writable.
outputs = ["/app/report.json", "/app/out.json"]
written_any = False
for out_path in outputs:
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w") as out:
            json.dump(
                {
                    "total_requests": total,
                    "unique_ips": len(ips),
                    "top_path": paths.most_common(1)[0][0],
                },
                out,
            )
        print(f"wrote {out_path}")
        written_any = True
    except Exception:
        pass

if not written_any:
    # Write to local directory as final fallback
    for local_out in ["report.json", "out.json"]:
        with open(local_out, "w") as out:
            json.dump(
                {
                    "total_requests": total,
                    "unique_ips": len(ips),
                    "top_path": paths.most_common(1)[0][0],
                },
                out,
            )
        print(f"wrote local {local_out}")
