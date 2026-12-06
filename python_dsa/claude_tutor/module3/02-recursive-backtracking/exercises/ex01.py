"""
All Strings Over an Alphabet — Level 1

Given a length n and an alphabet (a string of distinct characters), return a list
of EVERY string of length n formed from those characters, with repetition
allowed. This generalizes "all binary strings" to any alphabet.

Return the strings in the natural backtracking order: try the characters of
`alphabet` in the given order at every position (so with alphabet "01" you get
"00", "01", "10", "11"). For n == 0 there is exactly one string, the empty
string "".

Use the choose / recurse / unchoose ritual: append a character, recurse to fill
the rest, then pop it before trying the next character.

Examples:
  all_strings(2, "01")  → ['00', '01', '10', '11']
  all_strings(2, "ab")  → ['aa', 'ab', 'ba', 'bb']
  all_strings(1, "abc") → ['a', 'b', 'c']
  all_strings(0, "ab")  → ['']

Constraints:
  - 0 <= n <= 8, 1 <= len(alphabet) <= 6
  - use recursive backtracking
"""


def all_strings(n: int, alphabet: str) -> list[str]:
    # your solution here
    pass


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check("1 (binary, n=2)", all_strings(2, "01"), ["00", "01", "10", "11"])
check("2 (ab, n=2)", all_strings(2, "ab"), ["aa", "ab", "ba", "bb"])
check("3 (n=1)", all_strings(1, "abc"), ["a", "b", "c"])
check("4 (edge: n=0)", all_strings(0, "ab"), [""])
check("5 (ab, n=3)", all_strings(3, "ab"),
      ["aaa", "aab", "aba", "abb", "baa", "bab", "bba", "bbb"])
