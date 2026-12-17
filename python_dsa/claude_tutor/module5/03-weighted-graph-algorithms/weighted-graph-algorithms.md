# Weighted Graph Algorithms

> **Module 5 — Concept 3**
> Prerequisites: `dict` / `set` (Module 2); graph traversal with a `visited` set and BFS with a queue (Modules 3–4); `heapq` min-heaps and `(priority, value)` tuple comparison (Module 4).

---

## The Core Idea

In earlier modules a graph's edges were all equal — BFS counted *hops*. Now edges carry a **weight** (a cost, a distance, a time), so the cheapest route is no longer the one with the fewest edges. Two algorithms handle almost every weighted-graph question, and they share one engine — a **min-heap plus a `visited` set**: **Dijkstra** finds the cheapest path from a source, and **Prim** builds the cheapest tree that connects everything. Learn the shared skeleton once and both fall out.

---

## 1. Representing a Weighted Graph

Use a **dict of dicts**: `graph[u][v] = weight` means an edge from `u` to `v` of that weight. Looking up the toll to a particular neighbor takes O(1) on average. Reading the entire road list takes time proportional to the number of neighbors.

```python
def build_adjacency(n, edges):        # edges: list of (u, v, weight), undirected
    graph = {i: {} for i in range(n)}
    for u, v, w in edges:
        graph[u][v] = w
        graph[v][u] = w               # add BOTH directions for an undirected edge
    return graph
```

Two deliberate choices:

- **Initialize every node** `{i: {} for i in range(n)}` so isolated nodes (no edges) still appear as keys — otherwise `graph[isolated]` would `KeyError`.
- **Add both directions** for undirected graphs. For a *directed* graph you add only `graph[u][v] = w`.

The weight can be more than a number — store a **tuple** `graph[u][v] = (cost, hops)` when an edge carries several attributes (§4).

---

## 2. Dijkstra's Algorithm — Cheapest Path From a Source

BFS explores in order of *hop count* using a plain queue. Dijkstra explores in order of *total cost* using a **min-heap**: always expand the closest-so-far unfinalized node. Because we always pull the globally cheapest frontier node next, the first time we pop a node we have its true shortest distance — so we finalize it and never revisit.

```python
import heapq

def dijkstra(graph, source):
    dist = {}                              # node -> finalized shortest cost
    pq = [(0, source)]                     # min-heap of (cost_so_far, node)
    while pq:
        cost, u = heapq.heappop(pq)        # cheapest frontier node
        if u in dist:                      # already finalized -> stale entry, skip
            continue
        dist[u] = cost                     # first pop == shortest distance to u
        for v, w in graph[u].items():
            if v not in dist:
                heapq.heappush(pq, (cost + w, v))
    return dist
```

### The two ideas that make it correct

- **Why the heap holds `(cost, node)` and cost comes first:** Python compares tuples left-to-right, so the heap always pops the entry with the smallest `cost`. That ordering *is* the algorithm — it guarantees the first time you pop `u`, no cheaper route to `u` can still be waiting.
- **Lazy deletion (the `if u in dist: continue` guard):** we cannot edit or remove an old heap entry when we find a cheaper route to a node. Instead we just push the new, cheaper `(cost, v)` and leave the stale one in the heap. When a stale (larger-cost) entry finally pops, `v` is already in `dist`, so we skip it. This "push duplicates, skip finalized" trick is why we never need a decrease-key operation.

Distances to a single target: run the loop and `return cost` the moment you pop the target (it is finalized then). Unreachable nodes simply never enter `dist`.

---

## 3. Complexity and Why the Heap

Each edge can push at most one heap entry, and each push/pop is O(log E). With E edges and V nodes:

| Approach | Per query | Note |
|---|---|---|
| Re-scan for the min each step | O(V²) | fine for dense/tiny graphs |
| **Heap-based Dijkstra** | **O(E log V)** | the standard; reuses Module 4's `heapq` |

For Silver-sized sparse graphs the heap version is the one to reach for.

---

## 4. Multi-Attribute Edges — Tuple Tie-Breaking

Sometimes "cheapest" has a tie-breaker: minimize **cost**, and among equal-cost routes prefer the fewest **hops**. Because Python compares tuples element-by-element, you get this for free by putting the attributes in the heap **in priority order**:

```python
import heapq

def dijkstra_cost_then_hops(graph, source, target):
    pq = [(0, 0, source)]                  # (cost, hops, node) — cost is primary key
    visited = set()
    while pq:
        cost, hops, u = heapq.heappop(pq)  # smallest cost, then smallest hops
        if u in visited:
            continue
        visited.add(u)
        if u == target:
            return (cost, hops)
        for v, w in graph[u].items():
            if v not in visited:
                heapq.heappush(pq, (cost + w, hops + 1, v))
    return (-1, -1)                         # target unreachable
```

The heap key `(cost, hops, node)` means: order by `cost` first; break ties by `hops`; the trailing `node` just keeps entries comparable if the first two match. This is the exact structure of the Cow Route reference problem — the tie-break falls out of tuple comparison, no extra code.

---

## 5. Prim's Algorithm — Cheapest Spanning Tree

A **spanning tree** connects all V nodes using V-1 edges. Prim grows the tree one node at a time: repeatedly add the **cheapest edge that reaches a node not yet in the tree.** Same heap-plus-visited engine as Dijkstra — only the heap key changes.

```python
import heapq

def prim_mst(graph, n):
    visited = set()
    pq = [(0, 0)]                          # (edge_weight, node); start at node 0, cost 0
    total = 0
    while pq:
        w, u = heapq.heappop(pq)
        if u in visited:                   # lazy deletion, same as Dijkstra
            continue
        visited.add(u)
        total += w                         # pay for the edge that pulled u in
        for v, wt in graph[u].items():
            if v not in visited:
                heapq.heappush(pq, (wt, v))
    return total if len(visited) == n else -1   # -1 if the graph is disconnected
```

### Dijkstra vs Prim — one difference

They are nearly identical. The only change is **what the heap key measures**:

| | Dijkstra | Prim |
|---|---|---|
| Heap key | `cost_so_far + edge` (distance *from the source*) | `edge` alone (cost to *attach* the node) |
| Answers | shortest path to each node | cheapest tree connecting all nodes |

In Dijkstra you accumulate distance along the path (`cost + w`); in Prim you only care about the single edge weight `wt` that connects a new node. Everything else — min-heap, `visited`, lazy skip — is the same.

If, after the loop, fewer than `n` nodes were visited, the graph is **disconnected** and no spanning tree exists.

---

## 6. Maximum Spanning Tree via Negation, and XOR Weights On the Fly

Two twists appear together in the Superbull reference problem.

**Maximum spanning tree.** `heapq` is a *min*-heap, but sometimes we want the tree of *largest* total weight. Push **negated** weights: the smallest negative is the largest positive. Pop, then add back the un-negated value. (This is the same "max-heap via negation" trick from Module 4.)

```python
heapq.heappush(pq, (-edge_weight, v))     # negate on push
neg_w, u = heapq.heappop(pq)              # pops the LARGEST edge
weight = -neg_w                           # un-negate on pop
```

**Complete graph with XOR weights, no edge list.** In Superbull every pair of teams can play, and the edge weight between teams `u` and `v` is `ids[u] ^ ids[v]` (bitwise XOR). Building all V² edges is wasteful; instead, when you finalize node `u`, compute each edge weight **on the fly** as you scan the other nodes. You also track `best_edge[v]` — the best edge found so far into each unvisited node — and only push when you find a better one, keeping the heap small.

```python
import heapq

def max_spanning_tree_xor(ids):
    n = len(ids)
    visited = set()
    best_edge = [float('-inf')] * n        # best edge weight found into node v so far
    best_edge[0] = 0
    pq = [(0, 0)]                          # (-weight, node); start at node 0
    total = 0
    while pq:
        neg_w, u = heapq.heappop(pq)
        if u in visited:
            continue
        visited.add(u)
        total += -neg_w                    # un-negate the edge that pulled u in
        for v in range(n):
            if v not in visited:
                w = ids[u] ^ ids[v]        # edge weight computed on the fly, no edge list
                if w > best_edge[v]:
                    best_edge[v] = w
                    heapq.heappush(pq, (-w, v))
    return total
```

Here `best_edge[v]` plays the role a `dist`/`visited` value plays elsewhere: it lets us skip pushing an edge into `v` unless it beats the best edge we already know for `v`, so the heap never blows up on the complete graph. The `float('-inf')` sentinel means "no edge into `v` yet, so any real edge beats it." (This is the same function as the runnable Worked Example 3 below.)

---

## When to Use This

Reach for these algorithms when you see:

- **"Shortest / cheapest / fastest route from A ..."** on a graph with **weighted** edges → Dijkstra (§2). (If all weights are equal, plain BFS from Module 4 already suffices.)
- **"... and break ties by fewest stops / least time"** → multi-attribute Dijkstra with a tuple heap key (§4).
- **"Connect all of them at minimum total cost"** / "minimum cabling / roads / network" → Prim's minimum spanning tree (§5).
- **"Connect all of them at MAXIMUM total cost"** / a tournament bracket maximizing something → maximum spanning tree via negation (§6).
- Edge weights are **derived** (XOR of ids, distance between coordinates) rather than given as a list → compute them on the fly inside the neighbor loop (§6).

The recognition tell: a **min-heap keyed by cost + a `visited` guard** is the shape of the answer whenever you are greedily expanding the cheapest frontier of a weighted graph.

---

## Worked Examples

### Example 1 — Level 1: Build the Adjacency Map

**Problem:** Given `n` nodes (0..n-1) and a list of undirected weighted edges `(u, v, w)`, build the dict-of-dicts adjacency map. Isolated nodes must still appear.

**Thinking:** Imagine making a road list for each town, even the ones with no roads. For a two-way road, write the destination and toll on both towns' lists.

```python
def build_adjacency(n: int, edges: list[tuple[int, int, int]]) -> dict:
    graph = {i: {} for i in range(n)}
    for u, v, w in edges:
        graph[u][v] = w
        graph[v][u] = w
    return graph
```

**Trace** on `n=3`, `edges=[(0,1,4),(0,2,1),(2,1,2)]`:
```
{0: {1: 4, 2: 1}, 1: {0: 4, 2: 2}, 2: {0: 1, 1: 2}}
```
Each undirected edge appears twice (once in each endpoint's dict).

**Complexity:** O(n + E).

---

### Example 2 — Level 2: Cheapest Path Cost

**Problem:** With the graph above, return the minimum total cost from `source` to `target`, or -1 if unreachable.

**Thinking:** Open the cheapest trip offer first. If it reaches the destination, any rival route would have to start with an even cheaper unfinished offer, and nonnegative tolls can only raise that cost. The first destination offer you take off the heap settles the price.

```python
import heapq

def cheapest_cost(graph: dict, source: int, target: int) -> int:
    pq = [(0, source)]
    visited = set()
    while pq:
        cost, u = heapq.heappop(pq)
        if u in visited:
            continue
        visited.add(u)
        if u == target:
            return cost
        for v, w in graph[u].items():
            if v not in visited:
                heapq.heappush(pq, (cost + w, v))
    return -1
```

**Trace** for `source=0, target=3` on edges `(0,1,4),(0,2,1),(2,1,2),(1,3,1),(2,3,5)`:
```
pop (0,0)  finalize 0; push (4,1),(1,2)
pop (1,2)  finalize 2; push (6,3) via 2->3, (3,1) via 2->1
pop (3,1)  finalize 1; push (4,3) via 1->3
pop (4,3)  target! return 4        # route 0 ->2 ->1 ->3 = 1+2+1
```

**Complexity:** O(E log V).

---

### Example 3 — Level 3: Maximum Spanning Tree of XOR Weights

**Problem:** Given team `ids`, every pair can play and the "excitement" of a game between `u` and `v` is `ids[u] ^ ids[v]`. Connect all teams into one bracket (a spanning tree of V-1 games) maximizing total excitement. Return that maximum.

**Thinking:** Keep one connected group of teams. At each turn pick the most exciting game between a team inside the group and one outside it. Add the new team to the group. Work out the XOR score when you consider a pairing.

```python
import heapq

def superbull(ids: list[int]) -> int:
    n = len(ids)
    visited = set()
    best_edge = [float('-inf')] * n
    best_edge[0] = 0
    pq = [(0, 0)]                          # (-weight, node)
    total = 0
    while pq:
        neg_w, u = heapq.heappop(pq)
        if u in visited:
            continue
        visited.add(u)
        total += -neg_w
        for v in range(n):
            if v not in visited:
                w = ids[u] ^ ids[v]        # edge weight computed on the fly
                if w > best_edge[v]:
                    best_edge[v] = w
                    heapq.heappush(pq, (-w, v))
    return total
```

**Trace** for `ids=[4, 5, 3]`: best bracket uses games 4^3=7 and 5^3=6 (or 4^5=1 + 5^3=6 → 7; the max tree is 7+6) → **13**.

**Complexity:** O(V² log V) — a complete graph has V² edges, each pushed at most once.

---

## Quick Reference

> Every block below was explained in a section above — this is only a recap.

### Weighted adjacency (dict of dicts) (§1)

```python
graph = {i: {} for i in range(n)}          # keep isolated nodes
for u, v, w in edges:
    graph[u][v] = w
    graph[v][u] = w                        # both directions if undirected
```

### Dijkstra — shortest cost from a source (§2)

```python
import heapq
dist = {}
pq = [(0, source)]
while pq:
    cost, u = heapq.heappop(pq)
    if u in dist:            # lazy deletion: skip stale/finalized
        continue
    dist[u] = cost           # first pop == shortest distance
    for v, w in graph[u].items():
        if v not in dist:
            heapq.heappush(pq, (cost + w, v))
```

### Multi-attribute tie-break — cost then hops (§4)

```python
pq = [(0, 0, source)]                       # (cost, hops, node)
# ... push (cost + w, hops + 1, v); tuple comparison breaks ties by hops
```

### Prim — minimum spanning tree (§5)

```python
import heapq
visited = set(); pq = [(0, 0)]; total = 0   # (edge_weight, node)
while pq:
    w, u = heapq.heappop(pq)
    if u in visited: continue
    visited.add(u); total += w
    for v, wt in graph[u].items():
        if v not in visited:
            heapq.heappush(pq, (wt, v))      # key is the EDGE, not cost-so-far
answer = total if len(visited) == n else -1  # -1 if disconnected
```

### Maximum spanning tree + on-the-fly weights (§6)

```python
heapq.heappush(pq, (-w, v))                 # max-heap via negation
neg_w, u = heapq.heappop(pq); w = -neg_w    # un-negate on pop
best_edge = [float('-inf')] * n             # skip pushing unless we beat the best edge into v
w = ids[u] ^ ids[v]                         # derived weight, no explicit edge list
```
