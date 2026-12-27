# LeetCode 1: Two Sum
# Approach: store each number's index in a hash map and look for the complement.
# Time: O(n), Space: O(n)


class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {}

        for i, num in enumerate(nums):
            complement = target - num

            if complement in seen:
                return [seen[complement], i]

            seen[num] = i


if __name__ == "__main__":
    nums = list(map(int, input("Enter numbers separated by spaces: ").split()))
    target = int(input("Enter target: "))
    print(Solution().twoSum(nums, target))
