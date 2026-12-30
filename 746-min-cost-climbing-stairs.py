# LeetCode 746: Min Cost Climbing Stairs
# Approach: cheapest way to reach each position, keeping only the last two.
# Time: O(n), Space: O(1)


class Solution:
    def minCostClimbingStairs(self, cost: list[int]) -> int:
        prev2, prev1 = 0, 0

        for i in range(2, len(cost) + 1):
            curr = min(prev1 + cost[i - 1], prev2 + cost[i - 2])
            prev2, prev1 = prev1, curr

        return prev1


if __name__ == "__main__":
    cost = list(map(int, input("Enter costs separated by spaces: ").split()))
    print(Solution().minCostClimbingStairs(cost))
