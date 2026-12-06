"""
Most Frequent Character — Level 4

Given a non-empty list of words (all lowercase letters), return the character
that appears most frequently across ALL words combined. If multiple characters
share the highest frequency, return the alphabetically smallest one.

You must count character frequencies using a list of 26 integers — one slot
per letter — rather than a dictionary. Use `ord(ch) - ord('a')` to map a
character to its slot index (e.g. 'a' → 0, 'b' → 1, ..., 'z' → 25).

Examples:
  most_frequent_char(["hello", "world"]) → 'l'
    (h=1, e=1, l=3, o=2, w=1, r=1, d=1 — 'l' wins with 3)

  most_frequent_char(["aab", "b"])       → 'a'
    (a=2, b=2 — tie broken alphabetically: 'a' < 'b')

  most_frequent_char(["z"])              → 'z'

Constraints:
  - words is non-empty
  - All characters are lowercase ASCII letters (a–z)
  - No imports allowed
  - No dicts or sets allowed — use a list of 26 integers for frequency counting
  - Time: O(total characters across all words)
"""


def most_frequent_char(words: list[str]) -> str:
    # your solution here
    letters_freque = [0] * 26
    for word in words:
        for ch in word:
            word_index = ord(ch) - ord('a')
            letters_freque[word_index] += 1

    # return the index of with the highest value
    # index will return the first occurance of a value
    max_index = letters_freque.index(max(letters_freque))
    return chr(max_index + ord('a'))

# --- tests ---
if most_frequent_char(["hello", "world"]) == "l":  # l appears 3 times
    print('1. success')
else:
    print('1. failure')

if most_frequent_char(["aab", "b"]) == "a":  # tie: a=2, b=2 → 'a' wins
    print('2. success')
else:
    print('2. failure')

if most_frequent_char(["z"]) == "z":  # edge case: single character
    print('3. success')
else:
    print('3. failure')

if most_frequent_char(["abc"]) == "a":  # tie a=b=c=1 → 'a' wins alphabetically
    print('4. success')
else:
    print('4. failure')

if most_frequent_char(["zzzz", "az"]) == "z":  # z=5, a=1 → 'z' wins
    print('5. success')
else:
    print('5. failure')

if most_frequent_char(["a", "a", "b"]) == "a":  # a=2, b=1
    print('6. success')
else:
    print('6. failure')

