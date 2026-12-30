# Day 8: Functions and return


# 1) Add 18% tax to an amount
def add_tax(amount):
    return amount + amount * 0.18


# 2) Check that a score is between 0 and 100
def is_valid_score(x):
    return 0 <= x <= 100


# Test question: a function without return gives back None
def say_hello():
    print("Hello")


# Real IT problem: keep repeated cleaning code in one function
def clean_name(name):
    return name.strip().title()


# Practice 1: is the number even?
def is_even(n):
    return n % 2 == 0


# Practice 2: largest of three numbers, without max()
def largest(a, b, c):
    biggest = a
    if b > biggest:
        biggest = b
    if c > biggest:
        biggest = c
    return biggest


# Practice 3: count valid scores that are 50 or more
def count_passes(scores):
    count = 0
    for score in scores:
        if is_valid_score(score) and score >= 50:
            count = count + 1
    return count


print(add_tax(100))                          # 118.0
print(is_valid_score(75))                    # True
print(is_valid_score(101))                   # False

result = say_hello()                         # Hello
print(result)                                # None

print(clean_name("  asha RAO "))             # Asha Rao

print(is_even(4))                            # True
print(is_even(7))                            # False
print(largest(3, 9, 5))                      # 9
print(count_passes([80, 45, 50, 120, -10]))  # 2