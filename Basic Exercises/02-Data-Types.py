# ============================================================
# 02 – Data Types and Variables
# ============================================================

import math


# ------------------------------------------------------------
# 1. Integer Operations
# ------------------------------------------------------------
def integer_operations():
    a, b, c, d = int(input()), int(input()), int(input()), int(input())
    result = ((a + b) // c) * d
    print(result)


# ------------------------------------------------------------
# 2. Sum Digits
# ------------------------------------------------------------
def sum_digits():
    n = input()  # read as string to iterate digits
    print(sum(int(d) for d in n if d.isdigit()))


# ------------------------------------------------------------
# 3. Elevator
# ------------------------------------------------------------
def elevator():
    n = int(input())
    p = int(input())
    print(math.ceil(n / p))


# ------------------------------------------------------------
# 4. Sum of Chars
# ------------------------------------------------------------
def sum_of_chars():
    n     = int(input())
    total = sum(ord(input()) for _ in range(n))
    print(f"The sum equals: {total}")


# ------------------------------------------------------------
# 5. Print Part of the ASCII Table
# ------------------------------------------------------------
def print_ascii_table():
    start = int(input())
    end   = int(input())
    print(" ".join(chr(i) for i in range(start, end + 1)))


# ------------------------------------------------------------
# 6. Triples of Latin Letters
# ------------------------------------------------------------
def triples_of_latin_letters():
    n = int(input())
    for i in range(n):
        for j in range(n):
            for k in range(n):
                print(chr(ord("a") + i) + chr(ord("a") + j) + chr(ord("a") + k))


# ------------------------------------------------------------
# 7. Water Overflow
# ------------------------------------------------------------
def water_overflow():
    n    = int(input())
    tank = 0
    for _ in range(n):
        liters = int(input())
        if tank + liters > 255:
            print("Insufficient capacity!")
        else:
            tank += liters
    print(tank)


# ------------------------------------------------------------
# 8. Beer Kegs
# ------------------------------------------------------------
def beer_kegs():
    n                    = int(input())
    best_model, best_vol = "", 0
    for _ in range(n):
        model  = input()
        radius = float(input())
        height = int(input())
        vol    = math.pi * radius ** 2 * height
        if vol > best_vol:
            best_vol   = vol
            best_model = model
    print(best_model)


# ------------------------------------------------------------
# 9. *Spice Must Flow
# ------------------------------------------------------------
def spice_must_flow():
    yield_ = int(input())
    spice  = days = 0
    while yield_ >= 100:
        spice  += yield_
        spice  -= 26
        yield_ -= 10
        days   += 1
    spice = max(0, spice - 26)
    print(days)
    print(spice)


# ------------------------------------------------------------
# 10. *Pokemon
# ------------------------------------------------------------
def pokemon():
    N        = int(input())
    M        = int(input())
    Y        = int(input())
    original = N
    count    = 0
    while N >= M:
        N     -= M
        count += 1
        if N * 2 == original and Y != 0:
            N //= Y
    print(N)
    print(count)


# ------------------------------------------------------------
# 11. *Snowballs
# ------------------------------------------------------------
def snowballs():
    n         = int(input())
    best_val  = -1
    best_info = None
    for _ in range(n):
        snow    = int(input())
        time_   = int(input())
        quality = int(input())
        val     = (snow / time_) ** quality
        if val > best_val:
            best_val  = val
            best_info = (snow, time_, val, quality)
    s, t, v, q = best_info
    print(f"{s} : {t} = {int(v)} ({q})")
