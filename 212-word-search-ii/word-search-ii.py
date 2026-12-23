
class Solution:
    def findWords(self, board: list[list[str]], words: list[str]) -> list[str]:
        trie = {}

        for word in words:
            node = trie
            for ch in word:
                node = node.setdefault(ch, {})
            node["#"] = word

        rows, cols = len(board), len(board[0])
        ans = []

        def dfs(r, c, node):
            ch = board[r][c]

            if ch not in node:
                return

            curr = node[ch]

            if "#" in curr:
                ans.append(curr.pop("#"))

            board[r][c] = "*"

            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc

                if 0 <= nr < rows and 0 <= nc < cols:
                    if board[nr][nc] != "*":
                        dfs(nr, nc, curr)

            board[r][c] = ch

            if not curr:
                del node[ch]

        for r in range(rows):
            for c in range(cols):
                dfs(r, c, trie)

        return ans
