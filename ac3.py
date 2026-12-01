
from collections import deque

# ---------------------------------------
# 1. Define all 33 Telangana districts
# ---------------------------------------

districts = [
    "Adilabad",
    "Bhadradri Kothagudem",
    "Hanumakonda",
    "Hyderabad",
    "Jagtial",
    "Jangaon",
    "Jayashankar Bhupalpally",
    "Jogulamba Gadwal",
    "Kamareddy",
    "Karimnagar",
    "Khammam",
    "Kumuram Bheem",
    "Mahabubabad",
    "Mahabubnagar",
    "Mancherial",
    "Medak",
    "Medchal-Malkajgiri",
    "Mulugu",
    "Nagarkurnool",
    "Nalgonda",
    "Narayanpet",
    "Nirmal",
    "Nizamabad",
    "Peddapalli",
    "Rajanna Sircilla",
    "Rangareddy",
    "Sangareddy",
    "Siddipet",
    "Suryapet",
    "Vikarabad",
    "Wanaparthy",
    "Warangal",
    "Yadadri Bhuvanagiri"
]

# ---------------------------------------
# 2. Define adjacency relationships
# ---------------------------------------

edges = [
    ("Adilabad", "Kumuram Bheem"),
    ("Adilabad", "Nirmal"),
    ("Kumuram Bheem", "Nirmal"),
    ("Kumuram Bheem", "Mancherial"),
    ("Nirmal", "Mancherial"),
    ("Nirmal", "Nizamabad"),
    ("Nirmal", "Jagtial"),
    ("Mancherial", "Jagtial"),
    ("Mancherial", "Peddapalli"),
    ("Mancherial", "Jayashankar Bhupalpally"),
    ("Nizamabad", "Kamareddy"),
    ("Nizamabad", "Jagtial"),
    ("Jagtial", "Rajanna Sircilla"),
    ("Jagtial", "Peddapalli"),
    ("Jagtial", "Karimnagar"),
    ("Peddapalli", "Karimnagar"),
    ("Peddapalli", "Jayashankar Bhupalpally"),
    ("Rajanna Sircilla", "Karimnagar"),
    ("Rajanna Sircilla", "Siddipet"),
    ("Rajanna Sircilla", "Kamareddy"),
    ("Karimnagar", "Siddipet"),
    ("Jayashankar Bhupalpally", "Mulugu"),
    ("Jayashankar Bhupalpally", "Mahabubabad"),
    ("Mulugu", "Warangal"),
    ("Mulugu", "Mahabubabad"),
    ("Mulugu", "Bhadradri Kothagudem"),
    ("Kamareddy", "Medak"),
    ("Kamareddy", "Siddipet"),
    ("Medak", "Sangareddy"),
    ("Medak", "Siddipet"),
    ("Sangareddy", "Vikarabad"),
    ("Sangareddy", "Rangareddy"),
    ("Sangareddy", "Medchal-Malkajgiri"),
    ("Siddipet", "Hanumakonda"),
    ("Siddipet", "Jangaon"),
    ("Siddipet", "Yadadri Bhuvanagiri"),
    ("Hanumakonda", "Warangal"),
    ("Hanumakonda", "Jangaon"),
    ("Warangal", "Mahabubabad"),
    ("Jangaon", "Mahabubabad"),
    ("Jangaon", "Yadadri Bhuvanagiri"),
    ("Mahabubabad", "Khammam"),
    ("Bhadradri Kothagudem", "Khammam"),
    ("Medchal-Malkajgiri", "Hyderabad"),
    ("Medchal-Malkajgiri", "Rangareddy"),
    ("Hyderabad", "Rangareddy"),
    ("Vikarabad", "Rangareddy"),
    ("Vikarabad", "Mahabubnagar"),
    ("Vikarabad", "Narayanpet"),
    ("Rangareddy", "Yadadri Bhuvanagiri"),
    ("Rangareddy", "Nalgonda"),
    ("Rangareddy", "Mahabubnagar"),
    ("Yadadri Bhuvanagiri", "Nalgonda"),
    ("Khammam", "Suryapet"),
    ("Suryapet", "Nalgonda"),
    ("Suryapet", "Mahabubabad"),
    ("Nalgonda", "Nagarkurnool"),
    ("Mahabubnagar", "Narayanpet"),
    ("Mahabubnagar", "Wanaparthy"),
    ("Mahabubnagar", "Nagarkurnool"),
    ("Narayanpet", "Jogulamba Gadwal"),
    ("Wanaparthy", "Jogulamba Gadwal"),
    ("Wanaparthy", "Nagarkurnool")
]

# ---------------------------------------
# 3. Construct the adjacency graph
# ---------------------------------------

neighbors = {district: set() for district in districts}

for district1, district2 in edges:
    neighbors[district1].add(district2)
    neighbors[district2].add(district1)

# ---------------------------------------
# 4. Define available colors
# ---------------------------------------

colors = ["Red", "Green", "Blue", "Yellow"]

# Initially, every district can have
# any of the four colors.

domains = {
    district: set(colors)
    for district in districts
}

# ---------------------------------------
# 5. AC-3: Revise function
# ---------------------------------------

def revise(domains, xi, xj):

    removed = {
        color for color in domains[xi]
        if not any(color != other
                   for other in domains[xj])
    }

    if removed:
        domains[xi] -= removed
        return True

    return False


# ---------------------------------------
# 6. AC-3 algorithm
# ---------------------------------------

def ac3(domains):

    queue = deque(
        (xi, xj)
        for xi in districts
        for xj in neighbors[xi]
    )

    while queue:

        xi, xj = queue.popleft()

        if revise(domains, xi, xj):

            if not domains[xi]:
                return False

            for xk in neighbors[xi] - {xj}:
                queue.append((xk, xi))

    return True


# ---------------------------------------
# 7. Backtracking with MRV heuristic
# ---------------------------------------

def backtracking(domains):

    # Check whether all districts are assigned
    if all(len(domains[d]) == 1 for d in districts):

        return {
            d: next(iter(domains[d]))
            for d in districts
        }

    # Select an unassigned district
    # using Minimum Remaining Values

    unassigned = [
        d for d in districts
        if len(domains[d]) > 1
    ]

    district = min(
        unassigned,
        key=lambda d: (
            len(domains[d]),
            -len(neighbors[d])
        )
    )

    # Try each possible color
    for color in sorted(domains[district]):

        new_domains = {
            d: set(values)
            for d, values in domains.items()
        }

        new_domains[district] = {color}

        # Apply AC-3 after assignment
        if ac3(new_domains):

            result = backtracking(new_domains)

            if result is not None:
                return result

    return None


# ---------------------------------------
# 8. Solve the map coloring problem
# ---------------------------------------

if ac3(domains):

    solution = backtracking(domains)

else:
    solution = None


# ---------------------------------------
# 9. Display the final solution
# ---------------------------------------

if solution:

    print("\nTELANGANA DISTRICT MAP COLORING")
    print("--------------------------------")

    for district in districts:
        print(f"{district:28} : {solution[district]}")

    print("\nTotal districts colored:", len(solution))

    # -----------------------------------
    # 10. Validate all adjacency constraints
    # -----------------------------------

    valid = all(
        solution[a] != solution[b]
        for a, b in edges
    )

    print("\nConstraint Validation:")

    if valid:
        print("SUCCESS: No adjacent districts have the same color.")
    else:
        print("FAILURE: Color conflict detected.")

else:
    print("No valid coloring solution found.")
