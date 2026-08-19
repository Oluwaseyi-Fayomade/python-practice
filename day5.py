#Read Files
total_lines = 0
error_count = 0
warning_count = 0
with open("/Users/mac/python-practice/sample.log", "r") as f:
    for number, line in enumerate(f, start=1):
        print(f"Line {number}: {line.strip()}")
        total_lines += 1
        if "ERROR" in line:
            error_count += 1
        if "WARNING" in line:
            warning_count += 1

print(f"Total Lines    : {total_lines}")  
print(f"Total Errors   : {error_count}")
print(f"Total Warnings : {warning_count}")
