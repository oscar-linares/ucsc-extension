"""
Consistent Rankings — Level 5 (USACO Bronze caliber)

In K gymnastics sessions, N cows are each ranked from best to worst. You are
given the rankings as a list of sessions, where sessions[i] is a list of N
cow IDs ordered from 1st place to last place in session i.

A pair of cows (a, b) is "consistent" if cow a finishes ahead of cow b in
EVERY session, OR cow b finishes ahead of cow a in EVERY session. Count and
return the total number of consistent pairs.

This is the pattern from USACO Gymnastics (February 2020 Bronze).

Approach:
  1. Build a rank table: rank[session_index][cow_id] = finishing position.
     (Lower position number = better rank: position 0 is 1st place.)
  2. Iterate over all pairs of cows (a, b) with a < b.
  3. For each pair, check across all K sessions whether a always beats b
     (rank_of_a < rank_of_b in every session) or b always beats a.
  4. If either direction is consistent across all sessions, count the pair.

Examples:
  k=2, n=3, sessions=[[1,2,3],[1,2,3]] → 3
    (1 always beats 2, 1 always beats 3, 2 always beats 3 — all 3 pairs consistent)

  k=2, n=3, sessions=[[1,2,3],[2,1,3]] → 2
    (pair (1,2): session 1 has 1 ahead, session 2 has 2 ahead → NOT consistent;
     pair (1,3): 1 ahead of 3 in both → consistent;
     pair (2,3): 2 ahead of 3 in both → consistent)

  k=1, n=2, sessions=[[2,1]] → 1
    (only one pair; cow 2 is always ahead of cow 1)

Constraints:
  - 1 <= n <= 12
  - 1 <= k <= 10
  - Cow IDs are integers; values in sessions are unique per session
  - No imports allowed
"""


def consistent_rankings(k: int, n: int, sessions: list[list[int]]) -> int:
    # your solution here
    # rank table
    # key: session id
    # value: {key: cow_id, value: rank}

    # make rank table
    rank_dict = {}

    for i, session in enumerate(sessions):
        for rank, cow_id in enumerate(session):
            # print('session id:', i)
            # print(cow_id, rank)
            rank_dict.setdefault(i, {})[cow_id] = rank

    counter = 0

    # loop through all cow_id pairs
    for x in range(1, n):
        for y in range(x + 1, n + 1):
            x_beats_y = True
            y_beats_x = True
            # print('==== PAIRS ====')
            # print(x, y)
            for session_id, ranks in rank_dict.items():
                # print('---', session_id, '---')
                if ranks[x] < ranks[y]:
                    x_beats_y = False
                else:
                    y_beats_x = False

                # if you have found one session that x < y and one session that y < x
                # you already broke the consistency, so you can stop checking the rest of the sessions for this pair
                if not x_beats_y and not y_beats_x:
                    break

            # for each session add consitent pair count    
            counter += x_beats_y + y_beats_x

    return counter


# --- tests ---
if consistent_rankings(2, 3, [[1, 2, 3], [1, 2, 3]]) == 3:
    print('1. success')
else:
    print('1. failure')

if consistent_rankings(2, 3, [[1, 2, 3], [2, 1, 3]]) == 2:
    print('2. success')
else:
    print('2. failure')

if consistent_rankings(1, 2, [[2, 1]]) == 1:
    print('3. success')
else:
    print('3. failure')

if consistent_rankings(1, 3, [[3, 1, 2]]) == 3:  # single session: all pairs consistent
    print('4. success')
else:
    print('4. failure')

if (
    consistent_rankings(3, 3, [[1, 2, 3], [2, 3, 1], [3, 1, 2]]) == 0
):  # edge case: no pair is consistent across all 3 sessions
    print('5. success')
else:
    print('5. failure')

