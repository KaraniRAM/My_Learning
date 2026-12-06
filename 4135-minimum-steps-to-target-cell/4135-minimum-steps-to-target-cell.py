class Solution:
    def minStepsToTarget(self, grid: list[list[int]], target: list[int]) -> int:
       
        from collections import deque


        m, n = len(grid), len(grid[0])

        q = deque()
        visi = set()

        dirs = [
            (-1, 0, 1),
            (0, 1, 2),
            (1, 0, 4),
            (0, -1, 8)
        ]

        for r in range(m):
            for c in range(n):
                if (r == 0 and grid[r][c] & 1) or \
                   (c == n-1 and grid[r][c] & 2) or \
                   (r == m-1 and grid[r][c] & 4) or \
                   (c == 0 and grid[r][c] & 8):

                    q.append((r, c, 1))
                    visi.add((r, c))

        while q:
            r, c, steps = q.popleft()

            if [r, c] == target:
                return steps

            for dr, dc, bit in dirs:
                nr, nc = r + dr, c + dc

                if 0 <= nr < m and 0 <= nc < n:
                    if grid[r][c] & bit and (nr, nc) not in visi:
                        visi.add((nr, nc))
                        q.append((nr, nc, steps + 1))

        return -1
 