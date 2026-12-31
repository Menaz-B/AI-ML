# Day 9: Parameters and scope

# --- Warm-up: predict the output ---
count = 5

def change():
    count = 100          # new local variable
    print(count)

x = change()             # prints 100
print(count)             # prints 5 (global unchanged)
print(x)                 # prints None (no return)


# --- Task 1: default tax rate ---
def add_tax(amount, rate=0.18):
    return amount + amount * rate

print(add_tax(100))              # 118.0
print(add_tax(100, 0.05))        # 105.0
print(add_tax(100, rate=0.12))   # 112.0


# --- Task 2: local scope ---
def make_message():
    message = "I am local"
    return message

make_message()
# print(message)         # uncomment to see NameError
result = make_message()
print(result)


# --- Task 3: fraud threshold ---
def is_fraud(score, threshold=0.5):
    # 0.5 is only a starting point; tune it using real data.
    # A score equal to the threshold counts as fraud.
    if score < 0 or score > 1:
        return None
    if threshold < 0 or threshold > 1:
        return None
    return score >= threshold

for score in [0.2, 0.5, 0.9, 1.5]:
    print(score, is_fraud(score), is_fraud(score, threshold=0.8))


# --- Practice 1: power without ** ---
def power(base, exponent=2):
    result = 1
    for _ in range(exponent):
        result = result * base
    return result

print(power(5))        # 25
print(power(2, 3))     # 8
print(power(7, 0))     # 1


# --- Practice 2: count scores at or above cutoff ---
def count_above(scores, cutoff=50):
    total = 0
    for score in scores:
        if score >= cutoff:
            total += 1
    return total

print(count_above([30, 50, 75, 49]))              # 2
print(count_above([30, 50, 75, 49], cutoff=70))   # 1