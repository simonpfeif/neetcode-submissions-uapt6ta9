class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        n = len(position)
        pairs = [(position[i], speed[i]) for i in range(n)]
        pairs.sort(reverse=True)
        stack = []

        for p, s in pairs:
            time = (target - p) / s
            if not stack or stack[-1] < time:
                stack.append(time)
        return len(stack)



# position:
# 1, 4
# 4, 6
# 7, 8
# 10, 10

# 0, 1, 4, 7
# 1, 3, 6, 8
# 2, 5, 8, 9
# 3, 7, 10, 10

# stack:
# 10
# 5
# 3