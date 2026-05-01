# ============================================================
# 04 – Methods
# ============================================================

import math


# ------------------------------------------------------------
# 1. Smallest of Three Numbers
# ------------------------------------------------------------
def smallest(a, b, c):
    return min(a, b, c)

def ex_smallest():
    a, b, c = int(input()), int(input()), int(input())
    print(smallest(a, b, c))


# ------------------------------------------------------------
# 2. Vowels Count
# ------------------------------------------------------------
def count_vowels(s):
    return sum(1 for c in s.lower() if c in "aeiou")

def ex_vowels():
    print(count_vowels(input()))


# ------------------------------------------------------------
# 3. Characters in Range
# ------------------------------------------------------------
def chars_in_range(a, b):
    lo, hi = min(ord(a), ord(b)), max(ord(a), ord(b))
    return " ".join(chr(i) for i in range(lo + 1, hi))

def ex_chars_range():
    print(chars_in_range(input(), input()))


# ------------------------------------------------------------
# 4. Password Validator
# ------------------------------------------------------------
def is_valid_length(pwd):    return 6 <= len(pwd) <= 10
def is_valid_chars(pwd):     return all(c.isalnum() for c in pwd)
def has_enough_digits(pwd):  return sum(c.isdigit() for c in pwd) >= 2

def validate_password(pwd):
    valid = True
    if not is_valid_length(pwd):
        print("Password must be between 6 and 10 characters")
        valid = False
    if not is_valid_chars(pwd):
        print("Password must consist only of letters and digits")
        valid = False
    if not has_enough_digits(pwd):
        print("Password must have at least 2 digits")
        valid = False
    if valid:
        print("Password is valid")

def ex_password():
    validate_password(input())


# ------------------------------------------------------------
# 5. Add and Subtract
# ------------------------------------------------------------
def add(a, b):          return a + b
def subtract(total, c): return total - c

def ex_add_subtract():
    a, b, c = int(input()), int(input()), int(input())
    print(subtract(add(a, b), c))


# ------------------------------------------------------------
# 6. Middle Characters
# ------------------------------------------------------------
def middle_chars(s):
    mid = len(s) // 2
    return s[mid] if len(s) % 2 else s[mid - 1: mid + 1]

def ex_middle():
    print(middle_chars(input()))


# ------------------------------------------------------------
# 7. NxN Matrix
# ------------------------------------------------------------
def nxn_matrix(n):
    for _ in range(n):
        print(" ".join([str(n)] * n))

def ex_matrix():
    nxn_matrix(int(input()))


# ------------------------------------------------------------
# 8. Factorial Division
# ------------------------------------------------------------
def ex_factorial_division():
    a, b = int(input()), int(input())
    print(f"{math.factorial(a) / math.factorial(b):.2f}")


# ------------------------------------------------------------
# 9. Palindrome Integers
# ------------------------------------------------------------
def is_palindrome(n):
    s = str(n)
    return s == s[::-1]

def ex_palindrome():
    while True:
        line = input()
        if line == "END":
            break
        print(is_palindrome(line))


# ------------------------------------------------------------
# 10. Top Number
# ------------------------------------------------------------
def is_top_number(num):
    digits = [int(d) for d in str(num)]
    return sum(digits) % 8 == 0 and any(d % 2 != 0 for d in digits)

def ex_top_number():
    n = int(input())
    for num in range(1, n + 1):
        if is_top_number(num):
            print(num)


# ------------------------------------------------------------
# 11. *Array Manipulator
# ------------------------------------------------------------
def find_extreme(arr, kind, want_max):
    filtered = [(v, i) for i, v in enumerate(arr)
                if (v % 2 == 0) == (kind == "even")]
    if not filtered:
        return "No matches"
    fn   = max if want_max else min
    best = fn(filtered, key=lambda x: (x[0], x[1]))
    return best[1]

def ex_array_manipulator():
    arr = list(map(int, input().split()))
    while True:
        cmd = input().split()
        if cmd[0] == "end":
            break
        elif cmd[0] == "exchange":
            idx = int(cmd[1])
            if idx < 0 or idx >= len(arr):
                print("Invalid index")
            else:
                arr = arr[idx + 1:] + arr[:idx + 1]
        elif cmd[0] in ("max", "min"):
            print(find_extreme(arr, cmd[1], cmd[0] == "max"))
        elif cmd[0] == "first":
            count, kind = int(cmd[1]), cmd[2]
            if count > len(arr):
                print("Invalid count")
            else:
                res = [v for v in arr if (v % 2 == 0) == (kind == "even")][:count]
                print(f"[{', '.join(map(str, res))}]")
        elif cmd[0] == "last":
            count, kind = int(cmd[1]), cmd[2]
            if count > len(arr):
                print("Invalid count")
            else:
                res = [v for v in arr if (v % 2 == 0) == (kind == "even")][-count:]
                print(f"[{', '.join(map(str, res))}]")
    print(f"[{', '.join(map(str, arr))}]")
