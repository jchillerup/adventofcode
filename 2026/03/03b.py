# dedicated to tax - thx4thef00d
def get_forest(descr:str):
    f = [list(treeline.strip()) for treeline in descr.strip().split()]
    return f


def three(descr: str, debug: bool = False):
    forest = get_forest(descr)

    width = len(forest[0])
    height = len(forest)

    assert width == height

    trees = dict()

    count = 0
    for x1 in range(width):
        for y1 in range(height):

            if forest[x1][y1] == "#": 
                trees[x1 + y1 * 1j] = True

    for A in trees.keys():
        for B in trees.keys():
            if A == B: continue

            delta = B - A

            C = B + delta * 1j
            D = A + delta * 1j

            if trees.get(C) and trees.get(D): 
                count += 1

    return int(count / 4)


tests = {
    1: ["""
        #...#
        .....
        .....
        .....
        #...#
        ""","""
        .#...
        ....#
        .....
        #....
        ...#.
        ""","""
        ..#..
        .....
        #...#
        .....
        ..#..
        ""","""
        ....#..
        .......
        #......
        .......
        ......#
        .......
        ..#....
        """],
    6: ["""
        #..#..#
        .......
        .......
        #..#..#
        .......
        .......
        #..#..#
        ""","""
        ..#....
        ....#..
        .#....#
        ...#...
        #....#.
        ..#....
        ....#..
        """
    ],
    5: [
        """#.###
        .##.#
        ##.##
        .#.#.
        .##.#"""
    ]
}


for key in tests.keys():
    for case in tests[key]:
        #print(case)
        #print(f"Expecting {key}, got {three(case, True)}")

        assert(three(case) == key)


print(three(open('input').read()))