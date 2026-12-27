# LeetCode 704: Binary Search
# Approach: check the middle and discard the half that can't contain the target.
# Time: O(log n), Space: O(1)


class Solution:
    def search(self, nums: list[int], target: int) -> int:
        left = 0
        right = len(nums) - 1

        while left <= right:
            mid = (left + right) // 2

            if nums[mid] == target:
                return mid

            elif nums[mid] < target:
                left = mid + 1

            else:
                right = mid - 1

        return -1


if __name__ == "__main__":
    nums = list(map(int, input("Enter sorted numbers separated by spaces: ").split()))
    target = int(input("Enter target: "))
    print(Solution().search(nums, target))
