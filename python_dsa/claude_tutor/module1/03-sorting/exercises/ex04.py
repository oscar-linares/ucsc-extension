"""
Minimum Cost Assignment — Level 4

You have a list of tasks and a list of workers. Each task is a tuple
(task_id, difficulty) and each worker is a tuple (worker_id, skill).
There are always exactly as many workers as tasks.

Assign each task to exactly one worker such that the total "wasted skill" is
minimized. Wasted skill for a single assignment is: worker_skill - task_difficulty.

The optimal strategy: sort tasks by difficulty ascending and workers by skill
ascending, then pair them up in order (smallest difficulty with smallest skill,
and so on).

Return the total wasted skill across all assignments.

You may assume:
  - The assignment always yields non-negative wasted skill per pair when
    sorted (i.e. the i-th smallest skill >= the i-th smallest difficulty).

Examples:
  tasks=[(1,3),(2,1),(3,5)], workers=[("A",2),("B",4),("C",6)]
      Sort tasks by difficulty: [1,3,5]
      Sort workers by skill:    [2,4,6]
      Pairs: (1,2),(3,4),(5,6) → wasted: 1+1+1 = 3

  tasks=[(1,5),(2,5)], workers=[("A",5),("B",5)] → 0

  tasks=[(1,1)], workers=[("A",10)] → 9

Constraints:
  - len(tasks) == len(workers) >= 1
  - All difficulty and skill values are non-negative integers.
  - task_id can be any value; only difficulty matters.
  - worker_id can be any value; only skill matters.
"""


def min_cost_assignment(tasks: list[tuple], workers: list[tuple]) -> int:
    # your solution here
    # sort list
    tasks.sort(key=lambda x: x[1])
    workers.sort(key=lambda x: x[1])

    assert len(tasks) == len(workers), "the number of tasks needs to match the number of workers"

     # compute waste
    waste = 0
    for i in range(len(tasks)):
        waste += abs(workers[i][1] - tasks[i][1])

    return waste



# --- tests ---

# Difficulties sorted: [1,3,5]; skills sorted: [2,4,6]; waste: 1+1+1=3
if min_cost_assignment([(1, 3), (2, 1), (3, 5)], [("A", 2), ("B", 4), ("C", 6)]) == 3:
    print('1. success')
else:
    print('1. failure')


# All equal → zero waste
if min_cost_assignment([(1, 5), (2, 5)], [("A", 5), ("B", 5)]) == 0:
    print('2. success')
else:
    print('2. failure')


# Single pair
if min_cost_assignment([(1, 1)], [("A", 10)]) == 9:
    print('3. success')
else:
    print('3. failure')


# Tasks already sorted, workers out of order
# difficulties: [2,4]; skills sorted: [3,7]; waste: 1+3=4
if min_cost_assignment([(1, 2), (2, 4)], [("A", 7), ("B", 3)]) == 4:
    print('4. success')
else:
    print('4. failure')


# Larger example
# difficulties sorted: [1,2,3,4]; skills sorted: [2,3,4,5]; waste: 1+1+1+1=4
if (
    min_cost_assignment(
        [(1, 3), (2, 1), (3, 4), (4, 2)],
        [("A", 4), ("B", 2), ("C", 5), ("D", 3)],
    )
    == 4
):
    print('5. success')
else:
    print('5. failure')


