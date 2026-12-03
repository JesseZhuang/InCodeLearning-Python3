"""LeetCode 1970: Last Day Where You Can Still Cross."""

from collections import deque


class Solution:
    def latestDayToCrossBfs(self, row: int, col: int, cells: list[list[int]]) -> int:
        """Binary search the day and test reachability with BFS.

        Time: O(row * col * log(row * col)); space: O(row * col).
        """
        flood_day = [[0] * col for _ in range(row)]
        for day, (r, c) in enumerate(cells, start=1):
            flood_day[r - 1][c - 1] = day

        low, high = 0, len(cells)
        latest = 0
        while low <= high:
            day = (low + high) // 2
            if self._can_cross(day, row, col, flood_day):
                latest = day
                low = day + 1
            else:
                high = day - 1
        return latest

    @staticmethod
    def _can_cross(day: int, row: int, col: int, flood_day: list[list[int]]) -> bool:
        # Each cell is visited at most once, so this check is O(row * col) time and space.
        visited = [[False] * col for _ in range(row)]
        queue = deque()
        for c in range(col):
            if flood_day[0][c] > day:
                visited[0][c] = True
                queue.append((0, c))

        directions = ((1, 0), (-1, 0), (0, 1), (0, -1))
        while queue:
            r, c = queue.popleft()
            if r == row - 1:
                return True
            for dr, dc in directions:  # Four neighbors per cell: O(1) work per visit.
                nr, nc = r + dr, c + dc
                if (
                    0 <= nr < row
                    and 0 <= nc < col
                    and not visited[nr][nc]
                    and flood_day[nr][nc] > day
                ):
                    visited[nr][nc] = True
                    queue.append((nr, nc))
        return False

    def latestDayToCrossUnionFind(self, row: int, col: int, cells: list[list[int]]) -> int:
        """Undo floods and join neighboring land with disjoint sets.

        Time: O(row * col * alpha(row * col)); space: O(row * col).
        """
        total = row * col
        top, bottom = total, total + 1
        parent = list(range(total + 2))
        size = [1] * (total + 2)
        land = [[False] * col for _ in range(row)]
        directions = ((1, 0), (-1, 0), (0, 1), (0, -1))

        for i in range(total - 1, -1, -1):
            r, c = cells[i][0] - 1, cells[i][1] - 1
            land[r][c] = True
            cell = r * col + c
            if r == 0:
                self._union(parent, size, cell, top)
            if r == row - 1:
                self._union(parent, size, cell, bottom)

            for dr, dc in directions:  # Four neighbors give O(1) unions per opened cell.
                nr, nc = r + dr, c + dc
                if 0 <= nr < row and 0 <= nc < col and land[nr][nc]:
                    self._union(parent, size, cell, nr * col + nc)

            if self._find(parent, top) == self._find(parent, bottom):
                # Reopening cells[i] restores the grid after i flood days.
                return i
        return 0

    @staticmethod
    def _find(parent: list[int], node: int) -> int:
        while parent[node] != node:
            parent[node] = parent[parent[node]]
            node = parent[node]
        return node

    @classmethod
    def _union(cls, parent: list[int], size: list[int], a: int, b: int) -> None:
        root_a, root_b = cls._find(parent, a), cls._find(parent, b)
        if root_a == root_b:
            return
        if size[root_a] < size[root_b]:
            root_a, root_b = root_b, root_a
        parent[root_b] = root_a
        size[root_a] += size[root_b]
