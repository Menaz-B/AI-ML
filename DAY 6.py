# Day 6: Tracing loops by hand

# ---------------------------------------------
# 1. Running total
# ---------------------------------------------
scores = [10, 20, 5, 15]    # list of numbers to add
total = 0                   # start the total at zero

for score in scores:        # take one score at a time
    total = total + score   # add it to the total so far
    print("score:", score, "total:", total)   # show each step

print("Final total:", total)   # 50

# ---------------------------------------------
# 2. Largest number without max()
# ---------------------------------------------
numbers = [12, 45, 7, 89, 23]
largest = numbers[0]        # assume the first number is the largest

for n in numbers:           # check every number
    if n > largest:         # found a bigger one?
        largest = n         # remember it

print("Largest:", largest)  # 89

# ---------------------------------------------
# 3. Off-by-one error: report misses the last record
# ---------------------------------------------
# An off-by-one error means a loop runs one time
# too many or one time too few.
records = ["A", "B", "C", "D"]

print("Buggy report:")
for i in range(len(records) - 1):   # BUG: range(3) gives 0, 1, 2
    print(records[i])               # prints A B C, misses D

print("Fixed report:")
for i in range(len(records)):       # FIX: range(4) gives 0, 1, 2, 3
    print(records[i])               # prints A B C D

print("Simpler report:")
for record in records:              # no index, so no boundary mistake
    print(record)