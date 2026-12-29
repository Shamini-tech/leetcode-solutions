# LeetCode 283: Move Zeroes
# Approach: swap each non-zero number forward to the next open position.
# Time: O(n), Space: O(1)


class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        left = 0

        for right in range(len(nums)):
            if nums[right] != 0:
                if left != right:
                    nums[left], nums[right] = nums[right], nums[left]

                left += 1


if __name__ == "__main__":
    nums = list(map(int, input("Enter numbers separated by spaces: ").split()))
    Solution().moveZeroes(nums)
    print(nums)
