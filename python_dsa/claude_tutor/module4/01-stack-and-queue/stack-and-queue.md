# Stack and Queue

> **Module 4 · Topic 1**
>
> Prerequisites. Lists, dictionaries, and flood fill.

## The Core Idea

Take dishes from a stack and the last one put down comes off first. Serve people in a line and the first one to arrive goes first. The problem decides which order you need.

## 1. A stack remembers what you must come back to first

An undo history takes back the most recent edit first. For a stack in Python, put a new entry on the end with `append` and take the most recent entry with `pop()`. Both take amortized O(1) time. The top is `stack[-1]`.

### Match the most recent open bracket

Imagine nesting boxes. The box you opened most recently must close before the box around it. Keep the open brackets in that order. On a closing bracket, inspect the opener at the top and check whether it belongs to that closer.

```python
def brackets_match(brackets):
    opener_for = {")": "(", "]": "[", "}": "{"}
    still_open = []

    for bracket in brackets:
        if bracket in "([{":
            still_open.append(bracket)
            continue

        if not still_open:
            return False

        latest_opener = still_open.pop()
        if latest_opener != opener_for[bracket]:
            return False

    return len(still_open) == 0


assert brackets_match("([])")
assert not brackets_match("([)]")
assert not brackets_match("(()")
```

This example assumes all characters are brackets. In `"([)]"`, the `")"` tries to close an outer box while the square one is still open. In `"(()"`, the last check finds an unclosed box. With one bracket type you only need an open count. With multiple types, the order of the unfinished openers matters. The stack version uses O(n) time and space.

### Combine the two most recent values in postfix notation

Postfix instructions put the operation after its inputs. Think of numbers as slips ready on your desk. When you see an operator, take the two most recently completed slips, calculate the result, and put it back for later operations. The slip picked up first is the right operand, which matters for subtraction.

```python
def evaluate_postfix(tokens):
    # Valid integer expression using +, -, and *.
    values = []

    for token in tokens:
        if token in ("+", "-", "*"):
            right_operand = values.pop()
            left_operand = values.pop()

            if token == "+":
                result = left_operand + right_operand
            elif token == "-":
                result = left_operand - right_operand
            else:
                result = left_operand * right_operand

            values.append(result)
        else:
            values.append(int(token))

    return values.pop()


assert evaluate_postfix(["8", "3", "-", "2", "*"]) == 10
```

For 8, 3, −, the first slip picked up is 3. You compute 8 − 3, then multiply the resulting 5 by 2. The stack takes O(n) space in the worst case. Processing n tokens takes O(n) stack operations.

## 2. A queue remembers who has waited longest

Imagine a relay game. The person in front takes a turn, then either leaves or walks to the back. A `deque` lets you remove from the front with `popleft` and add to the back with `append` in O(1) time. Using `list.pop(0)` would shift everyone left one slot.

```python
from collections import deque

waiting = deque(["Ana", "Bo", "Cy"])
first_player = waiting.popleft()
waiting.append(first_player)
next_player = waiting.popleft()

assert first_player == "Ana"
assert next_player == "Bo"
assert list(waiting) == ["Cy", "Ana"]
```

For an elimination circle, move each player who survives the current count to the back and remove the player who lands on the elimination count. `waiting.rotate(-1)` moves the front entry to the back in one operation.

## 3. Explore in order of discovery

You are mapping a rail network starting from one station. Put the newly discovered neighbors in a line. Process the stations you already promised to inspect before adding more work. As soon as you promise to inspect a station, mark it so two routes cannot schedule it twice.

```python
from collections import deque


def connected_stations(routes, origin):
    # routes contains each station, with outgoing connections.
    pending = deque([origin])
    discovered = {origin}

    while pending:
        station = pending.popleft()
        for next_station in routes[station]:
            if next_station not in discovered:
                discovered.add(next_station)
                pending.append(next_station)

    return discovered


routes = {"A": ["B", "C"], "B": ["D"], "C": ["D"], "D": []}
assert connected_stations(routes, "A") == {"A", "B", "C", "D"}
```

A schedules B and C. B schedules D. C sees D already scheduled. The queue visits stations in order of distance measured in number of links. A traversal takes O(V + E) time and O(V) extra space.

## When to Use This

| Human decision | Structure |
| --- | --- |
| Undo the last action or close the newest open bracket | Stack |
| Serve the first arrival or rotate players through turns | Queue |
| Explore all one-link destinations before two-link destinations | Queue for BFS |

## Worked Examples

### Open and close two nested boxes

For `"([])"`, the stack holds the round opener and then the square opener. The square closer takes the square opener off the top. The remaining round closer matches what is left. Four bracket checks leave an empty stack.

### Dry Runs Before Practice

- For `"([{}])"`, draw the stack after the third opening bracket and after the first closer.
- In the postfix expression `8 3 - 2 *`, which number is on top at subtraction time?
- Trace the station queue after processing A, then B, then C. Which step first marks D?

## Quick Reference

A list stack retrieves the latest arrival with `pop()`. A deque queue retrieves the earliest with `popleft()`.
