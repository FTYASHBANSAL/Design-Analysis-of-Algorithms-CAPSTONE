# Courier Route & Package Optimization System

**Design & Analysis of Algorithms — Capstone Project**

A Python application that combines parcel prioritization, vehicle-capacity optimization, shortest-path computation, delivery-tour approximation and runtime analysis.

## Student details

| Field | Details |
|---|---|
| Student | Yash Bansal |
| Roll number | 2501730230 |
| Section | D |
| Programme | B.Tech CSE (AI & ML) |
| Subject | Design & Analysis of Algorithms |

## Problem statement

A courier operator receives parcels with different priorities, deadlines, weights and values. The operator must decide which parcels fit into a vehicle, find efficient paths between delivery points and create a practical visit order. This prototype models the task with a CSV parcel dataset and a small weighted road graph.

## Algorithms implemented

| Phase | Algorithm / work | Purpose |
|---|---|---|
| 1. Design and planning | Parcel model, CSV input, weighted graph | Represent the courier problem |
| 2. Package prioritization | Insertion sort | Higher priority first; earlier deadline breaks ties |
| 2. Box filling | 0/1 Knapsack DP | Maximize parcel value within capacity |
| 3. Route planning | Dijkstra | Shortest paths from the hub |
| 3. Tour planning | Nearest-neighbour TSP heuristic | Approximate a delivery visit order |
| 4. Performance testing | time.perf_counter | Measure insertion sort, Knapsack, Dijkstra and TSP approximation |
| 5. Final demonstration | CLI output and unit tests | Reproducible evidence of operation |

## Project structure

    courier_planner.py
    data/parcels.csv
    tests/test_courier_planner.py
    docs/ALGORITHM_NOTES.md
    requirements.txt

## Run the application

Python 3.10 or newer is recommended. The project uses only the Python standard library.

    git clone https://github.com/FTYASHBANSAL/Design-Analysis-of-Algorithms-CAPSTONE.git
    cd Design-Analysis-of-Algorithms-CAPSTONE
    python courier_planner.py

Set another vehicle capacity or CSV path:

    python courier_planner.py --capacity 20
    python courier_planner.py --data data/parcels.csv --capacity 12

Run automated tests:

    python -m unittest discover -s tests -v

## Input data

The CSV file contains parcel_id, destination, priority, deadline, weight and value. Numeric values must be non-negative integers. Weight and capacity are measured in kilograms. Deadline is an integer planning slot used for ordering; value is a relative business value.

## Complexity analysis

Let n be the number of parcels, W the integer vehicle capacity, V the number of graph vertices and E the number of graph edges.

- Insertion sort: O(n²) average and worst-case time.
- 0/1 Knapsack: O(nW) time and O(nW) decision storage, plus O(W) value storage.
- Dijkstra with a binary heap: O((V+E) log V).
- Nearest-neighbour tour: O(V²) in this implementation.
- Runtime results for sorting, Knapsack, Dijkstra and the TSP heuristic are measured on the machine running the program and are not fixed in advance.

## Assumptions and limitations

This is an educational prototype, not a live dispatch service. Road distances are illustrative and the graph is undirected. Traffic, travel-time windows, vehicle restrictions, multiple vehicles and live map data are not modelled. The nearest-neighbour route is a heuristic and may not be optimal. Parcel priority/deadline ordering and knapsack value optimization are separate decisions.

## Validation

Five unit tests cover parcel ordering, capacity-constrained selection, shortest-path reconstruction, a small delivery tour and numeric sorting. Run the test command above to reproduce the checks.

## Possible extensions

Future work could add real road-network distances, multiple vehicles, delivery time windows, graphical route visualization, larger datasets and alternative TSP heuristics.

---
Prepared as a Design & Analysis of Algorithms capstone implementation.
