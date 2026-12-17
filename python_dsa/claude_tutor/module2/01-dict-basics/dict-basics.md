# Dict Basics

## The Core Idea

At check-in, imagine a separate envelope for each guest. To add a meal voucher, find the envelope labeled with their name. To find out what they have later, open that same envelope. A dictionary associates a **key**, such as a name, with a **value**, such as a voucher count or a list of meals.

## 1. Find the right envelope

A hash table calculates a hash from the key to help locate where to look. Different keys can lead to the same place. Python handles these **collisions** and compares keys to identify the correct entry. For ordinary keys with well-distributed hashes, looking up and updating entries take O(1) average time. Many collisions can make a lookup O(n).

Strings, integers, and tuples of hashable values are common keys. Use a tuple such as `(row, column)` when both coordinates identify the envelope.

```python
meal_counts = {"Ana": 2, "Bo": 1}
meal_counts["Bo"] = 3

assert meal_counts["Bo"] == 3
assert "Cy" not in meal_counts
assert meal_counts.get("Cy", 0) == 0
assert "Cy" not in meal_counts
```

Square brackets require an existing key when reading. `get` can supply a fallback without creating an entry. Assignment creates or replaces an entry. To build a dictionary from pairs, `dict([("Ana", 2), ("Bo", 1)])` gives the same starting records.

## 2. Keep a running tally

Suppose an organizer receives a stream of donations, one receipt at a time. Find the donor's previous total. If this is the first receipt, start from zero. Add the new receipt and put the updated total back under the donor's name.

```python
def donation_totals(receipts):
    total_by_donor = {}

    for donor, amount in receipts:
        previous_total = total_by_donor.get(donor, 0)
        new_total = previous_total + amount
        total_by_donor[donor] = new_total

    return total_by_donor


assert donation_totals([("Ana", 3), ("Bo", 5), ("Ana", 4)]) == {"Ana": 7, "Bo": 5}
```

Ana's tally goes from 0 to 3 to 7. To count receipts instead, add 1 each time. A single pass uses O(n) expected time and O(k) space for k distinct donors.

### Decide what order a follow-up question needs

If you want the first registration that appears only once, finish counting all registrations first. Go back to the original list and walk the queue from its head until you find one whose tally is 1. On `["Ana", "Bo", "Ana", "Cy"]`, you pass Ana and pick Bo. A dictionary iterates in key insertion order. Scanning the queue makes the order required by this question visible.

| You need | Iterate over |
| --- | --- |
| Envelope labels | `records` or `records.keys()` |
| Contents alone | `records.values()` |
| Each label with its contents | `records.items()` |

## 3. Give each group a folder

To file receipts by donor, a total is no longer enough. Give each donor a list of their individual receipts. Create their folder the first time you see their name, then add the receipt.

```python
def file_receipts(receipts):
    receipts_by_donor = {}

    for donor, amount in receipts:
        if donor not in receipts_by_donor:
            receipts_by_donor[donor] = []

        donor_folder = receipts_by_donor[donor]
        donor_folder.append(amount)

    return receipts_by_donor


assert file_receipts([("Ana", 3), ("Bo", 5), ("Ana", 4)]) == {"Ana": [3, 4], "Bo": [5]}
```

A lookup with `setdefault(donor, [])` creates an empty list when the key is new and returns the existing list otherwise. A `defaultdict(list)` creates that list for you when you first read a missing key through square brackets. `Counter` builds tallies when the entire question is “how many of each?”

```python
from collections import Counter, defaultdict

registrations = ["Ana", "Bo", "Ana"]
counts = Counter(registrations)
assert counts.most_common(1) == [("Ana", 2)]

by_team = defaultdict(list)
for team, guest in [("red", "Ana"), ("blue", "Bo"), ("red", "Cy")]:
    team_roster = by_team[team]
    team_roster.append(guest)
assert by_team["red"] == ["Ana", "Cy"]
```

For group anagrams, the folder label can be the sorted letters of the word. All words using the same letters in the same quantities land in that folder.

## 4. Keep the information the next question needs

A delivery driver wants to know how long it has been since they last stood at a corner. Keep the latest recorded time at each coordinate. Read the old time before replacing it. If a corner was visited at times 2, 5, and 8, the last gap is 3 because the record was updated to 5 after the second visit.

A leaderboard may start with names pointing to scores. To walk the distinct scores in order and see everyone tied at each score, turn each score into a folder and file names under it.

```python
score_by_name = {"Ana": 7, "Bo": 3, "Cy": 7}
names_by_score = {}

for name, score in score_by_name.items():
    if score not in names_by_score:
        names_by_score[score] = []
    names_by_score[score].append(name)

assert sorted(names_by_score) == [3, 7]
assert names_by_score[7] == ["Ana", "Cy"]
```

## When to Use This

Look for a question you can phrase as “what do I know about this name, label, or position?” Choose the key to identify the thing and the value to answer the next question. A value can be a count, a running total, a previous time, or a complete group.

## Worked Examples

### Keep a running total

Rae gives 5, Kim gives 2, and Rae gives 3 more. The envelopes finish at Rae 8 and Kim 2. Rae's second receipt needs the 5 already in Rae's envelope. To keep the original receipts, put [5, 3] in the envelope instead.

### Dry Runs Before Practice

- On receipts `[("Ana", 2), ("Bo", 4), ("Ana", 1)]`, show the total by name after each receipt.
- For words `["tap", "pat", "tea"]`, write the folder label and contents for each group.
- If two people tie at the second-lowest distinct score, what needs to be in that score's folder?

## Quick Reference

Choose the label for the key. Store a count for “how many,” a running total for “how much,” or a list for “which ones.”
