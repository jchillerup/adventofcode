"""

- run: (destination - modpos) % 6 with the if delta == 0: delta = 6 collapses to % 6 or 6 — the or 6 handles the wrap-around.
- rearrange: the intermediate list of indices → sort → map back is just a sorted with a key. Your key = template[1:] + template[0] rotation trick to get sort order is equivalent to (index - 1) % 6 descending.
- Dropped the docstring, asserts, and list() calls (iterating a string already yields chars).

"""

C = "roygbv"

def run(prog):
    pos = 0
    for c in prog:
        d = (C.index(c) - pos) % 6 or 6
        pos += d
    return pos

def rearrange(prog):
    return "".join(sorted(prog, key=lambda c: -((C.index(c) - 1) % 6)))

INPUT = open('input').read().strip()
print(run(INPUT))
print(run(rearrange(INPUT)))
