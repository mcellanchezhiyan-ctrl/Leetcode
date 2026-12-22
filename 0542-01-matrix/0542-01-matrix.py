class Solution:
    def updateMatrix(self, mat: list[list[int]]) -> list[list[int]]:
        m, n = len(mat), len(mat[0])
        inf = m + n
        dist = [[0 if mat[r][c] == 0 else inf for c in range(n)] for r in range(m)]

        # Pass 1: check top and left neighbors
        for r in range(m):
            for c in range(n):
                if dist[r][c] > 0:
                    if r > 0:
                        dist[r][c] = min(dist[r][c], dist[r - 1][c] + 1)
                    if c > 0:
                        dist[r][c] = min(dist[r][c], dist[r][c - 1] + 1)

        # Pass 2: check bottom and right neighbors
        for r in range(m - 1, -1, -1):
            for c in range(n - 1, -1, -1):
                if dist[r][c] > 0:
                    if r < m - 1:
                        dist[r][c] = min(dist[r][c], dist[r + 1][c] + 1)
                    if c < n - 1:
                        dist[r][c] = min(dist[r][c], dist[r][c + 1] + 1)

        return dist