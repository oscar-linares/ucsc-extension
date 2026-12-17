# Dynamic Programming

> **Module 5 · Concept 2**
>
> Prerequisites. Recursion and the call stack, dictionaries, and 2-D lists.

## The Core Idea

Imagine counting all the ways to climb a staircase when each move covers one or two steps. Several routes leave you with exactly three steps to go. Whichever route got you there, the answer to “how many ways can I climb the last three steps?” is the same. Work it out once and keep the answer.

Dynamic programming (DP) means saving answers to smaller questions and using them to answer larger ones. The **state** tells you which smaller question an answer belongs to.

## 1. Count staircase routes from the last move

To land on step 4, you either took one step from step 3 or jumped two steps from step 2. A route has exactly one last move, so add the two counts. At step 0 there is one way to be where you started. At step 1 there is one possible move.

| Landing step | Routes from one step below | Routes from two steps below | Total |
| --- | --- | --- | --- |
| 0 | Start here | | 1 |
| 1 | 1 | | 1 |
| 2 | 1 | 1 | 2 |
| 3 | 2 | 1 | 3 |
| 4 | 3 | 2 | 5 |

Straight recursion asks for step 2 directly from step 4 and again while answering step 3. The same repeated work occurs throughout the tree. Naive recursion takes exponential time and uses O(n) call stack space for n steps.

### Top-down memoization

Start by asking for the top step. Whenever a smaller answer is ready, write it in a notebook. Check that notebook before working out a step again.

```python
def staircase_routes_memo(top_step):
    saved_ways = {0: 1, 1: 1}

    def ways_to_reach(step):
        if step in saved_ways:
            return saved_ways[step]

        ways_with_one_step_last = ways_to_reach(step - 1)
        ways_with_two_steps_last = ways_to_reach(step - 2)
        total_ways = ways_with_one_step_last + ways_with_two_steps_last
        saved_ways[step] = total_ways
        return total_ways

    return ways_to_reach(top_step)


assert staircase_routes_memo(4) == 5
```

This assumes a nonnegative top step. A dictionary belongs to one call of the outer function. The nested function shares it across its recursive calls. Time and space are O(n), including the call stack.

### Bottom-up tabulation

Write the same notebook entries in order from the ground up. When you reach step 4, the counts for step 3 and step 2 are already on the page.

```python
def staircase_routes_table(top_step):
    if top_step <= 1:
        return 1

    ways_to_reach = [0] * (top_step + 1)
    ways_to_reach[0] = 1
    ways_to_reach[1] = 1

    for step in range(2, top_step + 1):
        ways_with_one_step_last = ways_to_reach[step - 1]
        ways_with_two_steps_last = ways_to_reach[step - 2]
        ways_to_reach[step] = ways_with_one_step_last + ways_with_two_steps_last

    return ways_to_reach[top_step]


assert staircase_routes_table(4) == 5
```

Time and space are O(n). Two saved counts would suffice if memory mattered. The full table lets you see what each step took from its neighbors.

## 2. Give each state a question you can ask out loud

Imagine choosing booths at a fair. Each booth offers a prize, but if you visit a booth you have to leave its neighbors alone. At the current booth, leaving it means keeping the best plan through the previous booth. Visiting means collecting its prize and combining it with the best plan that stops two booths back.

Use `best_total[booth_count]` for “How much can I earn from the first `booth_count` booths?” The empty row of booths is worth 0. This is the same choice as *House Robber*.

```python
def best_fair_prizes(prizes):
    best_total = [0] * (len(prizes) + 1)

    for booth_count in range(1, len(prizes) + 1):
        prize_here = prizes[booth_count - 1]
        total_if_skipped = best_total[booth_count - 1]
        total_if_visited = prize_here

        if booth_count >= 2:
            total_if_visited += best_total[booth_count - 2]

        best_total[booth_count] = max(total_if_skipped, total_if_visited)

    return best_total[len(prizes)]


assert best_fair_prizes([4, 7, 5]) == 9
```

With prizes 4, 7, and 5, leaving the final booth earns 7. Visiting it earns 5 plus 4, for 9. Time and space are O(n).

## 3. Pack a bag with a weight limit

You have one of each item. If an item fits, compare the total value if you pick it up with the total value if you leave it. Pick the item if that gives you more value. Otherwise, leave it.

To calculate the value of picking it up, set aside its weight first. Ask what the **earlier items** can give you with the remaining room, then add the new item's value. To calculate the value of leaving it, give the earlier items the whole weight allowance.

`best_value[item_count][weight_limit]` means “What is the most value I can carry from the first `item_count` items with this weight allowance?” Even for the same set of items, different allowances can produce different answers. With zero items, every allowance gives value 0.

```python
def knapsack_table(items, capacity):
    # Each item is (weight, value).
    best_value = []
    for item_count in range(len(items) + 1):
        best_value.append([0] * (capacity + 1))

    for item_count in range(1, len(items) + 1):
        item_weight, item_value = items[item_count - 1]
        earlier_items = best_value[item_count - 1]
        current_row = best_value[item_count]

        for weight_limit in range(capacity + 1):
            value_if_left = earlier_items[weight_limit]
            chosen_value = value_if_left

            if item_weight <= weight_limit:
                room_left = weight_limit - item_weight
                value_if_picked = item_value + earlier_items[room_left]
                if value_if_picked > value_if_left:
                    chosen_value = value_if_picked

            current_row[weight_limit] = chosen_value

    return best_value[len(items)][capacity]


assert knapsack_table([(2, 4), (3, 5)], 5) == 9
```

| Items available | Room 0 | Room 1 | Room 2 | Room 3 | Room 4 | Room 5 |
| --- | --- | --- | --- | --- | --- | --- |
| None | 0 | 0 | 0 | 0 | 0 | 0 |
| First item only | 0 | 0 | 4 | 4 | 4 | 4 |
| Both items | 0 | 0 | 4 | 5 | 5 | 9 |

At room 5, leaving the second item gives 4. Picking it up leaves room 2 for the first item, which gives 4 more for a total of 9. That choice is specific to the cell. At room 4, picking up the second item leaves room 1, so the total is 5. Filling n item rows with weight allowances 0 through W uses O((n + 1) × (W + 1)) time and space.

### Keep one row by reading yesterday's answers

Picture one shelf of cards, one per weight allowance. Each round you revise the cards for a new item. With a single item of weight 2 and value 4, updating allowance 2 first puts 4 on that card. If you then update allowance 4, you could read that fresh 4 and add another 4. That packs the same physical item twice.

Start with allowance 4 instead. The allowance-2 card still shows the answer from before this item. For a positive-weight item, the card you need is always farther left, so move from right to left. A zero-weight item reads its own cell before writing to it once.

```python
def knapsack_one_row(items, capacity):
    best_value = [0] * (capacity + 1)

    for item_weight, item_value in items:
        for weight_limit in range(capacity, item_weight - 1, -1):
            room_left = weight_limit - item_weight
            value_if_picked = item_value + best_value[room_left]
            value_if_left = best_value[weight_limit]
            best_value[weight_limit] = max(value_if_left, value_if_picked)

    return best_value[capacity]


assert knapsack_one_row([(2, 4)], 4) == 4
assert knapsack_one_row([(2, 4), (3, 5)], 5) == 9
```

Space drops to O(W + 1). Use the full table to understand the decision before tracing the one-row version.

Ask whether a physical item goes back on the shelf after you pick it. With one item of each kind, a freshly updated card would spend that same item twice. A coin-change problem with an unlimited supply can use a freshly updated total on purpose, so that version can fill from left to right. ByteQuest0's 2-D knapsack example can also fill left to right because it always reads the previous row. Compare where each version reads its earlier answer in the [knapsack example](https://github.com/ByteQuest0/Implemention_codes/blob/main/Dynamic%20Programming/knapsack.py) and [coin-change example](https://github.com/ByteQuest0/Implemention_codes/blob/main/Dynamic%20Programming/coin_change.py).

## 4. Ask whether you can make an exact total

Imagine picking price tags that add to an exact budget. For a tag worth 4, every old total can stay as it was or gain 4. If you could make 3 before this tag, now you can make 7 by adding it. Mark totals from right to left so each tag gets used once.

```python
def reachable_totals(amounts, limit):
    can_make = [False] * (limit + 1)
    can_make[0] = True

    for amount in amounts:
        for total in range(limit, amount - 1, -1):
            total_without_this_amount = total - amount
            if can_make[total_without_this_amount]:
                can_make[total] = True

    return can_make


can_make = reachable_totals([3, 4, 5], 9)
assert can_make[9]   # 4 + 5
assert not can_make[6]
```

This is **subset sum** for positive amounts and a nonnegative limit. To split a collection into two piles with the smallest difference, look for the largest reachable total at or below half the overall sum. The other pile gets what remains. Time is O((n + 1) × (limit + 1)), and space is O(limit + 1).

## 5. Count paths on a grid

At each intersection of a street grid, a traveler who moves only right and down could have arrived from the block above or the block on the left. Along the top and left edges there is only one route. At the center of a 3×3 grid the two neighboring counts are both 1, giving 2 ways to get there.

```python
def count_street_routes(rows, columns):
    # The grid has at least one row and one column.
    ways_to_reach = []
    for row in range(rows):
        ways_to_reach.append([1] * columns)

    for row in range(1, rows):
        for column in range(1, columns):
            ways_from_above = ways_to_reach[row - 1][column]
            ways_from_left = ways_to_reach[row][column - 1]
            ways_to_reach[row][column] = ways_from_above + ways_from_left

    return ways_to_reach[rows - 1][columns - 1]


assert count_street_routes(3, 3) == 6
```

Time and space are O(rows × columns). The counts by row are `[1, 1, 1]`, `[1, 2, 3]`, and `[1, 3, 6]`.

## 6. Track where you are and what equipment you brought

On a trail of snowy tiles, a boot has a snow-depth limit and a jump limit. From where you stand, ask two questions. “Which tiles can I land on in these boots?” and “Which later pair of boots could I put on right here?” Knowing the tile alone leaves out both limits. Knowing the boot alone leaves out where you can jump from.

The state `can_stand[boot_index][tile_index]` records whether you can reach that combination. A jump moves right in the same row. A boot change moves to a later row in the same column. Read boot rows in order and tiles from left to right so every move writes to a cell still ahead of you.

```python
def first_boot_that_finishes(snow_depths, boots):
    # Nonempty trail and boot list. Each boot is (depth_limit, jump_limit).
    tile_count = len(snow_depths)
    can_stand = []
    for boot in boots:
        can_stand.append([False] * tile_count)

    starting_depth_limit = boots[0][0]
    if snow_depths[0] <= starting_depth_limit:
        can_stand[0][0] = True

    for boot_index in range(len(boots)):
        depth_limit, jump_limit = boots[boot_index]
        for tile_index in range(tile_count):
            if not can_stand[boot_index][tile_index]:
                continue
            if tile_index == tile_count - 1:
                return boot_index

            last_landing = min(tile_index + jump_limit, tile_count - 1)
            for landing in range(tile_index + 1, last_landing + 1):
                if snow_depths[landing] <= depth_limit:
                    can_stand[boot_index][landing] = True

            for later_boot in range(boot_index + 1, len(boots)):
                later_depth_limit = boots[later_boot][0]
                if snow_depths[tile_index] <= later_depth_limit:
                    can_stand[later_boot][tile_index] = True

    return -1


assert first_boot_that_finishes([0, 3, 0], [(2, 1), (2, 2)]) == 1
```

Boot 0 cannot land on tile 1. You can change into boot 1 at tile 0, then jump straight to tile 2. With B boots, T tiles, and a largest jump J, this version uses O(BT) space and O(BT × (1 + min(J, T) + B)) time.

## When to Use This

- Several histories leave you with the same remaining question. Save that question's answer once.
- A goal can be reached by several distinct final moves. Count the routes under each final move and add them.
- You can pick up or leave each item. Describe what changes if you pick it up and what earlier choices remain.
- You care about reaching an exact sum or a legal position. Write a yes/no question for each state.

## Worked Examples

### Trace the last move onto step 3

There are two ways to step onto step 2, and one way to stand on step 1. Stepping up from 2 gives two routes to step 3. Jumping from 1 adds one. You get three routes to step 3 by adding earlier answers you already know.

### Dry Runs Before Practice

| Try on paper | Start with this question | Check after tracing |
| --- | --- | --- |
| A five-step staircase | Where could my last move have begun? | 8 routes |
| One item of weight 2 and value 4, capacity 4 | What earlier combination can fill the two remaining units? | Value 4 |
| Tags 2, 5, and 8, target 7 | Which earlier total makes 5 useful? | 2 was reachable |
| Snow depths 0, 3, 0 and boot 0 with depth limit 2, jump limit 1 | Which landing is within both limits? | No forward landing in boot 0 |

## Quick Reference

Write the state as a full question. Work out an answer you know immediately. List the decisions or arrivals that could give you the answer for a larger state. Decide whether to add counts, compare totals, or record reachability. Then check that every answer you read is ready when you need it.
