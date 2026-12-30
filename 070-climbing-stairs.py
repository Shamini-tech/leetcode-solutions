# LeetCode 70: Climbing Stairs
# Approach: ways(n) = ways(n - 1) + ways(n - 2), keeping only the last two.
# Time: O(n), Space: O(1)


class Solution:
    def climbStairs(self, n: int) -> int:
        if n <= 2:
            return n

        prev2, prev1 = 1, 2

        for _ in range(3, n + 1):
            prev2, prev1 = prev1, prev1 + prev2

        return prev1


if __name__ == "__main__":
    n = int(input("Enter number of stairs: "))
    print(Solution().climbStairs(n))
