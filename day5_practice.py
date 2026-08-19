#Day 5 — File reading, counters, string matching

total_count = 0
warning_count = 0
error_count = 0
info_count = 0

with open("/Users/mac/python-practice/sample.log", "r") as f:
    for number, line in enumerate(f, start=1):
        print(f"Line {number}: {line.strip()}")
        total_count += 1
        if "ERROR" in line:
            error_count += 1
        if "WARNING" in line:
            warning_count += 1
        if "INFO" in line:
            info_count += 1
print(f"Total Counts    : {total_count}")
print(f"Warning Counts  : {warning_count}")    
print(f"Error Counts    : {error_count}")    
print(f"Info Counts     : {info_count}")    

if error_count > 0:
    print(f"ACTION REQUIRED: errors detected")
