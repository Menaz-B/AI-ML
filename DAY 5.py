# Day 5: for and while loops

# 1) Count scores of 50 or more
scores = [72, 45, 50, 38, 91]
passed = 0
for score in scores:
    if score >= 50:
        passed += 1
print("Scores of 50 or more:", passed)

# 2) Sum numbers until the user types 0
total = 0
number = int(input("Enter a number (0 to stop): "))
while number != 0:
    total += number
    number = int(input("Enter a number (0 to stop): "))
print("Total:", total)

# Test question: how many times does range(2, 6) run?
for i in range(2, 6):
    print(i, end=" ")   # 2 3 4 5 -> 4 times
print()

# Real IT problem: count errors in server logs to spot a failing service
logs = [
    "INFO auth login ok",
    "ERROR payment timeout",
    "INFO search query ok",
    "ERROR payment card service unreachable",
    "ERROR auth invalid token",
    "ERROR payment timeout",
]
services = ["auth", "payment", "search"]

for service in services:
    errors = 0
    for line in logs:
        parts = line.split()
        if parts[0] == "ERROR" and parts[1] == service:
            errors += 1
    print(service, "errors:", errors)