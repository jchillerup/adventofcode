INPUT = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76"""

INPUT = open('input.txt', 'r').read().strip()

numbers = [int(n) for n in INPUT.split()]
d = dict()
for n in numbers: 
    try: 
        d[n] += 1 
    except: 
        d[n] = 1

from operator import mul
from functools import reduce
h = reduce(mul, [x[0] for x in sorted(d.items(), key=lambda i: i[1])[-3:]], 1)
import rich
rich.print(h)

h = reduce(mul, [x[0] for x in sorted(d.items(), key=lambda i: i[1])[0:3]], 1)
rich.print(h)
