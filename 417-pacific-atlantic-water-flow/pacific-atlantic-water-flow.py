class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:

        m = len(heights)
        n = len(heights[0])

        pacific = set()
        atlantic = set()

        def dfs(i, j, visited):

            visited.add((i, j))

            directions = [(1,0), (-1,0), (0,1), (0,-1)]

            for dx, dy in directions:

                x = i + dx
                y = j + dy

                if (0 <= x < m and 0 <= y < n and
                    (x, y) not in visited and
                    heights[x][y] >= heights[i][j]):

                    dfs(x, y, visited)

        for i in range(m):
            dfs(i, 0, pacific)
            dfs(i, n-1, atlantic)

        for j in range(n):
            dfs(0, j, pacific)
            dfs(m-1, j, atlantic)

        return [list(cell) for cell in pacific & atlantic]