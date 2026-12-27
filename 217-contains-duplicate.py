# LeetCode 217: Contains Duplicate
# Approach: keep a set of numbers seen so far; a repeat means a duplicate.
# Time: O(n), Space: O(n)


class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        seen = set()

        for num in nums:
            if num in seen:
                return True
            seen.add(num)

        return False


if __name__ == "__main__":
    nums = list(map(int, input("Enter numbers separated by spaces: ").split()))
    print(Solution().containsDuplicate(nums))
