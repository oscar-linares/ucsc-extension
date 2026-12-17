# Weighted Graph Algorithms

> **Module 5 · Concept 3**
>
> Prerequisites. Dictionaries, graph traversal, and heaps.

## The Core Idea

A town can ask which route gets you from the library to the station for the least money. It can also ask which links to build so every neighborhood connects to the rest for the lowest total construction cost. The same map can answer both questions. For a trip, add up the tolls along one route. For construction, add up the individual links you choose for the network.

## 1. Give each road a price tag

For each junction, write down where its roads lead and what each road costs. Put a two-way road on both junctions' lists. Give even an isolated junction an empty list so you can ask what goes out of it.

```python
def two_way_roads(junction_count, roads):
    road_costs = {}
    for junction in range(junction_count):
        road_costs[junction] = {}

    for first_junction, second_junction, cost in roads:
        road_costs[first_junction][second_junction] = cost
        road_costs[second_junction][first_junction] = cost

    return road_costs


assert two_way_roads(3, [(0, 1, 4)]) == {0: {1: 4}, 1: {0: 4}, 2: {}}
```

This example uses at most one road per pair. If you have parallel roads and only care about cheapest connections, keep the cheapest cost between each pair. Building the map takes O(V + E) expected time and space for V junctions and E roads.

## 2. Settle travel prices in the order you can trust them

A direct ticket from the library to the station costs 8. The library to the café costs 2, and the café to the station costs 3. Looking only at the direct ticket would miss the cheaper trip. Keep route offers on a pile that gives you the cheapest one first.

| Cheapest offer you open | Decision | New offers |
| --- | --- | --- |
| Library, cost 0 | Settle the library | Café 2, Station 8 |
| Café, cost 2 | Settle the café | Station 5 |
| Station, cost 5 | Settle the station | None |
| Station, cost 8 | Its price is already settled | None |

A route you extend by a nonnegative toll cannot get cheaper. When an offer is the cheapest in the pile, any improvement would have to come through an even cheaper route to some other junction first. That makes the first offer removed for a junction final. A later, stale offer stays in the pile until it is removed and skipped. This is **Dijkstra's algorithm**.

```python
from heapq import heappop, heappush


def cheapest_tolls(road_costs, origin):
    # Nonnegative tolls. Junction labels can be ordered to break heap ties.
    offers = [(0, origin)]
    settled_cost = {}

    while offers:
        trip_cost, junction = heappop(offers)
        if junction in settled_cost:
            continue

        settled_cost[junction] = trip_cost

        for neighbor, road_cost in road_costs[junction].items():
            if neighbor not in settled_cost:
                price_via_junction = trip_cost + road_cost
                heappush(offers, (price_via_junction, neighbor))

    return settled_cost


roads = {
    "Library": {"Cafe": 2, "Station": 8},
    "Cafe": {"Station": 3},
    "Station": {},
}
assert cheapest_tolls(roads, "Library") == {"Library": 0, "Cafe": 2, "Station": 5}
```

This returns costs for reachable junctions. For one destination, you can return as soon as you settle it. If you need the route itself, keep each offer's predecessor and record it when you settle the junction.

The heap can hold multiple offers per junction. There are at most O(E + 1) pushes and pops, so time is O((E + 1) log(E + 2)) for the reachable work in this version. It uses O(V + E) auxiliary space in the worst case. A simple graph has at most O(V²) edges, so the log factor is also O(log V) for V ≥ 2.

### Break equal prices using the number of stops

If two trips cost the same, choose the one with fewer legs. Give each offer a first label for money and a second label for legs. Two offers priced at 5 are compared by legs before the heap considers the destination label.

```python
from heapq import heappop, heappush


def cheapest_trip_with_fewest_legs(roads, origin, destination):
    # Each edge stores (toll, legs), both nonnegative.
    offers = [(0, 0, origin)]
    settled = set()

    while offers:
        trip_cost, trip_legs, junction = heappop(offers)
        if junction in settled:
            continue
        if junction == destination:
            return trip_cost, trip_legs

        settled.add(junction)
        for neighbor, edge in roads[junction].items():
            if neighbor not in settled:
                toll, legs = edge
                next_cost = trip_cost + toll
                next_legs = trip_legs + legs
                heappush(offers, (next_cost, next_legs, neighbor))

    return None


roads = {"A": {"B": (2, 1), "C": (5, 1)}, "B": {"C": (3, 1)}, "C": {}}
assert cheapest_trip_with_fewest_legs(roads, "A", "C") == (5, 1)
```

The direct trip ties the price of A–B–C and takes one leg instead of two. Counting intermediate stops gives the same ordering for trips between fixed endpoints when every edge is one leg.

## 3. Connect neighborhoods using the best available link

You are extending a cable network. At any moment, some houses are wired and the rest are waiting. Look at the cables that could cross from a wired house to an unwired one. Buy the cheapest such cable and add the house it reaches. You pay the price of that one cable. The house on the wired side is already part of the network.

| Available undirected links | Cheapest choice |
| --- | --- |
| A–B costs 4, A–C costs 6 | Buy A–B for 4 |
| A–C costs 6, B–C costs 2 | Buy B–C for 2 |
| All houses are wired | Total is 6 |

If a cheapest network used a dearer cable across the current boundary in place of your pick, adding your cable would create a loop. That loop must cross the boundary again. You can remove another crossing cable from it and keep everything connected at no higher cost. This is why the greedy step in **Prim's algorithm** is safe. A spanning tree connects all V nodes using V − 1 edges.

```python
from heapq import heappop, heappush


def minimum_wiring_cost(roads, start):
    # Undirected graph and a start junction in it.
    wired = {start}
    cable_cost = 0
    offers = []

    for neighbor, price in roads[start].items():
        heappush(offers, (price, neighbor))

    while offers and len(wired) < len(roads):
        price, house = heappop(offers)
        if house in wired:
            continue

        cable_cost += price
        wired.add(house)

        for neighbor, next_price in roads[house].items():
            if neighbor not in wired:
                heappush(offers, (next_price, neighbor))

    if len(wired) < len(roads):
        return None
    return cable_cost


roads = {"A": {"B": 4, "C": 6}, "B": {"A": 4, "C": 2}, "C": {"A": 6, "B": 2}}
assert minimum_wiring_cost(roads, "A") == 6
```

In Prim's heap, a price describes one candidate link into the growing network. In Dijkstra's heap, a price describes the complete trip from the origin to a junction. Watching what the price stands for tells you when to add to it. Prim's heap above takes O(V + E log(E + 1)) time and O(V + E) auxiliary space in the worst case.

## 4. Choose the highest-value link and calculate it when needed

If every two teams can play and each game has an excitement score, choose the most exciting game crossing from a connected team to an unconnected team. The same boundary argument works with the inequalities reversed. Python 3.12's heap removes the smallest key, so a score of 7 becomes −7 and is removed before 5 becomes −5.

An XOR game score is `team_ids[first_team] ^ team_ids[second_team]`. Calculate it when evaluating the candidate link. Keep the best offer for each team so a new connection only gets written down if it improves that team's offer.

```python
from heapq import heappop, heappush


def maximum_game_excitement(team_ids):
    if not team_ids:
        return 0

    connected = set()
    best_offer = {0: 0}
    offers = [(0, 0)]
    total_excitement = 0

    while len(connected) < len(team_ids):
        negative_score, team = heappop(offers)
        if team in connected:
            continue

        connected.add(team)
        total_excitement += -negative_score

        for other_team in range(len(team_ids)):
            if other_team in connected:
                continue

            excitement = team_ids[team] ^ team_ids[other_team]
            previous_offer = best_offer.get(other_team, -1)
            if excitement > previous_offer:
                best_offer[other_team] = excitement
                heappush(offers, (-excitement, other_team))

    return total_excitement


assert maximum_game_excitement([1, 2, 3]) == 5
```

For IDs 1, 2, and 3, the two highest links that connect all teams are 1^2 = 3 and 1^3 = 2. With nonnegative IDs, −1 is below every real offer. This version avoids constructing an adjacency map for the complete graph. It still evaluates O(V²) candidate links and can keep O(V²) offers in the heap in the worst case, with O(V² log(V + 1)) worst-case time. A dense version can scan the V current best offers for the next team, which takes O(V²) time overall and O(V) extra space.

## When to Use This

| Goal | Ask about the next choice |
| --- | --- |
| Cheapest trip | What is the lowest total price from the origin among unsettled offers? |
| Lowest total wiring cost | What is the cheapest link from the wired side to the unwired side? |
| Highest total excitement | What is the most exciting link from the connected side to a new team? |

## Worked Examples

### Price a trip with one connection

From A you can pay 9 to go straight to C or 2 to stop at B. Settle B at 2 first. If B–C costs 4, put a new offer of 6 in the heap. The next offer for C is 6, so C settles before the original 9 offer is read.

### Dry Runs Before Practice

- In the library example, list the station's two offers. Which one can be used to settle the station?
- With links A–B = 4, A–C = 6, B–C = 2, write C's price through B for the route problem and B–C's price for the wiring problem. Explain each price.
- For team IDs 1, 2, and 3, compute the three XOR scores and trace the first two links.

## Quick Reference

For Dijkstra, the heap holds complete trip prices. For Prim, it holds individual links into houses outside the current network. Store a second priority field when ties need their own rule.
