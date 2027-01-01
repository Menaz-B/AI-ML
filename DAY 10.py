# day10.py

def reverse_list(items):
    result = []
    for i in range(len(items) - 1, -1, -1):   # last index down to 0
        result.append(items[i])
    return result


def is_palindrome(word):
    word = word.lower()
    left = 0
    right = len(word) - 1
    while left < right:
        if word[left] != word[right]:
            return False
        left += 1
        right -= 1
    return True          # an empty string also counts as a palindrome


def count_vowels(sentence):
    count = 0
    for char in sentence.lower():
        if char in "aeiou":
            count += 1
    return count


def second_largest(numbers):
    largest = None
    second = None
    for n in numbers:
        if largest is None or n > largest:
            second = largest
            largest = n
        elif n != largest and (second is None or n > second):
            second = n
    return second        # None if there are fewer than 2 different numbers


# Assumed rule: a "bad user" has more than 5 failed logins today
def find_bad_users(failed_logins, limit=5):
    bad = []
    for user, count in failed_logins.items():
        if count > limit:
            bad.append(user)
    return bad


if __name__ == "__main__":
    print(reverse_list([1, 2, 3]))            # [3, 2, 1]
    print(reverse_list([]))                   # []
    print(is_palindrome("Madam"))             # True
    print(is_palindrome("python"))            # False
    print(count_vowels("Hello World"))        # 3
    print(second_largest([4, 9, 9, 2]))       # 4
    print(second_largest([5]))                # None
    print(find_bad_users({"asha": 2, "ravi": 8}))  # ['ravi']