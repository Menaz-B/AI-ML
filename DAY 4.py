# Day 4: Conditions - all of today's topics in one file
# Run it:  python day04_conditions.py

print("--- 1. Comparisons give True or False ---")
a = 10
b = 3
print("a == b:", a == b)
print("a != b:", a != b)
print("a > b:", a > b)
print("a < b:", a < b)
print("a >= 10:", a >= 10)
print("b <= 2:", b <= 2)
print("'err' in 'error':", "err" in "error")

print("\n--- 2. if ---")
battery = 15
if battery < 20:
    print("Low battery")

print("\n--- 3. if / else ---")
number = 7
if number % 2 == 0:          # % gives the remainder
    print(number, "is even")
else:
    print(number, "is odd")

print("\n--- 4. if / elif / else (first true branch wins) ---")
temperature = 31
if temperature >= 40:
    print("Very hot")
elif temperature >= 30:
    print("Hot")
elif temperature >= 20:
    print("Pleasant")
else:
    print("Cool")

print("\n--- 5. Separate ifs are each checked ---")
x = 10
if x > 5:
    print("over 5")
if x > 8:
    print("over 8")

print("\n--- 6. and, or, not ---")
age = 22
has_id = True
day = "Sun"
is_logged_in = False

if age >= 18 and has_id:
    print("Entry allowed")
if day == "Sat" or day == "Sun":
    print("Weekend")
if not is_logged_in:
    print("Please log in")

role = "owner"
is_active = True
if (role == "admin" or role == "owner") and is_active:   # brackets matter
    print("Access allowed")

print("\n--- 7. Chained comparison ---")
marks = 88
if 0 <= marks <= 100:
    print("Valid marks")

print("\n--- 8. Truthiness ---")
name = ""
items = 0
text = "False"
if not name:
    print("Name is empty")
if not items:
    print("Zero counts as false")
if text:
    print("A non-empty string is true, even 'False'")

print("\n--- 9. Nested if ---")
logged_in = True
is_admin = False
if logged_in:
    if is_admin:
        print("Admin page")
    else:
        print("User page")
else:
    print("Please log in")

print("\n--- 10. Common mistake, fixed ---")
color = "red"
# Wrong: if color == "blue" or "green":   (always true)
if color == "blue" or color == "green":
    print("Cool colour")
else:
    print("Not a cool colour")

print("\n--- 11. Clean text before comparing ---")
answer = "  YES "
if answer.strip().lower() == "yes":
    print("Confirmed")

print("\n--- 12. Largest of three without max() ---")
p, q, r = 14, 42, 9
if p >= q and p >= r:
    largest = p
elif q >= r:
    largest = q
else:
    largest = r
print("Largest:", largest)

print("\n--- 13. Leap year ---")
year = 2100
if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
    print(year, "is a leap year")
else:
    print(year, "is not a leap year")

print("\n--- 14. Practice 1: pass or fail ---")
score = int(input("Score: "))
if score < 0 or score > 100:
    print("Invalid score")
elif score >= 50:
    print("Pass")
else:
    print("Fail")

print("\n--- 15. Practice 2: HTTP status ---")
code = int(input("HTTP code: "))
if 200 <= code <= 299:
    print("Success")
elif 400 <= code <= 499:
    print("Client error")
elif 500 <= code <= 599:
    print("Server error")
else:
    print("Other")

print("\n--- 16. Real IT problem: ticket routing ---")
title = input("Ticket title: ").lower()
users = int(input("Users affected: "))
if "outage" in title or "security" in title or users >= 100:
    priority = "P1"
    team = "on-call engineer"
elif "error" in title or users >= 10:
    priority = "P2"
    team = "support engineers"
else:
    priority = "P3"
    team = "helpdesk queue"
print(priority, "->", team)