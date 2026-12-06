from collections import deque

class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:

        m = len(grid)
        n = len(grid[0])

        queue = deque()
        fresh = 0

        for i in range(m):
            for j in range(n):

                if grid[i][j] == 2:
                    queue.append((i, j))

                elif grid[i][j] == 1:
                    fresh += 1

        minutes = 0
        directions = [(1,0), (-1,0), (0,1), (0,-1)]

        while queue and fresh > 0:

            for _ in range(len(queue)):

                i, j = queue.popleft()

                for dx, dy in directions:

                    x = i + dx
                    y = j + dy

                    if (0 <= x < m and 0 <= y < n and
                        grid[x][y] == 1):

                        grid[x][y] = 2
                        fresh -= 1
                        queue.append((x, y))

            minutes += 1

        return minutes if fresh == 0 else -1