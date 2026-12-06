"""
Max Overspeed — Level 3

Bessie is driving along a 100-mile road. The road's speed limits are given
as a list of (length, speed_limit) tuples that together cover exactly 100
miles. Bessie's actual speeds are given as a second list of (length, speed)
tuples that also cover exactly 100 miles.

Return the maximum amount by which Bessie exceeded the speed limit at any
single mile marker. If Bessie never exceeded the speed limit, return 0.

This is the core pattern from USACO Speeding (December 2015 Bronze).

Examples:
  speed_segments=[(40, 75), (60, 35)],
  actual_segments=[(60, 40), (20, 85), (20, 10)]
  → 50
    (miles 60–79: limit=35, actual=85, difference=50)

  speed_segments=[(100, 65)],
  actual_segments=[(100, 40)]
  → 0  (Bessie never exceeds the limit)

  speed_segments=[(50, 30), (50, 60)],
  actual_segments=[(100, 45)]
  → 15 (miles 0–49: limit=30, actual=45, difference=15)

Constraints:
  - Both segment lists cover exactly 100 miles total
  - All lengths and speeds are positive integers
  - Approach: expand both segment lists into flat arrays of length 100, then scan
"""


def max_overspeed(
    speed_segments: list[tuple], actual_segments: list[tuple]
) -> int:
    # your solution here
    speed_limit_ls = [999] * 100
    speed_actual_ls = [0] * 100

    start_index = 0
    for segment in speed_segments:
        length = segment[0]
        speed = segment[1]
        speed_limit_ls[start_index:(start_index + length)] = [speed] * length
        start_index += length

    start_index = 0
    for segment in actual_segments:
        length = segment[0]
        speed = segment[1]
        speed_actual_ls[start_index:(start_index + length)] = [speed] * length
        start_index += length

    max_over = 0
    # print(speed_actual_ls)
    # print(speed_limit_ls)

    for i in range(100):
        speed_diff = speed_actual_ls[i] - speed_limit_ls[i]

        if speed_diff > max_over:
            max_over = speed_diff

    return max(0, max_over)


# --- tests ---
if (
    max_overspeed(
        [(40, 75), (60, 35)],
        [(60, 40), (20, 85), (20, 10)],
    )
    == 50
):
    print('1. success')
else:
    print('1. failure')

if (
    max_overspeed(
        [(100, 65)],
        [(100, 40)],
    )
    == 0
):  # edge case: always under limit
    print('2. success')
else:
    print('2. failure')

if (
    max_overspeed(
        [(50, 30), (50, 60)],
        [(100, 45)],
    )
    == 15
):  # overspeed only in first half
    print('3. success')
else:
    print('3. failure')

if (
    max_overspeed(
        [(100, 50)],
        [(100, 50)],
    )
    == 0
):  # edge case: exactly at the limit everywhere
    print('4. success')
else:
    print('4. failure')

