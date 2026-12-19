
# DISASTER RELIEF RESOURCE DISTRIBUTION SYSTEM


# 1. Camps: [Population, Severity, Vulnerable, Required, Received]

camps = {
    "C1": [500, 80, 120, 300, 0],
    "C2": [350, 90, 100, 250, 0],
    "C3": [700, 60, 200, 400, 0],
    "C4": [250, 95, 80, 150, 0]
}


# 2. Distribution Centre Stock

centres = {
    "DC1": 500,
    "DC2": 350
}


# 3. Roads and distances

roads = {
    "DC1": {"C1": 12, "C3": 9},
    "DC2": {"C2": 6, "C4": 11},
    "C1": {"DC1": 12, "C2": 7, "C3": 10},
    "C2": {"C1": 7, "C4": 9, "DC2": 6},
    "C3": {"DC1": 9, "C1": 10, "C4": 8},
    "C4": {"C3": 8, "C2": 9, "DC2": 11}
}

capacity = 200


# 4. Calculate Priority

def calculate_priority():

    priority = {}

    for camp, data in camps.items():

        population, severity, vulnerable, required, received = data

        if received < required:

            R = (required - received) / required * 100
            V = vulnerable / population * 100

            P = 0.5 * severity + 0.3 * R + 0.2 * V

            priority[camp] = P

    return priority


# Display camp priorities

def show_priority(priority):

    for camp, value in priority.items():

        print("  ", camp, ":", round(value, 2))


# 5. Dijkstra Algorithm

def dijkstra(start, goal):

    distance = {node: float('inf') for node in roads}
    distance[start] = 0

    previous = {}
    visited = []

    while len(visited) < len(roads):

        current = None

        for node in roads:

            if node not in visited:

                if current is None or distance[node] < distance[current]:

                    current = node

        if current is None or distance[current] == float('inf'):

            return None, None

        if current == goal:

            break

        visited.append(current)

        for neighbour, weight in roads[current].items():

            new_distance = distance[current] + weight

            if new_distance < distance[neighbour]:

                distance[neighbour] = new_distance
                previous[neighbour] = current

    # Create shortest path

    path = []
    current = goal

    while current != start:

        path.append(current)

        if current not in previous:

            return None, None

        current = previous[current]

    path.append(start)
    path.reverse()

    return distance[goal], path


# 6. Block a Road

def block_road(a, b):

    if b in roads[a]:

        del roads[a][b]

    if a in roads[b]:

        del roads[b][a]

    print("\n[ROAD ALERT] Road blocked:", a, "-", b)


# 7. Main Distribution Process

delivery = 0
unreachable = []

road_blocked = False

while True:

    # Block road after first delivery

    if delivery == 1 and not road_blocked:

        block_road("DC2", "C2")
        road_blocked = True

    priority = calculate_priority()

    # Remove unreachable camps

    for camp in unreachable:

        priority.pop(camp, None)

    if not priority:

        break

    if sum(centres.values()) == 0:

        print("\nAll distribution centres are empty!")
        break

    # Priority before delivery

    print("\n")
    print("=" * 55)
    print("             CAMP PRIORITY REPORT")
    print("=" * 55)

    print("\nPriority Before Delivery:")

    show_priority(priority)

    # Select highest priority camp

    camp = max(priority, key=priority.get)

    print("\nSelected Camp:", camp)

    # Find nearest distribution centre

    best_centre = None
    best_distance = float('inf')
    best_path = None

    for centre in centres:

        if centres[centre] > 0:

            distance, path = dijkstra(centre, camp)

            if distance is not None and distance < best_distance:

                best_distance = distance
                best_centre = centre
                best_path = path

    # Check unreachable camp

    if best_centre is None:

        print("\n[WARNING]", camp, "is unreachable!")

        unreachable.append(camp)
        continue

    # Calculate water quantity

    remaining = camps[camp][3] - camps[camp][4]

    quantity = min(remaining, centres[best_centre], capacity)

    # Update stock and received water

    centres[best_centre] -= quantity
    camps[camp][4] += quantity

    delivery += 1

    # Delivery report

    print("\n")
    print("-" * 55)
    print("                 DELIVERY REPORT")
    print("-" * 55)

    print("Delivery Number       :", delivery)
    print("Selected Camp         :", camp)
    print("Distribution Centre   :", best_centre)
    print("Delivery Route        :", " -> ".join(best_path))
    print("Distance              :", best_distance, "km")
    print("Water Allocated       :", quantity, "Litres")

    print("Remaining Requirement :",
          camps[camp][3] - camps[camp][4], "Litres")

    # Priority after delivery

    print("\n")
    print("-" * 55)
    print("             PRIORITY AFTER DELIVERY")
    print("-" * 55)

    new_priority = calculate_priority()

    if new_priority:

        show_priority(new_priority)

    else:

        print("All camps received their required water.")

    # Distribution centre inventory

    print("\n")
    print("-" * 55)
    print("        DISTRIBUTION CENTRE INVENTORY")
    print("-" * 55)

    for centre, stock in centres.items():

        print("  ", centre, ":", stock, "Litres")

    print("-" * 55)


# 8. Final Report

print("\n\n")
print("=" * 55)
print("                  FINAL REPORT")
print("=" * 55)


# Remaining water requirements

print("\n1. REMAINING WATER REQUIREMENTS")
print("-" * 55)

for camp, data in camps.items():

    print("  ", camp, ":", data[3] - data[4], "Litres")


# Unreachable camps

print("\n2. UNREACHABLE CAMPS")
print("-" * 55)

if unreachable:

    for camp in unreachable:

        print("  ", camp)

else:

    print("   No unreachable camps")


# Final distribution centre inventory

print("\n3. FINAL DISTRIBUTION CENTRE INVENTORY")
print("-" * 55)

for centre, stock in centres.items():

    print("  ", centre, ":", stock, "Litres")


print("\n")
print("=" * 55)
print("          RESOURCE DISTRIBUTION COMPLETED")
print("=" * 55)
