"""
Milk Visits — Level 5 (Silver)

There are n farms numbered 1..n connected by n-1 roads that form a TREE (every
pair of farms is joined by exactly one simple path). Each farm has one cow breed,
given by the string `breeds`, where breeds[i-1] is the breed on farm i. You are
given a list of queries; each query is a tuple (a, b, c) asking: does the unique
path from farm a to farm b (including both endpoints) contain at least one farm
whose breed is the character c? Return a string of '1' (yes) and '0' (no), one
character per query in order.

Approach (flood fill): the tree splits into connected components of farms that
share a breed — flood from each unlabeled farm, recursing only into neighbors with
the SAME breed, and stamp every farm with a component id. A path stays inside one
component only when both endpoints are in the SAME single-breed component; then it
is happy exactly when that component's breed is c. If the endpoints are in
DIFFERENT components the path crosses a breed boundary. (You may instead answer
each query by walking the unique path directly with a flood fill and checking the
breeds along it — both are on-topic.)

Examples:
  n = 7
  breeds = "GHHGHGG"                      # farm1 G, farm2 H, farm3 H, farm4 G, ...
  edges  = [(1,2),(1,3),(2,4),(2,5),(3,6),(3,7)]
  queries = [(4,7,'H'),(4,6,'H'),(4,4,'H'),(6,6,'H'),(4,6,'G'),(5,5,'G')]
  milk_visits(n, breeds, edges, queries) → "110010"

  Explanation of a few:
    (4,4,'H'): path is just farm 4 (breed G), no H            → 0
    (6,6,'H'): path is just farm 6 (breed G), no H            → 0
    (5,5,'G'): path is just farm 5 (breed H), no G            → 0
    (4,7,'H'): path 4-2-1-3-7 passes farm 2 (H)               → 1

Constraints:
  - 1 <= n <= 1000, edges form a tree on farms 1..n
  - len(breeds) == n
  - use flood fill (component labeling, or a per-query path walk)
"""


def milk_visits(n: int, breeds: str, edges: list[tuple[int, int]],
                queries: list[tuple[int, int, str]]) -> str:
    # your solution here
    pass


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


edges = [(1, 2), (1, 3), (2, 4), (2, 5), (3, 6), (3, 7)]
queries = [(4, 7, "H"), (4, 6, "H"), (4, 4, "H"), (6, 6, "H"), (4, 6, "G"), (5, 5, "G")]
check("1 (six queries)", milk_visits(7, "GHHGHGG", edges, queries), "110010")
check("2 (single query, endpoint breed matches)",
      milk_visits(7, "GHHGHGG", edges, [(4, 7, "G")]), "1")
check("3 (chain, all same breed)",
      milk_visits(3, "HHH", [(1, 2), (2, 3)], [(1, 3, "H"), (1, 3, "G")]), "10")
