
def get_forest(descr:str):
    f = [list(treeline.strip()) for treeline in descr.strip().split()]
    return f


def three(descr: str, debug: bool = False):
    forest = get_forest(descr)

    width = len(forest[0])
    height = len(forest)

    assert width == height

    count = 0
    for x1 in range(width):
        for y1 in range(height):

            for x2 in range(x1+1, width):
                for y2 in range(y1+1, height):

                    # we need squares, not rectangles
                    if (x2-x1) != (y2-y1): continue
                    
                    if forest[x1][y1] == "#" and forest[x1][y2] == "#" and forest[x2][y1] == "#" and forest[x2][y2] == "#":
                        if debug: print((x1, y1), (x1, y2), (x2,y1), (x2, y2))
                        count += 1

    return count


tests = {
    1: [
        """
        #...#
        .....
        .....
        .....
        #...#
        ""","""
        .#..#
        .....
        .....
        .#..#
        .....
        ""","""
        .....
        .....
        .##..
        .##..
        .....
        ""","""
        #.###
        .##.#
        ##.##
        .#.#.
        .##.#
        """,
    ],
    2: [
        """
        #..#
        .##.
        .##.
        #..#
        ""","""
        #...#
        .....
        ..#.#
        .....
        #.#.#
        ""","""
        #...#..
        .......
        ..#...#
        .......
        #...#..
        .......
        ..#...#
        ""","""
        .##..
        .##.#
        .....
        #.##.
        ..##.
        """,
    ],
    5: [
        """
        #.#.#
        .....
        #.#.#
        .....
        #.#.#
        """
    ],
    30: [
        """
        #####
        #####
        #####
        #####
        #####
        """
    ]
}


for key in tests.keys():
    for case in tests[key]:
        #print(case)
        #print(f"Expecting {key}, got {three(case, True)}")

        assert(three(case) == key)


print(three(open('input').read()))