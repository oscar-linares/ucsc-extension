"""
Group Anagrams — Level 4

Two words are anagrams if one can be formed by rearranging the letters of the
other (e.g., 'eat' and 'tea'). Given a list of lowercase words, group the
anagrams together.

Return a list of groups. Each group is a list of words that are anagrams of one
another, in the order they appear in the input. The groups themselves are
ordered by the first appearance of any word belonging to that group.

The key idea (the bridge to harder dict problems): you cannot use a word
directly as the grouping key, because anagrams look different. You must build a
CANONICAL key that is identical for all anagrams — e.g., the word's letters in
sorted order. Use that derived key in your dictionary.

Examples:
  group_anagrams(['eat', 'tea', 'tan', 'ate', 'nat', 'bat'])
      → [['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]
  group_anagrams([])            → []
  group_anagrams(['abc'])       → [['abc']]
  group_anagrams(['ab', 'ba', 'ab']) → [['ab', 'ba', 'ab']]

Constraints:
  - len(words) <= 5_000, each word <= 20 lowercase letters
  - preserve input order within each group and across groups (by first appearance)
  - O(n * k log k) time, where k is the max word length
"""


def group_anagrams(words: list[str]) -> list[list[str]]:
    # your solution here
    anagrams = {}
    
    for word in words:
        word_key = tuple(sorted(list(word)))
        anagrams.setdefault(word_key, []).append(word)

    return list(anagrams.values())


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check("1", group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"]),
      [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]])
check("2 (edge: empty)", group_anagrams([]), [])
check("3 (edge: single)", group_anagrams(["abc"]), [["abc"]])
check("4 (dup words)", group_anagrams(["ab", "ba", "ab"]), [["ab", "ba", "ab"]])
