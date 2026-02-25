# -*- coding: utf-8 -*-
"""
Created on Tue Feb 24 21:42:49 2026

@author: chloe
"""
#%% 1 – Interface IPerson

from abc import ABC, abstractmethod

class IPerson(ABC):
    @property
    @abstractmethod
    def name(self):
        pass

    @property
    @abstractmethod
    def age(self):
        pass


class Citizen(IPerson):
    def __init__(self, name, age):
        self._name = name
        self._age = age

    @property
    def name(self):
        return self._name

    @property
    def age(self):
        return self._age


#%% 2 – Multiple Implementation

class IIdentifiable(ABC):
    @property
    @abstractmethod
    def id(self):
        pass


class IBirthable(ABC):
    @property
    @abstractmethod
    def birthdate(self):
        pass


class CitizenFull(IPerson, IIdentifiable, IBirthable):
    def __init__(self, name, age, id, birthdate):
        self._name = name
        self._age = age
        self._id = id
        self._birthdate = birthdate

    @property
    def name(self):
        return self._name

    @property
    def age(self):
        return self._age

    @property
    def id(self):
        return self._id

    @property
    def birthdate(self):
        return self._birthdate


#%% 3 – Telephony

class Smartphone:
    def call(self, number):
        return f"Calling... {number}"

    def browse(self, site):
        return f"Browsing: {site}!"


class StationaryPhone:
    def call(self, number):
        return f"Dialing... {number}"


def telephony():
    numbers = input().split()
    sites = input().split()

    smartphone = Smartphone()
    stationary = StationaryPhone()

    for number in numbers:
        if not number.isdigit():
            print("Invalid number!")
        elif len(number) == 10:
            print(smartphone.call(number))
        elif len(number) == 7:
            print(stationary.call(number))

    for site in sites:
        if any(c.isdigit() for c in site):
            print("Invalid URL!")
        else:
            print(smartphone.browse(site))


#%% 4 – Border Control

def border_control():
    ids = []

    while True:
        line = input()
        if line == "End":
            break

        parts = line.split()
        ids.append(parts[-1])  # dernier élément = id

    fake_suffix = input()

    for id in ids:
        if id.endswith(fake_suffix):
            print(id)


#%% 5 – Birthday Celebrations

def birthday_celebrations():
    birthdates = []

    while True:
        line = input()
        if line == "End":
            break

        parts = line.split()

        if parts[0] == "Citizen":
            birthdates.append(parts[4])
        elif parts[0] == "Pet":
            birthdates.append(parts[2])

    year = input()

    for date in birthdates:
        if date.endswith(year):
            print(date)


#%% 6 – Food Shortage

class IBuyer(ABC):
    @abstractmethod
    def buy_food(self):
        pass


class CitizenBuyer(IBuyer):
    def __init__(self, name):
        self.name = name
        self.food = 0

    def buy_food(self):
        self.food += 10


class Rebel(IBuyer):
    def __init__(self, name):
        self.name = name
        self.food = 0

    def buy_food(self):
        self.food += 5


def food_shortage():
    n = int(input())
    people = {}

    for _ in range(n):
        parts = input().split()

        if len(parts) == 4:
            people[parts[0]] = CitizenBuyer(parts[0])
        else:
            people[parts[0]] = Rebel(parts[0])

    while True:
        name = input()
        if name == "End":
            break

        if name in people:
            people[name].buy_food()

    print(sum(p.food for p in people.values()))


#%% 7 – Military Elite (version simplifiée)

class Soldier:
    def __init__(self, id, first_name, last_name):
        self.id = id
        self.first_name = first_name
        self.last_name = last_name


class Private(Soldier):
    def __init__(self, id, first_name, last_name, salary):
        super().__init__(id, first_name, last_name)
        self.salary = float(salary)

    def __str__(self):
        return f"Name: {self.first_name} {self.last_name} Id: {self.id} Salary: {self.salary:.2f}"


def military_elite():
    soldiers = {}

    while True:
        line = input()
        if line == "End":
            break

        parts = line.split()

        if parts[0] == "Private":
            _, id, first, last, salary = parts
            soldier = Private(id, first, last, salary)
            soldiers[id] = soldier
            print(soldier)


#%% 8 – Collection Hierarchy

class AddCollection:
    def __init__(self):
        self.items = []

    def add(self, item):
        self.items.append(item)
        return len(self.items) - 1


class AddRemoveCollection(AddCollection):
    def add(self, item):
        self.items.insert(0, item)
        return 0

    def remove(self):
        return self.items.pop()


class MyList(AddRemoveCollection):
    @property
    def used(self):
        return len(self.items)

    def remove(self):
        return self.items.pop(0)


def collection_hierarchy():
    items = input().split()
    n = int(input())

    add_col = AddCollection()
    add_rem = AddRemoveCollection()
    my_list = MyList()

    print(" ".join(str(add_col.add(x)) for x in items))
    print(" ".join(str(add_rem.add(x)) for x in items))
    print(" ".join(str(my_list.add(x)) for x in items))

    print(" ".join(add_rem.remove() for _ in range(n)))
    print(" ".join(my_list.remove() for _ in range(n)))


#%% 9 – Explicit Interfaces

class CitizenExplicit:
    def __init__(self, name, country, age):
        self.name = name
        self.country = country
        self.age = age

    def get_person_name(self):
        return self.name

    def get_resident_name(self):
        return f"Mr/Ms/Mrs {self.name}"


def explicit_interfaces():
    while True:
        line = input()
        if line == "End":
            break

        name, country, age = line.split()
        citizen = CitizenExplicit(name, country, age)

        print(citizen.get_person_name())
        print(citizen.get_resident_name())