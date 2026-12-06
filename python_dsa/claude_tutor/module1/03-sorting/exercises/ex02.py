"""
Top Scorers — Level 2

Each student is represented as a tuple (name, score). Return the names of the
top k students sorted by score descending. For students with tied scores, their
names should appear in alphabetical order.

Examples:
  top_scorers([("Alice",90),("Bob",85),("Charlie",90),("Diana",80)], k=2)
      → ["Alice", "Charlie"]
  top_scorers([("Zara",100)], k=1) → ["Zara"]
  top_scorers([("A",50),("B",60),("C",55)], k=3) → ["B", "C", "A"]

Constraints:
  - 1 <= k <= len(students)
  - Scores are non-negative integers.
  - Names are non-empty strings.
  - No two students share the same name.
"""


def top_scorers(students: list[tuple], k: int) -> list[str]:
    # your solution here
    students.sort(key=lambda x: (-x[1], x[0]))
    student_names = [name[0] for name in students]
    return student_names[:k]


# --- tests ---

# Tied scores at 90 → alphabetical: "Alice" before "Charlie"
if top_scorers([("Alice", 90), ("Bob", 85), ("Charlie", 90), ("Diana", 80)], k=2) == ["Alice", "Charlie"]:
    print('1. success')
else:
    print('1. failure')

# Single student
if top_scorers([("Zara", 100)], k=1) == ["Zara"]:
    print('2. success')
else:
    print('2. failure')


# All three, descending score: B(60), C(55), A(50)
if top_scorers([("A", 50), ("B", 60), ("C", 55)], k=3) == ["B", "C", "A"]:
    print('3. success')
else:
    print('3. failure')


# k=1 picks the single highest scorer
if top_scorers([("Alice", 90), ("Bob", 85), ("Charlie", 90), ("Diana", 80)], k=1) == ["Alice"]:
    print('4. success')
else:
    print('4. failure')

# All tied — alphabetical order
if top_scorers([("Zoe", 70), ("Amy", 70), ("Mae", 70)], k=2) == ["Amy", "Mae"]:
    print('5. success')
else:
    print('5. failure')


