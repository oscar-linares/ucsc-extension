"""
Minimum Rotation Cost — Level 5 (USACO Bronze caliber)

N barn rooms are arranged in a circle (rooms 0 through N-1). Room i holds
capacities[i] cows. Bessie starts at some room s and walks clockwise, picking
up all the cows in every room she visits.

The cost of picking up the cows in room j when starting at room s is:
    capacities[j] * distance(s, j)
where distance(s, j) = (j - s) % N  (clockwise steps from s to j).

Find the starting room s that minimizes the total cost. Return that minimum
total cost.

Examples:
  min_rotation_cost([4, 7, 8, 6, 4]) → 48
      Starting at room 1:
        room 0: distance (0-1)%5 = 4, cost = 4*4 = 16
        room 1: distance (1-1)%5 = 0, cost = 7*0 = 0
        room 2: distance (2-1)%5 = 1, cost = 8*1 = 8
        room 3: distance (3-1)%5 = 2, cost = 6*2 = 12
        room 4: distance (4-1)%5 = 3, cost = 4*3 = 12
        Total = 16+0+8+12+12 = 48

  min_rotation_cost([1, 1, 1, 1]) → 6
      All starting positions give the same cost:
        distances 0,1,2,3 → total = 0+1+2+3 = 6

  min_rotation_cost([0, 0, 100, 0]) → 0
      Start at room 2 (where the 100 cows are). Its distance to itself is 0.
      All other rooms have 0 cows. Total cost = 0.

Constraints:
  - 1 <= len(capacities) <= 1000
  - 0 <= capacities[i] <= 10^6

Approach: try every possible starting room s (brute force O(n²)).
For each s, compute the total cost using (j - s) % n as the distance.
Return the minimum total cost found.
"""


def min_rotation_cost(capacities: list[int]) -> int:
    # your solution here
    pass


# --- tests ---

# Computed by hand: start=1 gives cost 48 (see docstring)
if min_rotation_cost([4, 7, 8, 6, 4]) == 48:
    print('1. success')
else:
    print('1. failure')


# All rooms have equal capacity; every start gives cost 0+1+2+3=6
if min_rotation_cost([1, 1, 1, 1]) == 6:
    print('2. success')
else:
    print('2. failure')


# Start at room 2; all other rooms have 0 cows → total cost 0
if min_rotation_cost([0, 0, 100, 0]) == 0:
    print('3. success')
else:
    print('3. failure')


# Single room — only one starting position, distance to itself is 0
if min_rotation_cost([42]) == 0:
    print('4. success')
else:
    print('4. failure')


# Two rooms: [10, 1]
# start=0: 10*0 + 1*1 = 1
# start=1: 10*(0-1)%2=10*1=10 + 1*0=0 → 10
# min = 1
if min_rotation_cost([10, 1]) == 1:
    print('5. success')
else:
    print('5. failure')


# All zeros — cost is always 0 regardless of start
if min_rotation_cost([0, 0, 0, 0, 0]) == 0:
    print('6. success')
else:
    print('6. failure')


