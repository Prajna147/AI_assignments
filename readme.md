# Telangana District Map Coloring using CSP and AC-3 Algorithm

## 1. Project Overview

This project implements the **Telangana District Map Coloring Problem** using a Constraint Satisfaction Problem (CSP) approach and the AC-3 (Arc Consistency-3) algorithm.

The objective is to assign colors to all 33 districts of Telangana such that no two geographically adjacent districts have the same color.

The problem is solved using:
- Constraint Satisfaction Problem (CSP)
- AC-3 (Arc Consistency-3) Algorithm
- Backtracking Search
- Minimum Remaining Values (MRV) Heuristic

## 2. Objectives

- Represent all 33 Telangana districts as CSP variables.
- Define the possible colors for each district.
- Identify adjacency relationships between districts.
- Implement the AC-3 algorithm to maintain arc consistency.
- Apply backtracking to find a complete coloring solution.
- Ensure that no two adjacent districts have the same color.

## 3. Technologies Used

- Python 3
- Collections module (`deque`)
- Constraint Satisfaction Problem (CSP)
- AC-3 Algorithm
- Backtracking Search

No external Python libraries are required.

## 4. CSP Formulation

The map-coloring problem is represented using three components:

### Variables
The 33 districts of Telangana are treated as variables.

### Domains
Each district can be assigned one of the following four colors:

- Red
- Green
- Blue
- Yellow

### Constraints
Two adjacent districts must have different colors.

Mathematically:

Color(Xi) != Color(Xj)

where Xi and Xj represent two adjacent districts.

## 5. Algorithms Used

### AC-3 (Arc Consistency-3)

AC-3 ensures that every color in a district's domain has a compatible color in the domain of each neighboring district.

Steps:
1. Initialize a queue with all neighboring district pairs.
2. Select an arc from the queue.
3. Check whether the neighboring district has a compatible color.
4. Remove inconsistent colors from the domain.
5. Add affected neighboring arcs back to the queue.
6. Continue until the queue is empty or a domain becomes empty.

### Backtracking Search

AC-3 reduces the possible color assignments, but it does not always produce a complete solution.

Backtracking is used to assign colors to all districts.

### Minimum Remaining Values (MRV)

MRV selects the unassigned district with the fewest available colors first. This helps reduce unnecessary searching.

## 6. Project Structure

```text
Telangana-Map-Coloring/
│
├── main.py
│
└── README.md
```

`main.py` contains the implementation of the CSP model, adjacency graph, AC-3 algorithm, backtracking search, and result validation.

## 7. How to Run the Project

### Step 1: Clone the repository

```bash
git clone <your-github-repository-url>
```

### Step 2: Navigate to the project directory

```bash
cd Telangana-Map-Coloring
```

### Step 3: Run the Python program

```bash
python3 main.py
```

### Step 4: View the output

The program displays:
- All 33 districts.
- The color assigned to each district.
- Total number of districts colored.
- Constraint validation result.

## 8. Expected Output

```text
TELANGANA DISTRICT MAP COLORING
--------------------------------

Adilabad                    : Green
Bhadradri Kothagudem        : Blue
Hanumakonda                 : Red
Hyderabad                   : Green
Jagtial                     : Blue
...
Yadadri Bhuvanagiri         : Red

Total districts colored: 33

Constraint Validation:
SUCCESS: No adjacent districts have the same color.
```

Note: The exact color assignment may vary depending on the order in which colors and variables are explored.

## 9. Result

The CSP-based map-coloring program assigns colors to all 33 Telangana districts using the defined adjacency graph.

The final solution is validated by checking every district pair in the adjacency list.

The program successfully demonstrates how AC-3 and backtracking can be combined to solve a map-coloring constraint satisfaction problem.

## 10. Conclusion

This project demonstrates the application of Artificial Intelligence concepts in solving a real-world map-coloring problem.

The AC-3 algorithm helps reduce inconsistent domain values, while backtracking search finds a complete assignment. The MRV heuristic improves the search process by selecting the most constrained district first.

The resulting coloring satisfies all adjacency constraints represented in the program.

**Note:** The adjacency relationships are manually specified and should be verified against official geographical boundary data before treating the result as an authoritative representation of all Telangana district borders.

## 11. Future Improvements

- Use official GIS boundary data to generate adjacency relationships automatically.
- Create a graphical map of Telangana showing the assigned colors.
- Compare the performance of AC-3 with and without backtracking.
- Experiment with different numbers of available colors.
- Implement additional CSP heuristics to improve efficiency.

---

**Project:** Telangana District Map Coloring

**Domain:** Artificial Intelligence

**Concepts:** CSP, AC-3, Backtracking, MRV, Graph Coloring
