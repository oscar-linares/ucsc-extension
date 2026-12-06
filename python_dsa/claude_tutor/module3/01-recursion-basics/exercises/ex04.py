"""
Recursive Palindrome Check — Level 2

A string is a palindrome if it reads the same forwards and backwards. Decide
this with recursion by peeling one character off EACH end per call:

  - if the first and last characters differ, it is not a palindrome (stop early);
  - otherwise recurse on the middle, s[1:-1];
  - the base case is a string of length 0 or 1, which is always a palindrome.

Return a bool. Treat the string exactly as given (case-sensitive, no filtering).

Examples:
  is_palindrome("racecar") → True
  is_palindrome("hello")   → False
  is_palindrome("")        → True
  is_palindrome("a")       → True
  is_palindrome("abba")    → True
  is_palindrome("abca")    → False

Constraints:
  - 0 <= len(s) <= 1000
  - use recursion (no s == s[::-1], no two-pointer loop)
  - O(n) time, O(n) stack depth
"""


def is_palindrome(s: str) -> bool:
    # your solution here
    # base case
    if len(s) < 2:
      return True
    # exit
    elif s[0] != s[-1]:
      return False
    # take out edges until exit or base case
    else:
       return is_palindrome(s[1:-1])

# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check("1 (odd palindrome)", is_palindrome("racecar"), True)
check("2 (not a palindrome)", is_palindrome("hello"), False)
check("3 (base: empty)", is_palindrome(""), True)
check("4 (base: single)", is_palindrome("a"), True)
check("5 (even palindrome)", is_palindrome("abba"), True)
check("6 (near miss)", is_palindrome("abca"), False)
