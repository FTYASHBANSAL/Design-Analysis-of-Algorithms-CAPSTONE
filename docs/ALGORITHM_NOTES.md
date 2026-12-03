# Algorithm Design Notes

## Phase 1 — Problem design
The prototype models each parcel with an ID, destination, priority, deadline, weight and relative value. Delivery points are vertices in an undirected weighted graph; edge weights represent illustrative distances in kilometres.

## Phase 2 — Sorting and package selection
A stable insertion sort orders parcels by descending priority and then ascending deadline. Its average and worst-case time complexity is O(n²). The 0/1 Knapsack dynamic-programming algorithm selects indivisible parcels to maximize total value without exceeding vehicle capacity. Its time complexity is O(nW), where n is the number of parcels and W is the integer capacity. The implementation stores a decision matrix to reconstruct the selected items.

## Phase 3 — Graph and route planning
Dijkstra's algorithm calculates shortest paths from the hub using an adjacency list and min-heap. All road weights must be non-negative. Its complexity is O((V+E) log V). A nearest-neighbour heuristic constructs a delivery tour by repeatedly selecting the closest unvisited adjacent point. It is an approximation, not a guarantee of the optimal travelling-salesperson route; this implementation is O(V²).

## Phase 4 — Performance testing
The benchmark uses a fixed random seed and time.perf_counter to compare insertion sort with Python's built-in sorted function on increasing input sizes. Actual measurements depend on the computer and system load, so the program prints measured values rather than claiming predetermined results.

## Phase 5 — Demonstration and limitations
The application prints prioritized parcels, the selected package set, shortest paths, the approximate tour and runtime measurements. Distances are sample values. Traffic, live maps, multiple vehicles, fuel costs and delivery time windows are outside this prototype's scope.
