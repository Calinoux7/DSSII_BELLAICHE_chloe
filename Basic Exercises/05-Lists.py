# ============================================================
# 05 – Lists
# ============================================================

from collections import deque


# ------------------------------------------------------------
# 1. Train
# ------------------------------------------------------------
def train():
    wagons   = list(map(int, input().split()))
    capacity = int(input())
    while True:
        cmd = input()
        if cmd == "end":
            break
        if cmd.startswith("Add"):
            wagons.append(int(cmd.split()[1]))
        else:
            passengers = int(cmd)
            for i, w in enumerate(wagons):
                if capacity - w >= passengers:
                    wagons[i] += passengers
                    break
    print(*wagons)


# ------------------------------------------------------------
# 2. Change List
# ------------------------------------------------------------
def change_list():
    arr = list(map(int, input().split()))
    while True:
        cmd = input().split()
        if cmd[0] == "end":
            break
        if cmd[0] == "Delete":
            arr = [x for x in arr if x != int(cmd[1])]
        elif cmd[0] == "Insert":
            arr.insert(int(cmd[2]), int(cmd[1]))
    print(*arr)


# ------------------------------------------------------------
# 3. House Party
# ------------------------------------------------------------
def house_party():
    n      = int(input())
    guests = []
    for _ in range(n):
        line  = input()
        parts = line.split()
        name  = parts[0]
        if "not" not in parts and parts[-1] == "going!":
            if name in guests:
                print(f"{name} is already in the list!")
            else:
                guests.append(name)
        else:
            if name not in guests:
                print(f"{name} is not in the list!")
            else:
                guests.remove(name)
    print("\n".join(guests))


# ------------------------------------------------------------
# 4. List Operations
# ------------------------------------------------------------
def list_operations():
    lst = list(map(int, input().split()))
    while True:
        cmd = input().split()
        if cmd[0] == "End":
            break
        elif cmd[0] == "Add":
            lst.append(int(cmd[1]))
        elif cmd[0] == "Insert":
            idx = int(cmd[2])
            if idx < 0 or idx >= len(lst):
                print("Invalid index")
            else:
                lst.insert(idx, int(cmd[1]))
        elif cmd[0] == "Remove":
            idx = int(cmd[1])
            if idx < 0 or idx >= len(lst):
                print("Invalid index")
            else:
                lst.pop(idx)
        elif cmd[0] == "Shift" and cmd[1] == "left":
            count = int(cmd[2]) % len(lst)
            for _ in range(count):
                lst.append(lst.pop(0))
        elif cmd[0] == "Shift" and cmd[1] == "right":
            count = int(cmd[2]) % len(lst)
            for _ in range(count):
                lst.insert(0, lst.pop())
    print(*lst)


# ------------------------------------------------------------
# 5. Bomb Numbers
# ------------------------------------------------------------
def bomb_numbers():
    nums  = list(map(int, input().split()))
    parts = input().split()
    bomb, power = int(parts[0]), int(parts[1])
    i = 0
    while i < len(nums):
        if nums[i] == bomb:
            lo   = max(0, i - power)
            hi   = min(len(nums), i + power + 1)
            nums = nums[:lo] + nums[hi:]
            i    = lo
        else:
            i += 1
    print(sum(nums))


# ------------------------------------------------------------
# 6. Cards Game
# ------------------------------------------------------------
def cards_game():
    p1 = deque(map(int, input().split()))
    p2 = deque(map(int, input().split()))
    while p1 and p2:
        a, b = p1.popleft(), p2.popleft()
        if a > b:
            p1.extend([b, a])
        elif b > a:
            p2.extend([a, b])
    if p1:
        print(f"First player wins! Sum: {sum(p1)}")
    else:
        print(f"Second player wins! Sum: {sum(p2)}")


# ------------------------------------------------------------
# 7. Append Arrays
# ------------------------------------------------------------
def append_arrays():
    parts  = input().split("|")
    result = []
    for part in reversed(parts):
        result.extend(part.split())
    print(*result)


# ------------------------------------------------------------
# 8. *Anonymous Threat
# ------------------------------------------------------------
def anonymous_threat():
    data = input().split()
    while True:
        cmd = input()
        if cmd == "3:1":
            break
        parts = cmd.split()
        if parts[0] == "merge":
            s      = max(0, int(parts[1]))
            e      = min(len(data) - 1, int(parts[2]))
            merged = "".join(data[s: e + 1])
            data   = data[:s] + [merged] + data[e + 1:]
        elif parts[0] == "divide":
            idx, n = int(parts[1]), int(parts[2])
            word   = data[idx]
            size   = len(word) // n
            chunks = [word[i * size:(i + 1) * size] for i in range(n - 1)]
            chunks.append(word[(n - 1) * size:])
            data   = data[:idx] + chunks + data[idx + 1:]
    print(*data)


# ------------------------------------------------------------
# 9. *Pokemon Don't Go
# ------------------------------------------------------------
def pokemon_dont_go():
    seq   = list(map(int, input().split()))
    total = 0
    while seq:
        idx = int(input())
        if idx < 0:
            removed  = seq[0]
            seq[0]   = seq[-1]
            seq.pop(0)
        elif idx >= len(seq):
            removed  = seq[-1]
            seq[-1]  = seq[0]
            seq.pop()
        else:
            removed = seq.pop(idx)
        total += removed
        seq    = [v + removed if v <= removed else v - removed for v in seq]
    print(total)


# ------------------------------------------------------------
# 10. *SoftUni Course Planning
# ------------------------------------------------------------
def course_planning():
    schedule = [x.strip() for x in input().split(", ")]
    while True:
        cmd = input()
        if cmd == "course start":
            break
        parts  = cmd.split(":")
        action = parts[0]

        if action == "Add":
            title = parts[1]
            if title not in schedule:
                schedule.append(title)

        elif action == "Insert":
            title, idx = parts[1], int(parts[2])
            if title not in schedule:
                schedule.insert(idx, title)

        elif action == "Remove":
            title = parts[1]
            if title in schedule:
                i  = schedule.index(title)
                schedule.pop(i)
                ex = title + "-Exercise"
                if i < len(schedule) and schedule[i] == ex:
                    schedule.pop(i)

        elif action == "Swap":
            t1, t2 = parts[1], parts[2]
            if t1 in schedule and t2 in schedule:
                i1, i2 = schedule.index(t1), schedule.index(t2)
                schedule[i1], schedule[i2] = schedule[i2], schedule[i1]
                for ex, owner_idx in [(t1 + "-Exercise", i2), (t2 + "-Exercise", i1)]:
                    if ex in schedule:
                        schedule.remove(ex)
                        schedule.insert(owner_idx + 1, ex)

        elif action == "Exercise":
            title = parts[1]
            ex    = title + "-Exercise"
            if title not in schedule:
                schedule.append(title)
                schedule.append(ex)
            elif ex not in schedule:
                i = schedule.index(title)
                schedule.insert(i + 1, ex)

    for i, lesson in enumerate(schedule, 1):
        print(f"{i}.{lesson}")
