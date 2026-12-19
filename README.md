# 🚨 Disaster Relief Resource Distribution System

## 📌 Project Overview

The **Disaster Relief Resource Distribution System** is a Python-based project designed to distribute water efficiently among different disaster-affected camps.

The system calculates the priority of each camp based on its severity, remaining water requirement and vulnerable population. It then selects the highest-priority camp and finds the nearest available Distribution Centre (DC) using **Dijkstra's Shortest Path Algorithm**.

It also considers vehicle capacity, available water stock and blocked roads during the distribution process.

## 🎯 Objectives

- Calculate the priority of disaster-affected camps.
- Identify the camp with the highest priority.
- Find the nearest available Distribution Centre.
- Calculate the shortest delivery route.
- Distribute water according to vehicle capacity and available stock.
- Handle road blockages.
- Update water requirements and centre inventory.
- Generate a final distribution report.

## 🛠️ Technologies Used

- **Programming Language:** Python
- **Data Structure:** Dictionary, List
- **Algorithms:** Dijkstra's Shortest Path Algorithm
- **Concepts:** Graph, Greedy Approach, Priority Calculation

## 📊 Initial Data

### 1. Camp Information

Each camp contains the following information:

`[Population, Severity, Vulnerable, Required Water, Received Water]`

| Camp | Population | Severity | Vulnerable | Required Water |
|---|---:|---:|---:|---:|
| C1 | 500 | 80 | 120 | 300 L |
| C2 | 350 | 90 | 100 | 250 L |
| C3 | 700 | 60 | 200 | 400 L |
| C4 | 250 | 95 | 80 | 150 L |

### 2. Distribution Centre Stock

| Distribution Centre | Available Water |
|---|---:|
| DC1 | 500 L |
| DC2 | 350 L |

**Total Available Water: 850 Litres**

### 3. Vehicle Capacity

The maximum water-carrying capacity of the delivery vehicle is:

`capacity = 200`

Therefore, a vehicle can deliver a maximum of 200 litres in one delivery.

## 🧮 Priority Calculation

The system calculates camp priority using the following formula:

**P = 0.5S + 0.3R + 0.2V**

Where:

- **P** = Final Priority Score
- **S** = Severity of the disaster
- **R** = Percentage of remaining water requirement
- **V** = Percentage of vulnerable population

Formulas:

- R = (Remaining Water / Required Water) × 100
- V = (Vulnerable Population / Total Population) × 100

The camp with the highest priority score is selected first.

## 🗺️ Algorithms Used

### 1. Dijkstra's Algorithm

Dijkstra's algorithm is used to find the shortest route between a Distribution Centre and a selected camp.

It helps the system choose the nearest available Distribution Centre.

### 2. Greedy Approach

The system follows a greedy approach by selecting the camp with the highest priority score at each delivery step.

### 3. Road Blocking

After the first delivery, the road between DC2 and C2 is blocked.

The system removes the road from the graph and searches for another available route.

## ⚙️ Main Features

1. **Priority Calculation:** Calculates the priority score of every camp.
2. **Camp Selection:** Selects the highest-priority camp.
3. **Nearest Centre Selection:** Finds the nearest Distribution Centre with available stock.
4. **Shortest Route:** Uses Dijkstra's algorithm to calculate the shortest path.
5. **Vehicle Capacity:** Limits each delivery to 200 litres.
6. **Road Blocking:** Simulates a road blockage after the first delivery.
7. **Stock Management:** Automatically updates the available water at each centre.
8. **Unreachable Camp Detection:** Identifies camps that cannot be reached.
9. **Final Report:** Displays remaining water requirements, unreachable camps and final inventory.

## 🔄 Working Process

1. Store camp information, distribution centre stock and road distances.
2. Calculate the priority of each camp.
3. Select the camp with the highest priority.
4. Find the nearest distribution centre with available water.
5. Calculate the shortest route using Dijkstra's algorithm.
6. Calculate the water quantity based on remaining requirements, available stock and vehicle capacity.
7. Update the camp's received water and distribution centre's remaining stock.
8. Block the specified road after the first delivery.
9. Recalculate priorities and repeat the process.
10. Display the final distribution report.

## ▶️ How to Run the Project

**Step 1:** Install Python on your computer.

**Step 2:** Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
```

**Step 3:** Open the project folder:

```bash
cd Disaster-Relief-Resource-Distribution-System
```

**Step 4:** Run the Python file:

```bash
python main.py
```

## 📋 Expected Output

The program displays:

- Camp priority report before delivery.
- Selected camp information.
- Selected Distribution Centre.
- Shortest delivery route.
- Distance travelled.
- Water allocated.
- Remaining water requirement.
- Updated priority report.
- Distribution centre inventory.
- Final distribution report.

## 🚀 Future Improvements

- Add multiple resources such as food, medicine and clothing.
- Support multiple delivery vehicles.
- Add dynamic road blockage and reopening.
- Implement a graphical user interface (GUI).
- Add real-time disaster location tracking.
- Generate downloadable distribution reports.

## 👨‍💻 Project Information

**Project Name:** Disaster Relief Resource Distribution System

**Language:** Python

**Project Type:** Data Structures and Algorithms Based Project

**Main Algorithm:** Dijkstra's Shortest Path Algorithm

---

**Purpose:** To demonstrate how Python, graph algorithms and priority-based decision-making can help improve resource distribution during disaster situations.

