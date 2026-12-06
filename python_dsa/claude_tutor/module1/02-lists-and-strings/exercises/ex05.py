"""
Censor — Level 5 (USACO Bronze caliber)

Given two strings s and t, repeatedly remove the first occurrence of t from s
until t no longer appears anywhere in s. Return the final result.

This is the pattern from USACO Censor (December 2015 Bronze).

The naive approach — `while t in s: s = s.replace(t, '', 1)` — is correct
but O(n²) in total because each replacement scans and copies the whole string.

The efficient approach uses a result list:
  - Process s one character at a time, appending each character to a list.
  - After every append, check whether the last len(t) characters of the list
    equal t (using a slice comparison).
  - If they do, remove those len(t) characters from the end of the list.
  - At the end, join the list into the final string.

This runs in O(n) total because each character is appended at most once and
removed at most once.

Implement the efficient O(n) approach.

Examples:
  censor("abcabc", "abc") → ""
    (remove "abc" at 0 → "abc"; remove "abc" at 0 → "")

  censor("aabc", "abc")   → "a"
    (remove "abc" at 1 → "a"; "a" contains no "abc")

  censor("hellohello", "hello") → ""
    (remove "hello" at 0 → "hello"; remove "hello" at 0 → "")

  censor("abccba", "abccba") → ""

  censor("aababc", "ab")   → "ac"
    (first "ab" at index 1 → "a" + "abc" = "aabc";
     first "ab" at index 1 → "a" + "c"  = "ac")

Constraints:
  - 1 <= len(t) <= len(s) <= 10^5
  - Both strings contain only lowercase ASCII letters
  - Implement the efficient O(n) list-based approach, not the naive approach
"""


def censor(s: str, t: str) -> str:
    # your solution here

    len_t = len(t)

    char_ls = []
    for char in s:
        char_ls.append(char)
        # grab the last len(t) elements in the list and check if it equals t
        if ''.join(char_ls[-len_t:]) == t:
            char_ls = char_ls[:-len_t]
        

    return ''.join(char_ls)


# --- tests ---
if censor("abcabc", "abc") == "":
    print('1. success')
else:
    print('1. failure')

if censor("aabc", "abc") == "a":
    print('2. success')
else:
    print('2. failure')

if censor("hellohello", "hello") == "":
    print('3. success')
else:
    print('3. failure')

if censor("abccba", "abccba") == "":
    print('4. success')
else:
    print('4. failure')

if censor("aababc", "ab") == "ac":
    print('5. success')
else:
    print('5. failure')

if censor("xyz", "abc") == "xyz":  # edge case: t never appears in s
    print('6. success')
else:
    print('6. failure')

if censor("aaaa", "aa") == "":  # overlapping removal: "aaaa"→"aa"→""
    print('7. success')
else:
    print('7. failure')

if censor("abab", "ab") == "":  # "abab" → "ab" → ""
    print('8. success')
else:
    print('8. failure')

