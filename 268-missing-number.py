# LeetCode 268: Missing Number
# Approach: expected sum of 0..n minus the actual sum.
# Time: O(n), Space: O(1)


class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        n = len(nums)
        return n * (n + 1) // 2 - sum(nums)


if __name__ == "__main__":
    nums = list(map(int, input("Enter numbers separated by spaces: ").split()))
    print(Solution().missingNumber(nums))
