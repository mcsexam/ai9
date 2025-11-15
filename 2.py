from collections import deque

def solve_water_jug_problem(jug1_capacity, jug2_capacity, target_amount_in_jug2):
    queue = deque([((0, 0), [(0, 0)])])
    visited = set()
    visited.add((0, 0))

    while queue:
        (jug1, jug2), path = queue.popleft()

        if jug2 == target_amount_in_jug2:
            return path

        actions = [
            # Fill jug1
            (jug1_capacity, jug2),
            # Fill jug2
            (jug1, jug2_capacity),
            # Empty jug1
            (0, jug2),
            # Empty jug2
            (jug1, 0),
            # Pour jug1 -> jug2
            (jug1 - min(jug1, jug2_capacity - jug2),
             jug2 + min(jug1, jug2_capacity - jug2)),
            # Pour jug2 -> jug1
            (jug1 + min(jug2, jug1_capacity - jug1),
             jug2 - min(jug2, jug1_capacity - jug1))
        ]

        for next_jug1, next_jug2 in actions:
            if (next_jug1, next_jug2) not in visited:
                visited.add((next_jug1, next_jug2))
                queue.append(((next_jug1, next_jug2), path + [(next_jug1, next_jug2)]))

    return None


if __name__ == "__main__":
    jug1_capacity = 5
    jug2_capacity = 7
    target = 4

    solution_path = solve_water_jug_problem(jug1_capacity, jug2_capacity, target)

    if solution_path:
        print(f"Path to achieve {target} gallons in the {jug2_capacity}-gallon jug:")
        for state in solution_path:
            print(f"Jug 1: {state[0]} gallons, Jug 2: {state[1]} gallons")
    else:
        print("No solution found for the given parameters.")
