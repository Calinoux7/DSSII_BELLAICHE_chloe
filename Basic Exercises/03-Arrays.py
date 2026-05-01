# ============================================================
# 03 – Arrays
# ============================================================


# ------------------------------------------------------------
# 1. Train
# ------------------------------------------------------------
def train():
    n      = int(input())
    wagons = [int(input()) for _ in range(n)]
    print(*wagons)
    print(sum(wagons))


# ------------------------------------------------------------
# 2. Common Elements
# ------------------------------------------------------------
def common_elements():
    a = input().split()
    b = input().split()
    print(*[x for x in b if x in a])


# ------------------------------------------------------------
# 3. Zig-Zag Arrays
# ------------------------------------------------------------
def zig_zag_arrays():
    n              = int(input())
    first, second  = [], []
    for i in range(n):
        a, b = input().split()
        if i % 2 == 0:
            first.append(a);  second.append(b)
        else:
            first.append(b);  second.append(a)
    print(*first)
    print(*second)


# ------------------------------------------------------------
# 4. Array Rotation
# ------------------------------------------------------------
def array_rotation():
    arr = input().split()
    k   = int(input()) % len(arr)
    print(*(arr[k:] + arr[:k]))


# ------------------------------------------------------------
# 5. Top Integers
# ------------------------------------------------------------
def top_integers():
    arr       = list(map(int, input().split()))
    result    = []
    max_right = float("-inf")
    for x in reversed(arr):
        if x > max_right:
            result.append(x)
        max_right = max(max_right, x)
    print(*reversed(result))


# ------------------------------------------------------------
# 6. Equal Sums
# ------------------------------------------------------------
def equal_sums():
    arr = list(map(int, input().split()))
    for i in range(len(arr)):
        if sum(arr[:i]) == sum(arr[i + 1:]):
            print(i)
            break
    else:
        print("no")


# ------------------------------------------------------------
# 7. Max Sequence of Equal Elements
# ------------------------------------------------------------
def max_sequence_equal():
    arr        = list(map(int, input().split()))
    best_start = best_len = 0
    cur_start  = 0
    cur_len    = 1
    for i in range(1, len(arr)):
        if arr[i] == arr[i - 1]:
            cur_len += 1
        else:
            cur_start = i
            cur_len   = 1
        if cur_len > best_len:
            best_len   = cur_len
            best_start = cur_start - cur_len + 1
    print(*arr[best_start: best_start + best_len])


# ------------------------------------------------------------
# 8. Magic Sum
# ------------------------------------------------------------
def magic_sum():
    arr    = list(map(int, input().split()))
    target = int(input())
    seen   = set()
    for i in range(len(arr)):
        for j in range(i + 1, len(arr)):
            if arr[i] + arr[j] == target:
                pair = (arr[i], arr[j])
                if pair not in seen:
                    seen.add(pair)
                    print(arr[i], arr[j])


# ------------------------------------------------------------
# 9. *Kamino Factory
# ------------------------------------------------------------
def kamino_factory():
    n    = int(input())
    best = {"idx": -1, "len": -1, "start": float("inf"), "sum": -1, "seq": []}
    seq_idx = 0
    while True:
        line = input()
        if line == "Clone them!":
            break
        seq       = list(map(int, line.split("!")))
        cur_len   = cur_start = 0
        b_len     = b_start   = 0
        for i, v in enumerate(seq):
            if v == 1:
                cur_len += 1
                if cur_len > b_len:
                    b_len   = cur_len
                    b_start = cur_start
            else:
                cur_start = i + 1
                cur_len   = 0
        total = sum(seq)
        if (b_len > best["len"]
                or (b_len == best["len"] and b_start < best["start"])
                or (b_len == best["len"] and b_start == best["start"] and total > best["sum"])):
            best = {"idx": seq_idx + 1, "len": b_len, "start": b_start,
                    "sum": total, "seq": seq}
        seq_idx += 1
    print(f"Best DNA sample {best['idx']} with sum: {best['sum']}.")
    print(*best["seq"])


# ------------------------------------------------------------
# 10. *LadyBugs
# ------------------------------------------------------------
def ladybugs():
    size  = int(input())
    field = [0] * size
    for idx in map(int, input().split()):
        if 0 <= idx < size:
            field[idx] = 1

    while True:
        cmd = input()
        if cmd == "end":
            break
        parts      = cmd.split()
        src, dir_, fly = int(parts[0]), parts[1], int(parts[2])
        if src < 0 or src >= size or field[src] == 0:
            continue
        field[src] = 0
        step = fly if dir_ == "right" else -fly
        pos  = src + step
        while 0 <= pos < size and field[pos] == 1:
            pos += step
        if 0 <= pos < size:
            field[pos] = 1

    print(*field)
