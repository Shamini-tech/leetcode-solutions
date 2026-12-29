# LeetCode 169: Majority Element
# Approach: Boyer-Moore voting; different values cancel each other out.
# Time: O(n), Space: O(1)


class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        count = 0
        candidate = None

        for num in nums:
            if count == 0:
                candidate = num

            if num == candidate:
                count += 1
            else:
                count -= 1

        return candidate


if __name__ == "__main__":
    nums = list(map(int, input("Enter numbers separated by spaces: ").split()))
    print(Solution().majorityElement(nums))
