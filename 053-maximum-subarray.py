# LeetCode 53: Maximum Subarray (Medium)
# Approach: Kadane's algorithm; extend the current run or start a new one.
# Time: O(n), Space: O(n) because nums[1:] makes a copy


class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        current_sum = best_sum = nums[0]

        for num in nums[1:]:
            current_sum = max(num, current_sum + num)
            best_sum = max(best_sum, current_sum)

        return best_sum


if __name__ == "__main__":
    nums = list(map(int, input("Enter numbers separated by spaces: ").split()))
    print(Solution().maxSubArray(nums))
