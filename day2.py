# Day 2 — Conditionals (if/elif/else)

cpu = 40

if cpu > 80:
    print(f"CRITICAL: CPU at {cpu}%")
elif cpu > 60:
    print(f"WARNING: CPU at {cpu}%")
else:
    print(f"OK: CPU at {cpu}%")
