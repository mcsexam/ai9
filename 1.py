import heapq

class PuzzleState:
    def __init__(self, board, parent=None, move=None, g_score=0):
        self.board = board
        self.parent = parent
        self.move = move
        self.g_score = g_score

    def __lt__(self, other):
        # Compare by f = g + h
        return (self.g_score + self.heuristic()) < (other.g_score + other.heuristic())

    def __eq__(self, other):
        return self.board == other.board

    def __hash__(self):
        return hash(self.board)

    def heuristic(self):
        # Manhattan distance
        distance = 0
        goal_state = (1, 2, 3, 4, 5, 6, 7, 8, 0)
        for i in range(9):
            if self.board[i] != 0:
                x1, y1 = divmod(i, 3)
                goal_index = goal_state.index(self.board[i])
                x2, y2 = divmod(goal_index, 3)
                distance += abs(x1 - x2) + abs(y1 - y2)
        return distance

    def get_blank_position(self):
        return self.board.index(0)

    def get_neighbors(self):
        neighbors = []
        blank_idx = self.get_blank_position()
        blank_row, blank_col = divmod(blank_idx, 3)
        moves = [(-1, 0, 'U'), (1, 0, 'D'), (0, -1, 'L'), (0, 1, 'R')]

        for dr, dc, move_char in moves:
            new_row, new_col = blank_row + dr, blank_col + dc
            if 0 <= new_row < 3 and 0 <= new_col < 3:
                new_blank_idx = new_row * 3 + new_col
                new_board_list = list(self.board)
                new_board_list[blank_idx], new_board_list[new_blank_idx] = \
                    new_board_list[new_blank_idx], new_board_list[blank_idx]
                neighbors.append(
                    PuzzleState(tuple(new_board_list), self, move_char, self.g_score + 1)
                )

        return neighbors


def solve_8_puzzle(initial_board):
    goal_board = (1, 2, 3, 4, 5, 6, 7, 8, 0)
    initial_state = PuzzleState(tuple(initial_board))

    open_list = []
    heapq.heappush(open_list, initial_state)
    closed_set = set()

    while open_list:
        current_state = heapq.heappop(open_list)

        if current_state.board == goal_board:
            path = []
            while current_state:
                path.append(current_state.board)
                current_state = current_state.parent
            return path[::-1]

        if current_state.board in closed_set:
            continue

        closed_set.add(current_state.board)

        for neighbor in current_state.get_neighbors():
            if neighbor.board not in closed_set:
                heapq.heappush(open_list, neighbor)

    return None


def print_solution(path):
    if path:
        for i, state in enumerate(path):
            print(f"Move {i}:")
            for r in range(0, 9, 3):
                print(f"{state[r]} {state[r+1]} {state[r+2]}")
            print("-" * 10)
    else:
        print("No solution found.")


if __name__ == "__main__":
    initial_board = [1, 2, 3, 4, 0, 5, 7, 8, 6]
    solution_path = solve_8_puzzle(initial_board)
    print_solution(solution_path)
