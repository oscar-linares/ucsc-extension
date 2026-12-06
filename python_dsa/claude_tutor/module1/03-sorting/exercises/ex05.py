"""
Consistent Pairs — Level 5 (USACO Bronze caliber)

In K judging sessions, N cows are ranked from best to worst. sessions[i] is a
list of cow IDs from rank 0 (best) to rank n-1 (worst) in session i.

A pair of cows (a, b) is "consistent" if the same cow always outranks the other
across every session — either a beats b in all sessions, or b beats a in all
sessions.

Count the total number of consistent pairs.

Key technique: for each session, build a rank lookup so you can check
"does cow a beat cow b in session i?" in O(1). Then for each pair of cows,
check all K sessions.

Examples:
  k=2, n=3, sessions=[[1,2,3],[1,2,3]] → 3
      All 3 pairs are consistent because the ranking is identical in both sessions.

  k=2, n=3, sessions=[[1,2,3],[2,1,3]] → 2
      Pair (1,2): session 0 says 1 beats 2, session 1 says 2 beats 1 → inconsistent.
      Pair (1,3): 1 beats 3 in both → consistent.
      Pair (2,3): 2 beats 3 in both → consistent.
      Total: 2

  k=1, n=4, sessions=[[4,2,1,3]] → 6
      With only one session every pair is trivially consistent.
      There are 4*3//2 = 6 pairs total.

Constraints:
  - 1 <= n <= 12
  - 1 <= k <= 10
  - Cow IDs are unique positive integers within each session.
  - Each session contains exactly n cow IDs.

Hint: build a 2D rank list. rank_table[i][cow] = rank of cow in session i.
You may use a list-of-lists since you have studied 2D lists. The cow IDs are
small integers so you can index by cow ID directly (allocate size n+1 or
max_id+1).
"""


def consistent_pairs(k: int, n: int, sessions: list[list[int]]) -> int:
    # your solution here
    pass


# --- tests ---

# Identical sessions — all 3 pairs are consistent
if consistent_pairs(2, 3, [[1, 2, 3], [1, 2, 3]]) == 3:
    print('1. success')
else:
    print('1. failure')


# One swap between sessions — pair (1,2) flips, so only 2 consistent pairs
if consistent_pairs(2, 3, [[1, 2, 3], [2, 1, 3]]) == 2:
    print('2. success')
else:
    print('2. failure')


# Single session — every pair is consistent; C(4,2) = 6
if consistent_pairs(1, 4, [[4, 2, 1, 3]]) == 6:
    print('3. success')
else:
    print('3. failure')


# Two sessions, both completely reversed — no pair is consistent
# session 0: [1,2,3] → 1 beats 2 beats 3
# session 1: [3,2,1] → 3 beats 2 beats 1
# Every pair disagrees → 0 consistent pairs
if consistent_pairs(2, 3, [[1, 2, 3], [3, 2, 1]]) == 0:
    print('4. success')
else:
    print('4. failure')


# Three sessions, only pairs that agree in all three count
# session 0: [1,2,3]; session 1: [1,3,2]; session 2: [2,1,3]
# Pair (1,2): s0→1 beats 2, s1→1 beats 2, s2→2 beats 1.  Inconsistent.
# Pair (1,3): s0→1 beats 3, s1→1 beats 3, s2→1 beats 3.  Consistent.
# Pair (2,3): s0→2 beats 3, s1→3 beats 2, s2→2 beats 3.  Inconsistent.
# Total: 1
if consistent_pairs(3, 3, [[1, 2, 3], [1, 3, 2], [2, 1, 3]]) == 1:
    print('5. success')
else:
    print('5. failure')


