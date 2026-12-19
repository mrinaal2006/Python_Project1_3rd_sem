# DISASTER RELIEF RESOURCE DISTRIBUTION SYSTEM (simple version)

# 1. Camps: [Population, Severity, Vulnerable, Required Water, Received Water]
camps = {
    "C1": [500, 80, 120, 300, 0],
    "C2": [350, 90, 100, 250, 0],
    "C3": [700, 60, 200, 400, 0],
    "C4": [250, 95, 80, 150, 0]
}

# 2. Water stock at each distribution centre (litres)
centres = {"DC1": 500, "DC2": 350}

# 3. Roads (weighted graph): distance in km
roads = {
    "DC1": {"C1": 12, "C3": 9},
    "DC2": {"C2": 6, "C4": 11},
    "C1": {"DC1": 12, "C2": 7, "C3": 10},
    "C2": {"C1": 7, "C4": 9, "DC2": 6},
    "C3": {"DC1": 9, "C1": 10, "C4": 8},
    "C4": {"C3": 8, "C2": 9, "DC2": 11}
}

# 4. Vehicle capacity (litres per trip)
capacity = 200


# 5. Priority: P = 0.5*S + 0.3*R + 0.2*V
def calculate_priority():
    priority = {}
    for camp in camps:
        population, severity, vulnerable, required, received = camps[camp]
        if received < required:
            R = (required - received) / required * 100
            V = vulnerable / population * 100
            priority[camp] = 0.5 * severity + 0.3 * R + 0.2 * V
    return priority


# 6. Shortest path from start to goal (Dijkstra)
def shortest_path(start, goal):
    distance = {start: 0}
    path = {start: [start]}
    visited = []
    while True:
        # pick the closest node not visited yet
        current = None
        for node in distance:
            if node not in visited:
                if current is None or distance[node] < distance[current]:
                    current = node
        if current is None:
            return None, None          # goal cannot be reached
        if current == goal:
            return distance[goal], path[goal]
        visited.append(current)
        for nxt in roads[current]:
            new_dist = distance[current] + roads[current][nxt]
            if nxt not in distance or new_dist < distance[nxt]:
                distance[nxt] = new_dist
                path[nxt] = path[current] + [nxt]


# 7. Road blockage and stock replenishment
def block_road(a, b):
    del roads[a][b]
    del roads[b][a]
    print("\n!! Road", a, "-", b, "is BLOCKED")

def replenish(centre, amount):
    centres[centre] += amount
    print("\n!!", centre, "got", amount, "L more water")


# 8. Main distribution process
delivery = 0
unreachable = []

while True:

    # events during execution
    if delivery == 1:
        block_road("DC2", "C2")
    if delivery == 3:
        replenish("DC2", 200)

    priority = calculate_priority()
    for camp in unreachable:
        priority.pop(camp, None)

    if len(priority) == 0:
        break
    if sum(centres.values()) == 0:
        print("\nAll centres are empty. Stopping.")
        break

    print("\nPRIORITY BEFORE DELIVERY:")
    for camp in priority:
        print(" ", camp, "=", round(priority[camp], 2))

    camp = max(priority, key=priority.get)

    # find the nearest centre that still has water
    best_centre = None
    best_dist = None
    best_route = None
    for centre in centres:
        if centres[centre] > 0:
            dist, route = shortest_path(centre, camp)
            if dist is not None and (best_dist is None or dist < best_dist):
                best_centre, best_dist, best_route = centre, dist, route

    if best_centre is None:
        print("\n", camp, "is UNREACHABLE")
        unreachable.append(camp)
        continue

    # allocate without exceeding vehicle capacity
    remaining = camps[camp][3] - camps[camp][4]
    quantity = min(remaining, centres[best_centre], capacity)

    # update inventory and camp
    centres[best_centre] -= quantity
    camps[camp][4] += quantity
    delivery += 1

    print("\nDELIVERY", delivery)
    print("Selected Camp     :", camp)
    print("Selected Centre   :", best_centre)
    print("Route             :", " -> ".join(best_route), "(", best_dist, "km )")
    print("Water Allocated   :", quantity, "L")
    print("Remaining Need    :", camps[camp][3] - camps[camp][4], "L")

    print("PRIORITY AFTER DELIVERY:")
    after = calculate_priority()
    for c in after:
        print(" ", c, "=", round(after[c], 2))


# 9. Final report
print("\n========== FINAL REPORT ==========")

print("\nRemaining Requirements:")
for camp in camps:
    print(" ", camp, ":", camps[camp][3] - camps[camp][4], "L")

print("\nUnreachable Camps:", unreachable if unreachable else "None")

print("\nDistribution Centre Inventory:")
for centre in centres:
    print(" ", centre, ":", centres[centre], "L")
