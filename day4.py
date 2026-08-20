# A function is a named, reusable block of code
# def - starts a function definition
# greet - the name choose
# () - where inputs go
# : - it helps set the indetation
# greet() - calls(runs) the function
# def greet():
#     print("Hello, Oluwaseyi")

# greet()

# #Function with parameters
# def greet(name):
#     print(f"Hello, {name}")

# greet("Oluwaseyi")
# greet("Willie")

# #Function that return values
# def add(a, b):
#     return a + b

# result = add(3, 5)
# print(result)

def check_cpu(cpu):

    if cpu > 80:
        print(f"CRITICAL: {cpu}")
    elif cpu > 60:
        print(f"WARNING: {cpu}")
    else:
        print(f"OK: {cpu}")


check_cpu(90)
check_cpu(70)
check_cpu(50)


def check_memory(memory):

    if memory > 80:
        print(f"CRITICAL: {memory}")
    elif memory > 60:
        print(f"WARNING: {memory}")
    else:
        print(f"OK: {memory}")


check_memory(90)
check_memory(70)
check_memory(50)


def get_status(value, threshold):

    if value > threshold:
        return "High"
    else:
        return "Normal"


result = get_status(90, 80)
print(f"STATUS: {result}")
