# Day 3 — Lists, loops

memory_usage = [85, 93, 54, 75, 65, 100]

for memory in memory_usage:
    if memory > 85:
        print(f"CRITICAL: {memory}")
    elif memory > 65:
        print(f"WARNING: {memory}")
    else:
        print(f"OK: {memory}")

print(f"Total count of item in the list is {len(memory_usage)}")
