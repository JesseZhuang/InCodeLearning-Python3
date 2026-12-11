class Solution:
    def max_distance(self, position: list[int], m: int) -> int:
        """Binary search the largest feasible minimum gap.

        Sorting takes O(n log n); each of O(log D) checks scans O(n), where
        D is the distance between the end positions. The sorted copy uses O(n)
        space.
        """
        positions = sorted(position)
        low, high = 1, positions[-1] - positions[0]

        while low < high:  # O(log D) candidate distances
            distance = (low + high + 1) // 2
            balls = 1
            last_position = positions[0]

            for current in positions[1:]:  # O(n) greedy feasibility check
                if current - last_position >= distance:
                    balls += 1
                    last_position = current
                    if balls == m:
                        break

            if balls == m:
                low = distance
            else:
                high = distance - 1

        return low
