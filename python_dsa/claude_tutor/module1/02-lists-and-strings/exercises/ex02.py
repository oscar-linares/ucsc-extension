"""
Count Vowels — Level 2

Given a string s, count and return the total number of vowel characters it
contains. Both uppercase and lowercase vowels count: a, e, i, o, u, A, E,
I, O, U.

The function must run in O(n) time where n is the length of the string.
You may not use any imports.

Examples:
  count_vowels("Hello World") → 3
  count_vowels("")            → 0
  count_vowels("aeiouAEIOU") → 10
  count_vowels("bcdfg")       → 0

Constraints:
  - s may be empty
  - s may contain any printable characters (letters, digits, punctuation, spaces)
  - Time: O(n)
"""


def count_vowels(s: str) -> int:
    # your solution here
    vowels = ('a', 'e', 'i', 'o', 'u')
    counter = 0

    for char in s:
        if char.lower() in vowels:
            counter += 1
    
    return counter


# --- tests ---
if count_vowels("Hello World") == 3:  # e, o, o
    print('1. success')
else:
    print('1. failure')

if count_vowels("") == 0:  # edge case: empty string
    print('2. success')
else:
    print('2. failure')

if count_vowels("aeiouAEIOU") == 10:  # all ten vowels
    print('3. success')
else:
    print('3. failure')

if count_vowels("bcdfg") == 0:  # no vowels
    print('4. success')
else:
    print('4. failure')

if count_vowels("A") == 1:  # edge case: single uppercase vowel
    print('5. success')
else:
    print('5. failure')

if count_vowels("rhythm") == 0:  # no vowels, common word
    print('6. success')
else:
    print('6. failure')

if count_vowels("Education") == 5:  # E, u, a, i, o
    print('7. success')
else:
    print('7. failure')

