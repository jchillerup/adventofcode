template = "roygbv"

"""
roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
^ initial robot position

roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
 ^ robot travels distance 1 to next orange waypoint

roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
    ^ robot travels distance 3 to next blue waypoint

roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
          ^ robot travels distance 6 to next blue waypoint

roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
           ^ robot travels distance 1 to next violet waypoint

roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
                ^ robot travels distance 5 to next blue waypoint
"""

def run(program: str) -> int:
    pos = 0

    for l in list(program):
        destination = template.index(l)
        modpos = pos % 6

        delta = (destination - modpos) % 6
        if delta == 0: 
            delta = 6

        # print(pos, f"robot travels {delta} to next {l} waypoint")

        pos += delta

    return pos

def rearrange(program: str):
    key = template[1:] + template[0]
    
    
    E = [key.index(p) for p in list(program)]
    E.sort(reverse=True)

    E = [key[i] for i in E]

    return "".join(E)


INPUT = open('input', 'r').read().strip()

assert(run("obbvb") == 16)
assert(run("roygbv") == 11)
assert(run("vbgyor") == 30)
assert(run("vvvvvv") == 35)

print(run(INPUT))

assert(rearrange("rybryb") == "rrbbyy")
assert(run(rearrange("rybryb")) == 32)
assert(rearrange("vrvbvg") == "rvvvbg")
assert(run(rearrange("vrvbvg")) == 33)
assert(run(rearrange("groovyyoyo")) == 55)
assert(run(rearrange("roygbvroygbvroygbv")) == 103)

print(run(rearrange(INPUT)))