# List
# servers = ["web-01", "web-02", "web-03", "web-04", "web-05"]

# print(f"Total servers: {len(servers)}")

# print(servers[0])
# print(servers[-1])
# servers.append("web-06")
# print(f"Total servers: {len(servers)}")


# Loop 
# servers = ["web-01", "web-02", "web-03", "web-04", "web-05"]

# for server in servers:
#     print(f"Server: {server}")

# Combining loop and conditional
cpu_usages = [55, 96, 77, 89, 43]

for cpu in cpu_usages:
    if cpu > 80:
        print(f"CRITICAL: {cpu}")
    elif cpu > 60:
        print(f"WARNING: {cpu}")
    else:
        print(f"OK: {cpu}")
