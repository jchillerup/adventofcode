from collections import Counter
from math import prod
c = Counter(map(int, open('input.txt').read().split())).most_common()
print(prod(x for x,_ in c[:3]))
print(prod(x for x,_ in c[-3:]))
