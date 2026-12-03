trees = {(r, c) for r, line in enumerate(open('input'))
         for c, ch in enumerate(line) if ch == '#'}

# Part 1: axis-aligned — each pair of diagonal corners defines a unique square
print(sum((r1,c2) in trees and (r2,c1) in trees
          for r1,c1 in trees for r2,c2 in trees
          if r1 < r2 and c1 < c2 and r2-r1 == c2-c1))

# Part 2: all rotations — rotate edge AB by 90° to get C,D; each square found 4×
ct = {r + c*1j for r, c in trees}
print(sum(b+(b-a)*1j in ct and a+(b-a)*1j in ct
          for a in ct for b in ct if a != b) // 4)
