# Recursion Basics

> **Module 3 · Topic 1**
>
> Prerequisites. Complexity, lists and strings, dictionaries and sets.

## The Core Idea

You have a stack of donation envelopes. Open the top one, then ask for the total in the remaining stack. Once that smaller total comes back, add the donation from the envelope still in your hand. Recursion uses the same rule on a smaller problem and has an answer ready when there is nothing left to delegate.

## 1. Decide when the job ends and what gets smaller

To count the price of n identical tickets, keep the price of one ticket and ask for the cost of the remaining n − 1. With zero tickets the answer is 0. That directly known answer is the **base case**. The part that asks for a smaller answer is the **recursive case**.

```python
def ticket_cost(ticket_count, price_per_ticket):
    if ticket_count == 0:
        return 0

    remaining_tickets = ticket_count - 1
    cost_of_remaining = ticket_cost(remaining_tickets, price_per_ticket)
    return price_per_ticket + cost_of_remaining


assert ticket_cost(3, 4) == 12
```

This assumes a nonnegative ticket count. At the base case the stack has one frame for each of 3, 2, 1, and 0 tickets. A **frame** holds the local variables and the place where that call will resume. When zero returns 0, the waiting calls return 4, then 8, then 12. This uses O(n) time and O(n) stack space. For multiplying by a fixed price, ordinary multiplication can answer directly. The example makes the waiting steps visible.

### Choose a smaller problem that keeps the same shape

| Original task | Smallest answer you know | Smaller question |
| --- | --- | --- |
| Multiply all integers from 1 through n | With zero factors the product is 1 | What is the product through n − 1? |
| Compute a nonnegative integer power | With zero copies the product is 1 | What is the product with one fewer copy of the base? |
| Add the digits of a nonnegative integer | Zero has digit sum 0 | What is the sum after removing the final digit? |
| Check whether a word reads the same both ways | Zero or one letter always matches | Once the ends match, does the inside match? |

```python
def add_digits(number):
    if number == 0:
        return 0

    digits_before_last, last_digit = divmod(number, 10)
    earlier_sum = add_digits(digits_before_last)
    return earlier_sum + last_digit


assert add_digits(407) == 11
```

For 407, set aside 7 and ask about 40. Then set aside 0 and ask about 4. The return values combine those digits. Keeping two indices for a palindrome lets you move inward while reusing the same string. Copying a shorter slice at each call adds repeated copying.

## 2. Let each possible first move have its own branch

At a trail junction, ask how many routes finish if you start downhill, then how many finish if you start uphill. Add the counts because each route has one first turn. If you start at the destination there is one route that makes no more moves. If a branch reaches a dead end there are zero routes from there.

```python
def ways_to_pay(remaining_amount):
    # Use ordered sequences of 1-unit and 2-unit stamps.
    if remaining_amount == 0:
        return 1
    if remaining_amount < 0:
        return 0

    ways_after_one = ways_to_pay(remaining_amount - 1)
    ways_after_two = ways_to_pay(remaining_amount - 2)
    return ways_after_one + ways_after_two


assert ways_to_pay(3) == 3
```

The three stamp sequences are 1+1+1, 1+2, and 2+1. This is **tree recursion** because each unfinished question makes two smaller calls. The number of calls grows exponentially, while the longest chain of waiting calls is linear. Notice how the remaining amount 1 comes up more than once. Module 5 uses that observation to save work.

## 3. Count paths with a separate question at each square

On a grid, from any open square you can try heading right or down. A wall or a move off the board contributes zero. Reaching the finish contributes one. Ask each legal direction how many finishes it can produce.

```python
def routes_through_map(trail_map):
    # The rectangular map has at least one row and column.
    row_count = len(trail_map)
    column_count = len(trail_map[0])

    def routes_from(row, column):
        if row == row_count or column == column_count:
            return 0
        if trail_map[row][column] == "#":
            return 0
        if row == row_count - 1 and column == column_count - 1:
            return 1

        routes_to_the_right = routes_from(row, column + 1)
        routes_downward = routes_from(row + 1, column)
        return routes_to_the_right + routes_downward

    return routes_from(0, 0)


assert routes_through_map(["...", ".#.", "..."]) == 2
```

The wall at the center leaves a route along the top and right edges, and another along the left and bottom edges. The finish check comes after the wall check so a blocked finish contributes zero. If you can jump farther than one square, each allowed landing is another first choice.

## When to Use This

Look for a smaller question with the same rules. Before coding, write the simplest answer you know, how each call gets closer to it, and what you do when a smaller answer comes back. Deep recursion can hit Python's recursion limit, even when the total work is linear.

## Worked Examples

### Unwind the digit sum of 52

Hold 2 while you ask for the total of the earlier digits. The next call holds 5 and asks about 0. The zero call returns 0, then the next two calls return 5 and 7. There is one waiting frame per digit, so time and stack space grow with the number of digits.

### Dry Runs Before Practice

- Trace what each call holds while computing the digit sum of 203. Read the returns in the order they happen.
- List the first moves for amount 3 and find every place the remaining amount becomes 1.
- Block the destination in the grid example. Which check decides its contribution?

## Quick Reference

Know the base answer, choose a smaller question, and explain what each frame does with the answer it receives.
