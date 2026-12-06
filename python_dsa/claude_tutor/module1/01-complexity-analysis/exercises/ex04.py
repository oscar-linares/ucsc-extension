"""
Count Consistent Pairs — Level 4

You have K ranking sessions and N cows. sessions[k] is a list of cow IDs ordered
from rank 1 (best) to rank N (worst) in session k. So sessions[k][0] is the top
cow in session k, sessions[k][1] is second, and so on.

Count the number of pairs of cows (x, y) — where x < y — such that the same cow
outranks the other in EVERY session. If cow x beats cow y in some sessions but cow
y beats cow x in others, the pair is NOT consistent and should not be counted.

Approach (two steps):
  Step 1: Build a rank lookup. rank[k][cow_id] = that cow's position (0-indexed)
          in session k. A lower number means a better (higher) rank.
  Step 2: For every pair of cows (x, y), check all K sessions. If x always has a
          lower rank number than y, OR y always has a lower rank number than x,
          the pair is consistent.

Examples:
  count_consistent_pairs([[1, 2], [1, 2]])           → 1
    # cow 1 outranks cow 2 in both sessions — consistent
  count_consistent_pairs([[1, 2], [2, 1]])           → 0
    # cow 1 beats cow 2 in session 0; cow 2 beats cow 1 in session 1 — inconsistent
  count_consistent_pairs([[3,1,2], [1,3,2], [1,2,3]]) → 1
    # cows: 1, 2, 3. Pairs to check: (1,2), (1,3), (2,3)
    # (1,2): session0→rank1=1<rank2=2 ✓, session1→rank1=0<rank2=2 ✓, session2→rank1=0<rank2=1 ✓ → consistent
    # (1,3): session0→rank1=1>rank3=0 ✗ (cow3 beats cow1 in s0), session1→rank1=0<rank3=1 ✓ → inconsistent
    # (2,3): session0→rank2=2>rank3=0 ✗, session1→rank2=2>rank3=1 ✗, session2→rank2=1<rank3=2 ✓ → inconsistent
    # Only pair (1,2) is consistent → 1

Constraints:
  - N <= 12 (number of cows per session)
  - K <= 10 (number of sessions)
  - Cow IDs are integers; the same set of cow IDs appears in every session
  - Expected complexity: O(K * N²) — brute force over all pairs and all sessions
"""


def count_consistent_pairs(sessions: list[list[int]]) -> int:
    # your solution here
    # k = number of sessions
    # data = [cow0_rank, cow1_rank] 

    counter = 0
    # key: session
    # value: dictionary with key: cow_id, value: rank in that session
    rank_dic = {}

    for k, session in enumerate(sessions):
        for rank, cow_id in enumerate(session):
            # if k in rank_dic:
            #     rank_dic[k][cow_id] = rank 
            # else:
            #     rank_dic[k] = {cow_id: rank}
            rank_dic.setdefault(k, {})[cow_id] = rank
    
    # print(rank_dic)

    cow_count = len(rank_dic[0])
    
    for x in range(1, cow_count):
        for y in range(x + 1, cow_count + 1):
            # print('--- pair ---')
            # print(x, y)
            # print('-'*11)
            # x_always = all(rank_dic[k][x] < rank_dic[k][y] for k in rank_dic)
            # y_always = all(rank_dic[k][y] < rank_dic[k][x] for k in rank_dic)
            x_always = True
            y_always = True
            for k, cow_ranks in rank_dic.items():
                # print(cow_ranks[x], cow_ranks[y])
                if cow_ranks[x] < cow_ranks[y]:
                    y_always = False
                else:
                    x_always = False

                # if you have found one session that x < y and one session that y < x
                # you already broke the consistency, so you can stop checking the rest of the sessions for this pair
                if not x_always and not y_always:
                    break
                
            counter += x_always + y_always


    # print(counter)
    return counter 


# --- tests ---
if count_consistent_pairs([[1, 2], [1, 2]]) == 1:
    print('1. success')
else:
    print('1. failure')

if count_consistent_pairs([[1, 2], [2, 1]]) == 0:
    print('2. success')
else:
    print('2. failure')

if count_consistent_pairs([[3, 1, 2], [1, 3, 2], [1, 2, 3]]) == 1:  # edge case: 3-cow, 3-session mix
    print('3. success')
else:
    print('3. failure')

