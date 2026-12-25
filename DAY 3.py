# Day 3: Data Types and Type Casting

# --- Practice Task 1 ---
# Add "10" and "20" as text, then convert them to integers and add them.
a = "10"
b = "20"
print("Task 1 (as text):", a + b)
print("Task 1 (as integers):", int(a) + int(b))


# --- Practice Task 2 ---
# Convert "3.5" to a float and double it.
num_str = "3.5"
doubled = float(num_str) * 2
print("Task 2 (doubled float):", doubled)

# --- Test Question ---
# What does "5" + 5 do in Python?
#print("5" + 5)

# Answer: It raises a TypeError because Python cannot concatenate a str and an int.
#print("Test fix:", int("5") + 5)

# --- Real IT Problem ---

# Totals from a CSV look wrong: convert text fields to numbers before adding.

csv_amounts = ["150.50", "200.00", "49.50"]
wrong_total = csv_amounts[0] + csv_amounts[1] + csv_amounts[2]
correct_total = float(csv_amounts[0]) + float(csv_amounts[1]) + float(csv_amounts[2])

print("Wrong CSV total (text):", wrong_total)     # Output: 150.50200.0049.50
print("Correct CSV total (float):", correct_total) # Output: 400.0

