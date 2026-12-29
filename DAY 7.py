# Day 7: Review of Days 1-6

# ---------- Practice 1a: Redo Day 3 (types and casting) ----------
print("--- Day 3 ---")
a = "10"
b = "20"
print("As text:", a + b)                   # joins the strings: 1020
print("As integers:", int(a) + int(b))     # adds the numbers: 30

price = float("3.5")
print("Doubled:", price * 2)               # 7.0

# ---------- Practice 1b: Redo Day 5 (loops) ----------
print("--- Day 5 ---")
scores = [35, 50, 72, 49, 90]
passed = 0
for score in scores:
    if score >= 50:
        passed += 1
print("Scores of 50 or more:", passed)     # 3

total = 0
while True:
    number = int(input("Enter a whole number (0 to stop): "))
    if number == 0:
        break
    total += number
print("Sum:", total)

# ---------- Practice 2: My bug note ----------
# These are common mistakes. Replace them with your own.
# 1. "5" + 5 raises TypeError. Fix: int("5") + 5
# 2. input() returns text. Fix: wrap it in int() or float()
# 3. range(2, 6) gives 2, 3, 4, 5 (4 times). The end is not included.
# 4. A while loop never stops if nothing inside it can end it.
# 5. Setting a counter to 0 inside the loop resets it every time.

# ---------- Test question: count even numbers ----------
print("--- Test ---")
numbers = [4, 7, 10, 13, 22, 0, -6, 5]
even_count = 0
for n in numbers:
    if n % 2 == 0:                         # no remainder means even
        even_count += 1
print("Even numbers:", even_count)         # 5 (4, 10, 22, 0, -6)

# ---------- Real IT problem: bug log ----------
print("--- Bug log ---")
bug_log = [
    ["TypeError: str + int", "Text was not converted", "Use int() before adding"],
    ["Last record missing", "range() stopped early", "Check the loop end"],
]
search = input("Search the bug log (e.g. TypeError): ").lower()
found = False
for bug in bug_log:
    if search in bug[0].lower():
        print("Error:", bug[0])
        print("Cause:", bug[1])
        print("Fix:  ", bug[2])
        found = True
if not found:
    print("Not found. Add it to the log once you fix it.")