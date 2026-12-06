"""
Minimum Revisit Gap — Level 4

A robot starts at coordinate (0, 0) at time 0. It is given a list of moves, each
a tuple (direction, steps) where direction is one of 'N', 'S', 'E', 'W' and steps
is a positive integer. The robot moves ONE cell per unit of time:
  'N' → (x, y+1)   'S' → (x, y-1)   'E' → (x+1, y)   'W' → (x-1, y)

So a move ('N', 3) takes 3 time units and visits 3 new positions.

Every time the robot arrives at a cell it has visited before, measure the time
gap = current_time - (the time it was most recently at that cell). Return the
SMALLEST such gap over the whole walk. If the robot never revisits any cell
(including never returning to the origin), return -1.

The key idea: a coordinate is two numbers, but a dict key can be a TUPLE. Store
each visited cell as path[(x, y)] = time_you_were_there, and update it on every
step. Looking up "have I been here, and when?" is then O(1).

Examples:
  min_revisit_gap([('N', 2), ('E', 2), ('S', 2), ('W', 2)]) → 8   # loops back to (0,0)
  min_revisit_gap([('N', 1), ('N', 1)])                     → -1  # straight line, no revisit
  min_revisit_gap([('N', 1), ('S', 1), ('N', 1), ('S', 1)]) → 2   # bounces on (0,0)/(0,1)
  min_revisit_gap([('N', 1), ('E', 1), ('S', 1), ('W', 1)]) → 4   # unit square back to origin

Constraints:
  - 1 <= number of moves <= 1000, 1 <= steps <= 1000
  - directions are only 'N', 'S', 'E', 'W'
  - O(total_steps) time
"""


def min_revisit_gap(moves: list[tuple[str, int]]) -> int:
    # your solution here
    min_gap = float('inf')
    gap = float('inf')
    current_time = 0
    curr_loc = (0, 0)
    path_dict = {(0,0):0}

    # direction mapping
    direction_map = {
        'N': (0, 1),
        'S': (0, -1),
        'E': (1, 0),
        'W': (-1, 0)
    }

    # move cursor
    for direction, move_count in moves:
        # print('-' * 8)
        # print(direction)
        # print(move_count)
        dx, dy = direction_map[direction]
        for _ in range(move_count):
            curr_loc = (curr_loc[0] + dx, curr_loc[1] + dy)
            current_time += 1
            if curr_loc in path_dict.keys():
                gap = current_time - path_dict[curr_loc]
                if gap < min_gap:
                        min_gap = gap
            
            path_dict[curr_loc] = current_time
        
    # print(path_dict)

    # check if the current gap is smaller then the min gap
    if min_gap == float('inf'):
        return -1
    
    return min_gap

  

# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check("1 (big square -> origin)", min_revisit_gap([("N", 2), ("E", 2), ("S", 2), ("W", 2)]), 8)
check("2 (no revisit)", min_revisit_gap([("N", 1), ("N", 1)]), -1)
check("3 (tight back-and-forth)", min_revisit_gap([("N", 1), ("S", 1), ("N", 1), ("S", 1)]), 2)
check("4 (unit square)", min_revisit_gap([("N", 1), ("E", 1), ("S", 1), ("W", 1)]), 4)
