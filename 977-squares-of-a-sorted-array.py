# LeetCode 977: Squares of a Sorted Array
# Approach: the largest square is at one end; fill the result from the back.
# Time: O(n), Space: O(n) for the result


class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        n = len(nums)
        result = [0] * n
        left, right = 0, n - 1
        pos = n - 1

        while left <= right:
            left_sq = nums[left] * nums[left]
            right_sq = nums[right] * nums[right]

            if left_sq > right_sq:
                result[pos] = left_sq
                left += 1
            else:
                result[pos] = right_sq
                right -= 1
            pos -= 1

        return result


if __name__ == "__main__":
    nums = list(map(int, input("Enter a sorted list: ").split()))
    print(Solution().sortedSquares(nums))
