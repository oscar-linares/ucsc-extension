"""
Photo Reconstruction — Level 5 (USACO Bronze caliber)

A photographer lines up N cows and records the sum of each adjacent pair.
You are given the array b where b[j] = a[j] + a[j+1], and you must recover
the original sequence a.

The sequence a must satisfy:
  - a contains each integer from 1 to N exactly once (a permutation of 1..N)
  - b[j] = a[j] + a[j+1] for all valid j

Return the valid sequence a as a list. If no valid sequence exists, return [].

Approach:
  - There are only N possible values for a[0] (namely 1 through N).
  - Once a[0] is fixed, the entire sequence is determined: a[j+1] = b[j] - a[j].
  - Try each candidate for a[0] in order (1, 2, ..., N).
  - For each candidate, derive the full sequence and check:
      * Every element is in [1, N]
      * All elements are distinct (i.e., it is a permutation of 1..N)
  - Return the first valid sequence found.
  - This is O(N^2) — acceptable for N ≤ 1000.

Examples:
  find_consistent_start(3, [3, 5])    → [1, 2, 3]
    a[0]=1: a[1]=3-1=2, a[2]=5-2=3 → [1,2,3], all in 1..3, all distinct ✓

  find_consistent_start(4, [5, 4, 5]) → [2, 3, 1, 4]
    a[0]=2: a[1]=5-2=3, a[2]=4-3=1, a[3]=5-1=4 → [2,3,1,4] ✓

  find_consistent_start(4, [3, 5, 4]) → []
    No starting value produces a valid permutation.

  find_consistent_start(2, [3])       → [1, 2]
    a[0]=1: a[1]=3-1=2 → [1,2] ✓  (returned before trying a[0]=2)

  find_consistent_start(1, [])        → [1]
    Single cow; b is empty; only sequence is [1].

Constraints:
  - 1 ≤ N ≤ 1000
  - len(b) == N - 1
  - There is at most one valid sequence (the problem guarantees uniqueness when
    a solution exists, but your code should return [] if none is found)
"""


def find_consistent_start(n: int, b: list[int]) -> list[int]:
    # your solution here

    n_set = set(range(1, n + 1))

    for v1 in range(n):
        out_ls = []
        out_ls.append(v1)
        for i, v2 in enumerate(b):
            out_ls.append(v2 - out_ls[i])

        
        # print(out_ls)
        if set(out_ls) == n_set:
            return out_ls
        
    return []

# --- tests ---

# Base cases
if find_consistent_start(1, []) == [1]:
    print('1. success')
else:
    print('1. failure')

if find_consistent_start(2, [3]) == [1, 2]:
    print('2. success')
else:
    print('2. failure')


# Small permutation — unique valid sequence
if find_consistent_start(3, [3, 5]) == [1, 2, 3]:
    print('3. success')
else:
    print('3. failure')


# n=4 — solution is not a[0]=1
# print(find_consistent_start(4, [5, 4, 5]))
if find_consistent_start(4, [5, 4, 5]) == [2, 3, 1, 4]:
    print('4. success')
else:
    print('4. failure')


# n=4 — no valid sequence
if find_consistent_start(4, [3, 5, 4]) == []:
    print('5. success')
else:
    print('5. failure')


# n=5 — non-trivial permutation
if find_consistent_start(5, [4, 6, 7, 6]) == [3, 1, 5, 2, 4]:
    print('6. success')
else:
    print('6. failure')


# b values that push a element out of [1, N] immediately
if find_consistent_start(3, [1, 1]) == []:
    print('7. success')
else:
    print('7. failure')


