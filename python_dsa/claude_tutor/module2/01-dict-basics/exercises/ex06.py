"""
Second Lowest Producer — Level 5

You are given a list of milk records, each a tuple (cow_name, gallons). A cow may
appear in several records; her production is the SUM of her records. Cows that
never appear are not considered at all.

Among the cows' total productions, find the SECOND SMALLEST DISTINCT total.
("Distinct" means duplicate totals count once: totals of 3, 3, 8 have distinct
values [3, 8], so the second smallest distinct total is 8.) If there is only one
distinct total in the whole farm, use that single smallest total instead.

Return the name of the cow that produced exactly that target total. If more than
one cow is tied at the target total, return the string "Tie".

This mirrors the USACO "Why Did the Cow Cross the Road III / Not Last" pattern:
build a name→total map, invert it into a total→[names] map, sort the distinct
totals, and read off the rank you need — watching the single-distinct edge case.

Examples:
  second_lowest_producer([('Bessie', 5), ('Elsie', 3), ('Daisy', 8), ('Bessie', 2)])
      → 'Bessie'   # totals: Bessie 7, Elsie 3, Daisy 8 → distinct [3,7,8], 2nd is 7 → Bessie
  second_lowest_producer([('A', 1), ('B', 1), ('C', 5)])
      → 'C'        # totals A1 B1 C5 → distinct [1,5], 2nd is 5 → only C
  second_lowest_producer([('A', 1), ('B', 2), ('C', 2)])
      → 'Tie'      # distinct [1,2], 2nd is 2 → B and C tie
  second_lowest_producer([('A', 4), ('A', 1)])
      → 'A'        # A totals 5, only one distinct total → use it → A
  second_lowest_producer([('X', 3), ('Y', 3), ('Z', 3)])
      → 'Tie'      # all total 3, one distinct total → X, Y, Z tie

Constraints:
  - 1 <= len(records) <= 10_000, at least one cow appears
  - gallons are non-negative integers
  - O(n log n) time (dominated by sorting the distinct totals)
"""


def second_lowest_producer(records: list[tuple[str, int]]) -> str:
    # your solution here
    # build name → total map
    milk_totals = {}
    totals_to_cows = {}

    for cow, milk in records:
        # cow key exists add value
        # else insert value
        milk_totals[cow] = milk_totals.get(cow, 0) + milk

    
    sorted_milk_totals = sorted(set(milk_totals.values()))
    if len(sorted_milk_totals) == 1:
        milk_key = sorted_milk_totals[0]
    else:
        milk_key = sorted_milk_totals[1]
   
    for cow, milk_total in milk_totals.items():
        totals_to_cows.setdefault(milk_total, []).append(cow)

    target_cows = totals_to_cows[milk_key]
    if len(target_cows) == 1:
        return target_cows[0]
    else:
        return "Tie"


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check("1", second_lowest_producer([("Bessie", 5), ("Elsie", 3), ("Daisy", 8), ("Bessie", 2)]), "Bessie")
check("2 (second smallest single)", second_lowest_producer([("A", 1), ("B", 1), ("C", 5)]), "C")
check("3 (tie at target)", second_lowest_producer([("A", 1), ("B", 2), ("C", 2)]), "Tie")
check("4 (one distinct total, single cow)", second_lowest_producer([("A", 4), ("A", 1)]), "A")
check("5 (one distinct total, tie)", second_lowest_producer([("X", 3), ("Y", 3), ("Z", 3)]), "Tie")
