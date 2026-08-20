# Day 2 — Conditionals (if/elif/else)

disk_usage = 90

if disk_usage>80:
    print(f"CRITICAL: disk usage is {disk_usage}%")
elif disk_usage>70:
    print(f"WARNING: disk usage is {disk_usage}%")
else:
    print(f"NORMAL: disk usage is {disk_usage}%")
    