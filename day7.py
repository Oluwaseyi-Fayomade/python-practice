# Day 7
def check_server(server):

    #CPU STATUS
    if server["cpu"] > 80:
        cpu_status = "CRITICAL"
    elif server["cpu"] > 70:
        cpu_status = "WARNING"
    else:
        cpu_status = "OK"

    #MEMORY STATUS
    if server["memory"] > 85:
        memory_status = "CRITICAL"
    elif server["memory"] > 65:
        memory_status = "WARNING"
    else:
        memory_status = "OK"

    return {"cpu_status": cpu_status, "memory_status": memory_status}

# LIST — defined after the function, completely separate
servers = [
    {"name" : "web-01", "cpu" : 76.6, "memory" : 90},
    {"name" : "web-02", "cpu" : 86.6, "memory" : 70},
    {"name" : "web-03", "cpu" : 66.6, "memory" : 60}
]
print(f"=== SERVER REPORT ===")

# LOOP - uses the function on each item in the list
for server in servers:
    result = check_server(server)
    
    print(f"Server: {server['name']} | CPU: {result['cpu_status']} | Memory: {result['memory_status']}")

#Read Files
total_lines = 0
error_count = 0
warning_count = 0
with open("/Users/mac/python-practice/sample.log", "r") as f:
        for number, line in enumerate(f, start=1):
            total_lines += 1
            if "ERROR" in line:
                error_count += 1
            if "WARNING" in line:
                warning_count += 1

print(f"=== LOG REPORT ===")
print(f"Total Lines    : {total_lines}")  
print(f"Total Errors   : {error_count}")
print(f"Total Warnings : {warning_count}")
