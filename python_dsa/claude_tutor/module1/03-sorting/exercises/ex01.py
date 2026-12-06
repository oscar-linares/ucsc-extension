"""
Sort by Length — Level 1

Given a list of words, return a NEW list sorted by word length, shortest first.
For words that have the same length, preserve their original relative order
(do not sort them alphabetically — stability should do the work for you).

Examples:
  sort_by_length(["banana", "fig", "apple", "kiwi"]) → ["fig", "kiwi", "apple", "banana"]
  sort_by_length([]) → []
  sort_by_length(["a", "a", "a"]) → ["a", "a", "a"]

Constraints:
  - Return a new list; do not modify the input.
  - Word lengths may range from 1 to 50 characters.
  - The list may contain duplicate words.
"""


def sort_by_length(words: list[str]) -> list[str]:
    # your solution here
    return sorted(words, key=len)


# --- tests ---
if sort_by_length(["banana", "fig", "apple", "kiwi"]) == ["fig", "kiwi", "apple", "banana"]:
    print('1. success')
else:
    print('1. failure')

if sort_by_length([]) == []:
    print('2. success')
else:
    print('2. failure')

if sort_by_length(["a", "a", "a"]) == ["a", "a", "a"]:
    print('3. success')
else:
    print('3. failure')

if sort_by_length(["cat", "dog", "ox"]) == ["ox", "cat", "dog"]:
    print('4. success')
else:
    print('4. failure')

# "hi"(2), "hey"(3), "hello"(5), "howdy"(5) — "hello" before "howdy" (original order preserved)
if sort_by_length(["hello", "hi", "hey", "howdy"]) == ["hi", "hey", "hello", "howdy"]:
    print('5. success')
else:
    print('5. failure')


# Verify original is unchanged
original = ["banana", "fig"]
_ = sort_by_length(original)
if original == ["banana", "fig"]:  # must not modify the input list
    print('6. success')
else:
    print('6. failure')


# Stability: "cat" and "dog" both have length 3; "cat" comes first in input, so it stays first
if sort_by_length(["cat", "dog", "ox"]) == ["ox", "cat", "dog"]:
    print('7. success')
else:
    print('7. failure')


