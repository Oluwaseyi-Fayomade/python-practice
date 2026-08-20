# Day 6
servers = [
    {"name": "web-01", "memory": 45.2, "disk": 95, "status": "healthy"},
    {"name": "web-02", "memory": 55.2, "disk": 75, "status": "healthy"},
    {"name": "db-01",  "memory": 85.2, "disk": 55, "status": "healthy"},
    {"name": "db-02",  "memory": 75.2, "disk": 85, "status": "healthy"}
]


for server in servers:
    # Memory check
    if server["memory"] > 85:
        memory_status = "CRITICAL"
    elif server["memory"] > 65:
        memory_status = "WARNING"
    else:
        memory_status = "OK"

    # Disk check
    if server["disk"] > 90:
        disk_status = "CRITICAL"
    elif server["disk"] > 70:
        disk_status = "WARNING"
    else:
        disk_status = "OK"

    print(f"Server: {server['name']} | Memory: {memory_status} | Disk: {disk_status}")
