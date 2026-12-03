from collections import deque

class Solution:
    def nearestExit(self, maze: list[list[str]], entrance: list[int]) -> int:
        rows, cols = len(maze), len(maze[0])
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        start = (entrance[0], entrance[1])
        queue = deque([(start[0], start[1], 0)])  # (row, col, steps)
        visited = {start}

        while queue:
            row, col, steps = queue.popleft()
            for dr, dc in directions:
                nr, nc = row + dr, col + dc

                if not (0 <= nr < rows and 0 <= nc < cols):
                    continue
                if maze[nr][nc] == '+' or (nr, nc) in visited:
                    continue

                # Empty border cell that isn't the entrance (it's already in visited)
                if nr == 0 or nr == rows - 1 or nc == 0 or nc == cols - 1:
                    return steps + 1

                visited.add((nr, nc))
                queue.append((nr, nc, steps + 1))

        return -1