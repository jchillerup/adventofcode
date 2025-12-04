
import numpy as np

class Grid():
    __internal: np.ndarray = None

    def __init__(self, filename: str):
        lines = open(filename, 'r').read().strip().split("\n")
        self.__internal = np.array([list(c) for c in lines])

    def __str__(self):
        return self.__internal.__str__()
    
    def get(self, pos):
        r,c = pos
        rows, cols = self.__internal.shape

        if r < 0: return None
        if r >= rows: return None
        if c < 0: return None
        if c >= cols: return None
        
        return self.__internal[pos]
    
    def adjacent(self, pos):
        r,c = pos

        aset = list()

        for i in range(-1, 2):
            for j in range(-1, 2):
                if i == 0 and j == 0: continue
                aset.append(self.get((r+i, c+j)))

        return aset

    def print(self):
        import sys
        for r in range(self.__internal.shape[0]):
            for c in range(self.__internal.shape[1]):
                sys.stdout.write(self.get((r, c)))
            sys.stdout.write("\n")

g = Grid("input-little.txt")
g.print()