# Incident Report
import socket
from datetime import datetime

# Defining basic function
def get_metrics():
    return {
        "hostname": socket.gethostname(),
        "cpu": 91.0,
        "memory": 74.0,
        "disk": 45.0

    }

# Function checking the metrics of a system
def analyse_metrics(metrics):

    issues = []
    if metrics["cpu"] > 80:
        issues.append(f"CPU is CRITICAL at {metrics['cpu']}%")
    if metrics["memory"] > 85:
        issues.append(f"Memory is CRITICAL at {metrics['memory']}%")
    if metrics["disk"] > 90:
        issues.append(f"Disk is CRITICAL at {metrics['disk']}%")
    return issues

# Defining a new function for reading file and printing errors
def read_log(filepath):

    #Read Files
    total_lines = 0
    error_count = 0
    warning_count = 0
    info_count = 0
    with open(filepath, "r") as f:
        for line in f:
            total_lines += 1
            if "ERROR" in line:
                error_count += 1
            if "WARNING" in line:
                warning_count += 1
            if "INFO" in line:
                info_count += 1

    return {
        "Total Lines": total_lines, 
        "Total Errors": error_count,
        "Total Warnings": warning_count,
        "Info": info_count
    }


# Call all three functions
metrics = get_metrics()
issues = analyse_metrics(metrics)
log_summary = read_log("/Users/mac/python-practice/sample.log")
timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

print("========================================")
print("         INCIDENT REPORTER")
print("========================================")
print(f"Hostname   : {metrics['hostname']}")
print(f"Timestamp  : {timestamp}")
print("----------------------------------------")
print("METRICS:")
print(f"CPU        : {metrics['cpu']}%")
print(f"Memory     : {metrics['memory']}%")
print(f"Disk       : {metrics['disk']}%")
print("----------------------------------------")
print(f"ISSUES FOUND: {len(issues)}")
for issue in issues:
    print(f"- {issue}")
print("----------------------------------------")
print("LOG SUMMARY:")
print(f"Total lines   : {log_summary['Total Lines']}")
print(f"ERROR count   : {log_summary['Total Errors']}")
print(f"WARNING count : {log_summary['Total Warnings']}")
print(f"INFO count    : {log_summary['Info']}")
print("----------------------------------------")
if len(issues) > 0 or log_summary['Total Errors'] > 0:
    print("STATUS: ACTION REQUIRED")
else:
    print("STATUS: ALL CLEAR")
print("========================================")
