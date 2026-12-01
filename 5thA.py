

import heapq

goal = (1, 2, 3, 4, 5, 6, 7, 8, 0)

def heuristic(state):
    distance = 0

    for i in range(9):
        if state[i] != 0:
            goal_pos = state[i] - 1
            x1, y1 = i // 3, i % 3
            x2, y2 = goal_pos // 3, goal_pos % 3

            distance += abs(x1 - x2) + abs(y1 - y2)

    return distance


def get_neighbors(state):
    neighbors = []
    zero = state.index(0)
    row, col = zero // 3, zero % 3

    moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    for dr, dc in moves:
        r, c = row + dr, col + dc

        if 0 <= r < 3 and 0 <= c < 3:
            new_pos = r * 3 + c
            new_state = list(state)

            new_state[zero], new_state[new_pos] = new_state[new_pos], new_state[zero]

            neighbors.append(tuple(new_state))

    return neighbors


def astar(start):
    open_list = []
    heapq.heappush(open_list, (heuristic(start), 0, start))

    visited = set()
    parent = {}

    while open_list:
        f, g, state = heapq.heappop(open_list)

        if state == goal:
            path = []

            while state in parent:
                path.append(state)
                state = parent[state]

            path.append(start)
            path.reverse()

            print("Solution found!")

            for step in path:
                print(step[0:3])
                print(step[3:6])
                print(step[6:9])
                print()

            print("Total moves:", len(path) - 1)
            return

        if state in visited:
            continue

        visited.add(state)

        for child in get_neighbors(state):
            if child not in visited:
                new_g = g + 1
                new_f = new_g + heuristic(child)

                parent[child] = state
                heapq.heappush(open_list, (new_f, new_g, child))

    print("Goal not found")


print("Enter the 8 puzzle values (use 0 for blank):")

start = tuple(map(int, input().split()))

astar(start)

