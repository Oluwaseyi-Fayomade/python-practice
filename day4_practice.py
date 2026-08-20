# Day 4 — Functions

# check_disk(disk) — prints CRITICAL (above 90), WARNING (above 70), OK (everything else)
def check_disk(disk):

    if disk > 90:
        print(f"CRITICAL: {disk}%")
    elif disk > 70:
        print(f"WARNING: {disk}%")
    else:
        print(f"OK: {disk}%")


check_disk(95)
check_disk(75)
check_disk(50)

# get_severity(value) — returns "critical" if above 90, "warning" if above 70, "normal" otherwise


def get_severity(value):

    if value > 90:
        return "CRITICAL"
    elif value > 70:
        return "WARNING"
    else:
        return "NORMAL"


result = get_severity(80)
print(f"STATUS: {result}")

result = get_severity(60)
print(f"STATUS: {result}")

result = get_severity(100)
print(f"STATUS: {result}")
