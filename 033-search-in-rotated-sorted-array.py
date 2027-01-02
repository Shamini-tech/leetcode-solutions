# LeetCode 33: Search in Rotated Sorted Array (Medium)
# Approach: binary search; one half is always sorted.
# Time: O(log n), Space: O(1)
class Solution:
    def search(self, nums: list[int], target: int) -> int:
        left, right = 0, len(nums) - 1

        while left <= right:
            mid = (left + right) // 2

            if nums[mid] == target:
                return mid

            if nums[left] <= nums[mid]:
                if nums[left] <= target < nums[mid]:
                    right = mid - 1
                else:
                    left = mid + 1
            else:
                if nums[mid] < target <= nums[right]:
                    left = mid + 1
                else:
                    right = mid - 1

        return -1


if __name__ == "__main__":
    nums = list(map(int, input("Enter a rotated sorted list: ").split()))
    target = int(input("Enter target: "))
    print(Solution().search(nums, target))
