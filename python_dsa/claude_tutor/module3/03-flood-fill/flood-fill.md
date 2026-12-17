# Flood Fill

> **Module 3 · Topic 3**
>
> Prerequisites. Recursion and sets.

## The Core Idea

Picture a drop of dye spreading through rooms joined by open doorways. It reaches every room it can get to without crossing a wall. Mark each room the moment the dye arrives so two routes into the same room count it once. Flood fill finds this whole connected region.

## 1. Spread to neighboring squares

Consider a lakes map where `"W"` means water and other squares are land. Two water squares belong to the same lake if you can move between them using shared sides. Paint a dot on a water square as soon as you reach it. Then try the four sides. A move outside the map, onto land, or onto an existing dot adds zero squares.

```python
def lake_sizes(terrain):
    # Rectangular map with at least one row and one column.
    row_count = len(terrain)
    column_count = len(terrain[0])
    visited = set()

    def mark_lake_from(row, column):
        if not (0 <= row < row_count and 0 <= column < column_count):
            return 0
        if terrain[row][column] != "W":
            return 0

        position = (row, column)
        if position in visited:
            return 0

        visited.add(position)
        lake_size = 1
        lake_size += mark_lake_from(row - 1, column)
        lake_size += mark_lake_from(row + 1, column)
        lake_size += mark_lake_from(row, column - 1)
        lake_size += mark_lake_from(row, column + 1)
        return lake_size

    sizes = []
    for row in range(row_count):
        for column in range(column_count):
            if terrain[row][column] == "W" and (row, column) not in visited:
                sizes.append(mark_lake_from(row, column))

    return sizes


assert lake_sizes(["WW.", "...", ".WW"]) == [2, 2]
```

From (0, 0), you reach (0, 1). A move back to (0, 0) finds a mark already there and returns zero. Marking after exploring would allow those two cells to send you back and forth indefinitely. The outer scan starts a new flood only at an unmarked water square, so each returned size is a separate lake. For regions of any color, use the starting square's color as the condition for joining the current region. The time and worst-case extra space are O(rows × columns), including the recursive call stack.

## 2. Keep a queue when you want to visit in waves

Imagine surveying a building. When you discover a room, put it on a clipboard and mark it scheduled. Finish inspecting the rooms already on the clipboard before inspecting newly discovered rooms. Marking when you schedule a room keeps it from appearing twice on the clipboard. This is **breadth-first search** (BFS). Recursion that follows one branch as far as possible is **depth-first search** (DFS).

```python
from collections import deque


def reachable_rooms(doors, starting_room):
    # Each room has a list of neighbors, possibly empty.
    scheduled = deque([starting_room])
    reached = {starting_room}

    while scheduled:
        room = scheduled.popleft()

        for neighbor in doors[room]:
            if neighbor in reached:
                continue

            reached.add(neighbor)
            scheduled.append(neighbor)

    return reached


rooms = {"A": ["B", "C"], "B": ["A", "D"], "C": ["A"], "D": ["B"], "E": []}
assert reachable_rooms(rooms, "A") == {"A", "B", "C", "D"}
```

The clipboard starts with A, then contains B and C, and D waits behind C. A queue avoids Python's recursion depth limit. Either version visits the same reachable rooms. Time is O(V + E) for a full traversal of a graph with V rooms and E door connections. The queue and visited set use O(V) space.

## 3. Label whole regions to answer later questions

Give every room reached in one flood the same group number. Start another flood at each unmarked room and assign the next number. Later, two rooms in an undirected building are connected if their group numbers are equal.

For a same-color region, follow a door only if it leads to a room of the starting color. Two adjoining regions of different colors must have different labels. On a tree, there is a unique path between two nodes. If the endpoints have the same label in a flood of a single type, that path stays within that type. If their labels differ, the path cannot stay entirely in one same-type component. This is the idea used in *Milk Visits* with two types.

## 4. Give neighbors opposite colors

Suppose adjacent rooms must be staffed by different teams. Choose a color for one room. Each time you take a doorway, insist on the other color for the room on the other side. If an already assigned room would need a second color, the constraints cannot all be met.

```python
from collections import deque


def can_assign_two_teams(doors):
    color_by_room = {}

    for start in doors:
        if start in color_by_room:
            continue

        color_by_room[start] = "red"
        pending = deque([start])

        while pending:
            room = pending.popleft()
            needed_color = "red"
            if color_by_room[room] == "red":
                needed_color = "blue"

            for neighbor in doors[room]:
                if neighbor not in color_by_room:
                    color_by_room[neighbor] = needed_color
                    pending.append(neighbor)
                elif color_by_room[neighbor] != needed_color:
                    return False

    return True


triangle = {"A": ["B", "C"], "B": ["A", "C"], "C": ["A", "B"]}
assert not can_assign_two_teams(triangle)
```

A becomes red, so B and C both become blue. The door from B to C demands red for C and exposes the conflict. The outer scan covers disconnected buildings too. This is an O(V + E) **bipartite** check.

## When to Use This

Reach for flood fill when the question is about what can be reached from one starting point or how many separate regions exist. Decide what counts as a legal neighbor. Four sides, corner touches, same-color connections, and directed doors can give different answers.

## Worked Examples

### Measure the lake beside a path

In `["WW", ".W"]`, start at the top-left. The only first move across water is right. From there, the move down finds a third square. A move back from either square meets a mark already made, so the lake size is 3.

### Dry Runs Before Practice

- List the marks after flooding from the top-left square of `["WW", ".W"]`. Which square would be counted twice without an early mark?
- On a line of rooms A—B—C and an isolated room D, choose group numbers. Can B reach D?
- Color a square of rooms A—B—C—D—A in order. Which constraint differs from the triangle?

## Quick Reference

Mark a location at discovery, follow legal neighbors, and start a separate flood for each remaining unmarked region.
