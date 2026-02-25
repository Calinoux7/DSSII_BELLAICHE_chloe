# -*- coding: utf-8 -*-
"""
Éditeur de Spyder

Ceci est un script temporaire.
"""

# INTRO & BASIC SYNTAX

# new comment


#%% 1 - Ages 

age = int(input())

if 0 <= age <= 2:
    print("baby")
elif 3 <= age <= 13:
    print("child")
elif 14 <= age <= 19:
    print("teenager")
elif 20 <= age <= 65:
    print("adult")
else:
    print("elder")
    
#%% 2 - Division 

n = int(input())

if n % 10 == 0:
    print("The number is divisible by 10")
elif n % 6 == 0:
    print("The number is divisible by 6")
elif n % 7 == 0:
    print("The number is divisible by 7")
elif n % 3 == 0:
    print("The number is divisible by 3")
elif n % 2 == 0:
    print("The number is divisible by 2")
else:
    print("Not divisible")

#%% 3 - Vacation

people = int(input())
group = input()
day = input()

price = 0

if group == "Students":
    if day == "Friday":
        price = 8.45
    elif day == "Saturday":
        price = 9.80
    else:
        price = 10.46

elif group == "Business":
    if day == "Friday":
        price = 10.90
    elif day == "Saturday":
        price = 15.60
    else:
        price = 16

elif group == "Regular":
    if day == "Friday":
        price = 15
    elif day == "Saturday":
        price = 20
    else:
        price = 22.50

# Business discount
if group == "Business" and people >= 100:
    people -= 10

total = people * price

# Students discount
if group == "Students" and people >= 30:
    total *= 0.85

# Regular discount
if group == "Regular" and 10 <= people <= 20:
    total *= 0.95

print(f"Total price: {total:.2f}")

#%% 4 - Print & Sum 

start = int(input())
end = int(input())

total_sum = 0

for i in range(start, end + 1):
    print(i, end=" ")
    total_sum += i

print()
print(f"Sum: {total_sum}")

#%% 5 - Login 

username = input()
password = username[::-1]

attempts = 0

while True:
    guess = input()
    attempts += 1

    if guess == password:
        print(f"User {username} logged in.")
        break
    else:
        if attempts == 4:
            print(f"User {username} blocked!")
            break
        print("Incorrect password. Try again.")

#%% 6 - Strong Number

number = input()
sum_factorials = 0

for digit in number:
    d = int(digit)
    fact = 1
    for i in range(1, d + 1):
        fact *= i
    sum_factorials += fact

if sum_factorials == int(number):
    print("yes")
else:
    print("no")

#%% 7 - Vending Machine

money = 0

while True:
    line = input()
    if line == "Start":
        break

    coin = float(line)
    if coin in [0.1, 0.2, 0.5, 1, 2]:
        money += coin
    else:
        print(f"Cannot accept {coin}")

while True:
    product = input()
    if product == "End":
        break

    price = 0
    if product == "Nuts":
        price = 2.0
    elif product == "Water":
        price = 0.7
    elif product == "Crisps":
        price = 1.5
    elif product == "Soda":
        price = 0.8
    elif product == "Coke":
        price = 1.0
    else:
        print("Invalid product")
        continue

    if money >= price:
        money -= price
        print(f"Purchased {product.lower()}")
    else:
        print("Sorry, not enough money")

print(f"Change: {money:.2f}")

#%% 8 - Triangle of Numbers 

n = int(input())

for i in range(1, n + 1):
    for j in range(i):
        print(i, end=" ")
    print()

#%% 9 - Padawan Equipment 

import math

money = float(input())
students = int(input())
price_saber = float(input())
price_robe = float(input())
price_belt = float(input())

sabers_needed = math.ceil(students * 1.1)
free_belts = students // 6

total_cost = (sabers_needed * price_saber + students * price_robe + (students - free_belts) * price_belt)

if money >= total_cost:
    print(f"The money is enough - it would cost {total_cost:.2f}lv.")
else:
    needed = total_cost - money
    print(f"John will need {needed:.2f}lv more.")

#%% 10 - Rage Expenses

lost_games = int(input())
headset_price = float(input())
mouse_price = float(input())
keyboard_price = float(input())
display_price = float(input())

headsets = lost_games // 2
mice = lost_games // 3
keyboards = lost_games // 6
displays = keyboards // 2

total = ( headsets * headset_price + mice * mouse_price + keyboards * keyboard_price + displays * display_price)

print(f"Rage expenses: {total:.2f} lv.")

#%% 11 - Orders 

n = int(input())

total = 0

for i in range(n):
    price = float(input())
    days = int(input())
    capsules = int(input())

    order = price * days * capsules
    total += order

    print("The price for the coffee is: $" + format(order, ".2f"))

print("Total: $" + format(total, ".2f"))



