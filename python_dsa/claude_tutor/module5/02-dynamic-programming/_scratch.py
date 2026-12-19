
tiles = [0, 3, 3, 1, 5, 0]
boots = [(3, 1), (1, 2)]

def can_reach_end(tiles, boots):
    # tiles[t] = snow depth; boots[b] = (depth_tolerance, max_step)
    N, B = len(tiles), len(boots)
    dp = [[False] * N for _ in range(B)]  # One row of tile checkboxes per boot.
    dp[0][0] = True  # Start on the first tile wearing the first pair.
    for b in range(B):
        depth, step = boots[b]
        for t in range(N):
            if not dp[b][t] or tiles[t] > depth:       # unreachable, or boot can't stand here
                continue
            for nxt in range(t + 1, min(N, t + step + 1)):   # move 1: step forward
                if tiles[nxt] <= depth:
                    dp[b][nxt] = True
            for nb in range(b + 1, B):                        # move 2: switch to a later boot
                if boots[nb][0] >= tiles[t]:
                    dp[nb][t] = True                          # now reachable with the new boot
    return any(dp[b][N - 1] for b in range(B))

can_reach_end(tiles, boots)