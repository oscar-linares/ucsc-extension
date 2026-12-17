# Lists and Strings

> **Module 1 · Topic 2**
>
> Prerequisite. [Complexity analysis](../01-complexity-analysis/complexity-analysis.md).

## The Core Idea

Picture a row of labeled compartments. You can grab the contents of a compartment by number, copy a run of compartments, or insert something and move the rest down. A list gives you that same control over ordered values. Strings let you read an ordered sequence of characters, and tuples let you carry a fixed bundle such as an item and its original position.

## 1. Decide which positions you need

If the first two cards of a deck need to move to the back, split the deck into a front packet and a remainder. Put the remainder down first, then the front packet. A slice's right boundary is the cut between cards.

```python
cards = ["A", "B", "C", "D", "E"]
cut_position = 2

front_packet = cards[:cut_position]
rest_of_deck = cards[cut_position:]
rotated_cards = rest_of_deck + front_packet

assert rotated_cards == ["C", "D", "E", "A", "B"]
assert cards[1:4] == ["B", "C", "D"]
assert cards[-1] == "E"
```

| Decision | Operation | Cost |
| --- | --- | --- |
| Read a known position | `items[index]` | O(1) |
| Copy k references from a slice | `items[start:stop]` | O(k) |
| Put an item on the end | `items.append(value)` | O(1) amortized |
| Remove the last item | `items.pop()` | O(1) |
| Insert or remove near the front | `items.insert(index, value)` or `items.pop(index)` | O(n) worst case, because references shift |
| Find, count, or remove by value | `index`, `count`, `remove` | O(n) worst case |
| Reverse the existing list | `items.reverse()` | O(n) |

Use a loop when each addition is a decision you want to see. Once the decision is familiar, a comprehension can express a short transformation or filter on one line.

```python
temperatures = [-2, 3, 0, 5]
above_freezing = []
for temperature in temperatures:
    if temperature > 0:
        above_freezing.append(temperature)

same_selection = [temperature for temperature in temperatures if temperature > 0]
assert above_freezing == same_selection == [3, 5]
```

## 2. Draw a fresh row for every row of a grid

If you mark one seat on a seating chart, a seat in another row should stay as it was. Give each row its own list. Multiplying a list of rows repeats references to the same row. Multiplying a row of immutable zeros is fine because assigning a cell replaces that cell's reference.

```python
rows = 3
columns = 4
seats = []

for row_number in range(rows):
    new_row = [0] * columns
    seats.append(new_row)

seats[0][1] = 1
assert seats[1][1] == 0

occupied = 0
for row_number in range(rows):
    for column_number in range(columns):
        if seats[row_number][column_number] == 1:
            occupied += 1
assert occupied == 1
```

`seats[row_number][column_number]` reads a cell. Once you understand where a new row comes from, `[[0] * columns for _ in range(rows)]` is the same construction in a shorter form.

## 3. Turn short interval descriptions into entries you can compare

A road report says the first three blocks have a speed limit of 25 and the next two have a limit of 35. Give each block its own slot. Then line it up with the speed recorded on that same block.

```python
def expand_runs(runs):
    values_by_position = []

    for run_length, value in runs:
        for position_in_run in range(run_length):
            values_by_position.append(value)

    return values_by_position


limits = expand_runs([(3, 25), (2, 35)])
recorded = expand_runs([(2, 25), (3, 30)])
largest_excess = 0
for position in range(len(limits)):
    excess_here = recorded[position] - limits[position]
    if excess_here > largest_excess:
        largest_excess = excess_here

assert largest_excess == 5
```

The recorded speed first differs from the limit at block index 2, where it is 5 over. This assumes both lists cover the same road. Expansion uses time and space proportional to the number of positions, which is useful when the road is short. If segments include explicit start positions, write to those positions directly so gaps stay where they belong.

## 4. Read characters in order and build a new string in pieces

Think of assembling a sign from loose letters. Cross out any letter that immediately repeats the last letter you kept. Collect the letters first, then put the pieces together in one pass.

```python
def collapse_adjacent_letters(message):
    kept_letters = []

    for letter in message:
        if kept_letters and letter == kept_letters[-1]:
            continue
        kept_letters.append(letter)

    return "".join(kept_letters)


assert collapse_adjacent_letters("aabbaa") == "aba"
```

Strings are immutable. Indexing, slicing, and looping work much like lists. Repeated concatenation can copy the growing prefix many times. Collecting pieces and joining once takes linear time in the total characters and number of pieces.

| Task | Method |
| --- | --- |
| Break a sentence into words | `text.split()` |
| Join words with spaces | `" ".join(words)` |
| Trim surrounding whitespace | `text.strip()` |
| Find a substring's index, or −1 | `text.find(part)` |
| Check an opening or ending | `text.startswith(part)` or `text.endswith(part)` |
| Make a copy with replacements | `text.replace(old, new)` |
| Compare case-insensitively for simple examples | `text.lower()` |

A list of kept characters can also serve as a draft you shorten when its end matches a pattern. After each new character, ask whether the most recent characters complete the pattern.

## 5. Carry related values together

If you rank finish times, attach the original runner number to each time so you can still identify the runner later. A tuple makes a small record you can unpack during a scan. A tuple whose components are hashable can also be a dictionary key.

```python
finish_times = [11, 9, 10]
finish_records = []

for runner_number, finish_time in enumerate(finish_times):
    finish_records.append((finish_time, runner_number))

finish_records.sort()
fastest_time, fastest_runner = finish_records[0]
assert (fastest_time, fastest_runner) == (9, 1)
```

For a small fixed alphabet, list positions can be labels. `ord(letter) - ord("a")` gives a slot from 0 through 25 for a lowercase English letter.

## When to Use This

Use a list when positions matter or when you want to build and edit a sequence. Use a tuple to keep a few fields together. For a string problem, identify which characters must remain in order and where the next decision gets made.

## Worked Examples

### Cut a five-card deck

With cards A through E and a cut of three, hold A, B, and C in one packet. The other packet holds D and E. Put the second packet first to get D, E, A, B, C. Copying all five cards takes time and space proportional to the deck size.

### Dry Runs Before Practice

- Draw the cuts in `cards[1:4]`. Which card sits immediately after the copied packet?
- Trace runs `[(2, "A"), (1, "B")]`. Which position gets `"B"`?
- In `"aabbaa"`, explain why the final `"a"` in the result survives even though the result already starts with `"a"`.

## Quick Reference

Use slices for runs of positions, a fresh list per grid row, a list plus `join` to assemble text, and tuples to carry fields together.
