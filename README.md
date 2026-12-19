# Disaster Relief Resource Distribution System

## Description

A Python program that simulates delivering drinking water to relief camps after a disaster. It repeatedly picks the camp with the highest priority, finds the nearest distribution centre that still has water, and sends one vehicle load along the shortest open road route.

During the run, one road gets blocked and one centre receives extra stock. The program recalculates priorities and routes before every delivery, so it adapts to both events. It ends with a report of unmet needs, unreachable camps and leftover stock.

## Features

- **Priority scoring:** ranks camps by severity, unmet water need and share of vulnerable people.
- **Shortest route:** uses Dijkstra's algorithm on a weighted road graph (distances in km).
- **Centre selection:** chooses the nearest reachable centre that has stock.
- **Vehicle capacity limit:** delivers at most 200 L per trip, so large needs take several trips.
- **Road blockage:** removes the DC2 - C2 road after delivery 1 and reroutes.
- **Stock replenishment:** adds 200 L to DC2 after delivery 3.
- **Unreachable camps:** skips and reports any camp that no stocked centre can reach.
- **Reports:** prints priorities before and after each delivery, then a final summary.

## How It Works

### Priority formula

```
P = 0.5 × S + 0.3 × R + 0.2 × V
```

| Symbol | Meaning |
|--------|---------|
| S | Severity score of the camp |
| R | Unmet water need: (required - received) / required × 100 |
| V | Vulnerable people: vulnerable / population × 100 |

### Steps

1. Calculate the priority of every camp that still needs water.
2. Select the camp with the highest priority.
3. Find the nearest centre with stock using Dijkstra's algorithm.
4. Deliver the smallest of the camp's remaining need, the centre's stock and the vehicle capacity.
5. Update the stock and the camp's received water.
6. Repeat until all needs are met, the centres are empty, or the remaining camps cannot be reached.

### Data structures

| Data | Structure |
|------|-----------|
| Camps | Dictionary of lists |
| Centre stock | Dictionary |
| Road network | Nested dictionary (weighted graph) |
| Visited nodes, routes, unreachable camps | Lists |

## Input Data

| Camp | Population | Severity | Vulnerable | Required water |
|------|-----------:|---------:|-----------:|---------------:|
| C1 | 500 | 80 | 120 | 300 L |
| C2 | 350 | 90 | 100 | 250 L |
| C3 | 700 | 60 | 200 | 400 L |
| C4 | 250 | 95 | 80 | 150 L |

Starting stock: DC1 has 500 L and DC2 has 350 L.

To try other scenarios, edit `camps`, `centres`, `roads` and `capacity` at the top of the program.

## How to Run

### Requirements

- Python 3
- No external libraries

### Steps

1. Save the program as `relief_distribution.py`.
2. Open a terminal in the folder that contains the file.
3. Run:

   ```
   python relief_distribution.py
   ```

   On some macOS and Linux systems, use `python3` instead of `python`.

The program needs no user input.

## Sample Output

One delivery, after the DC2 - C2 road is blocked:

```
DELIVERY 2
Selected Camp     : C2
Selected Centre   : DC1
Route             : DC1 -> C1 -> C2 ( 19 km )
Water Allocated   : 200 L
Remaining Need    : 50 L
```

Final report, after 8 deliveries:

```
========== FINAL REPORT ==========

Remaining Requirements:
  C1 : 0 L
  C2 : 0 L
  C3 : 50 L
  C4 : 0 L

Unreachable Camps: None

Distribution Centre Inventory:
  DC1 : 0 L
  DC2 : 0 L
```

C3 is left 50 L short because the camps need 1100 L in total and only 1050 L is available, including the replenishment.
