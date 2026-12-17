# Monotonic Stack

> **Module 4 · Topic 2**
>
> Prerequisite. Stacks.

## The Core Idea

People watching the weather want the first warmer day after their own. When a warm day arrives, settle every unanswered request it satisfies. Keep unresolved days in an order that lets you check the latest one first. The temperatures in that pile stay in non-increasing order, which makes it a **monotonic stack**.

## 1. Settle unanswered requests as you scan

Start with temperatures `[70, 68, 72, 71]`. The first day waits for a warmer one. Day 1 also waits because 68 cannot satisfy day 0. At 72, close the request for day 1, then the request for day 0. Day 2 goes onto the stack to wait for something warmer than 72.

| Day | Temperature | Requests settled | Waiting indices after this day |
| --- | --- | --- | --- |
| 0 | 70 | None | 0 |
| 1 | 68 | None | 0, 1 |
| 2 | 72 | Day 1 waits 1 day. Day 0 waits 2 days | 2 |
| 3 | 71 | None | 2, 3 |

The waiting temperatures are ordered from warmest at the bottom to coolest at the top, with ties allowed. If today is too cool to settle the request on top, it is too cool for every request underneath. Whoever gets popped found their first warmer day because every earlier day was already considered.

```python
def warmer_day_gaps(temperatures):
    days_until_warmer = [0] * len(temperatures)
    waiting_days = []

    for today, temperature_today in enumerate(temperatures):
        while waiting_days:
            waiting_day = waiting_days[-1]
            waiting_temperature = temperatures[waiting_day]

            if waiting_temperature >= temperature_today:
                break

            waiting_days.pop()
            days_until_warmer[waiting_day] = today - waiting_day

        waiting_days.append(today)

    return days_until_warmer


assert warmer_day_gaps([70, 68, 72, 71]) == [2, 1, 0, 0]
assert warmer_day_gaps([70, 70, 71]) == [2, 1, 0]
```

Store indices so you can report a distance, a location, or the warmer temperature itself. A plain search to the right for every day can take O(n²), for instance when the days keep getting cooler. Here each day enters once and leaves at most once, so the whole scan takes O(n) time and O(n) extra space.

## 2. Look backward for the nearest blocker

For a stock span, you are counting days back from today through prices at or below today's. A higher price stops you. If today's price is 6 and a previous price of 5 is still on the pile, discard the 5. Today is closer to every future day and is at least as high, so that older price cannot be the nearest higher price again. Drop equal prices too, because a price of 6 does not stop a span for today's 6.

```python
def price_spans(prices):
    spans = []
    possible_blockers = []

    for today, current_price in enumerate(prices):
        while possible_blockers:
            previous_day = possible_blockers[-1]
            if prices[previous_day] > current_price:
                break
            possible_blockers.pop()

        previous_higher_day = -1
        if possible_blockers:
            previous_higher_day = possible_blockers[-1]

        span = today - previous_higher_day
        spans.append(span)
        possible_blockers.append(today)

    return spans


assert price_spans([8, 5, 5, 6, 9]) == [1, 1, 2, 3, 5]
```

At price 6 the 5s have no power to block it. The 8 at day 0 is the nearest higher day, so the span at day 3 is 3. The −1 boundary means the span can reach all the way back to day 0. To get previous greater indices, save `previous_higher_day` instead of the span. The scan is O(n) time and O(n) extra space by the same push-and-pop count.

## 3. Use the same waiting rule in each direction

A line of fence posts may need the distance to the nearest taller post on either side. Looking left to right lets a new taller post settle requests for a taller neighbor to the right. Walking the line in reverse lets a new taller post settle requests for a taller neighbor to the left. Subtract the earlier index from the later index in either pass so the distance is positive.

For heights `[4, 2, 5]`, the right-hand distances are `[2, 1, 0]` and the left-hand distances are `[0, 1, 0]`. Post 2 is one space from 4 on the left and one space from 5 on the right. The two O(n) passes together are O(n).

## When to Use This

| Request | How an answer appears |
| --- | --- |
| Nearest strictly greater to the right | A new greater arrival answers the indices it pops. Equals stay waiting. |
| Nearest strictly greater to the left | After discarding smaller and equal values, the surviving top answers the current index. |
| Nearest greater on both sides | Run the waiting scan from both ends and record distances. |

## Worked Examples

### Mark the first warmer day

On `[66, 65, 69]`, the 65 cannot settle the 66, so both days wait. The 69 settles the 65 first and then the 66. Their waits are 1 and 2 days, respectively. That leaves one unresolved day and a result of `[2, 1, 0]`.

### Dry Runs Before Practice

- Trace the waiting days for `[71, 71, 69, 72]`. Which days does 72 settle?
- For `[8, 5, 5, 6]`, explain why an earlier 5 can be removed when a later 5 arrives in the stock-span scan.
- For `[4, 1, 3]`, find the nearest strictly greater post on both sides of the middle post.

## Quick Reference

For next greater, settle the waiting indices you pop. For previous greater, use the index that survives on top.
