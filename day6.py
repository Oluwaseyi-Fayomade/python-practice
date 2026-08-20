# # Dictionary
# server = {
#     "name": "web-01",
#     "cpu": 45.2,
#     "memory": 78.1,
#     "status": "running"
# }

# server["disk"] = 80

# for key, value in server.items():
#     print(f"{key} : {value}")
    
# if server["cpu"] > 80:
#     server["status"] = "critical"
# else:
#     server["status"] = "healthy"

# print(f"Status: {server['status']}")

# List of Dictionary
servers = [
    {"name": "web-01", "cpu": 45.2, "status": "running"},
    {"name": "web-02", "cpu": 91.0, "status": "running"},
    {"name": "db-01",  "cpu": 23.5, "status": "running"}
]

for server in servers:

    if server["cpu"] > 80:
        server["status"] = "CRITICAL"
    elif server["cpu"] > 70:
        server["status"] = "WARNING"
    else:
        server["status"] = "HEALTHY"

    print(f"Server: {server['name']} | CPU: {server['cpu']}% | Status: {server['status']}")
    