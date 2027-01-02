# LeetCode 167: Two Sum II - Input Array Is Sorted (Medium)
# Approach: two pointers move inward until the sum matches the target.
# Time: O(n), Space: O(1)


class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        left, right = 0, len(numbers) - 1

        while left < right:
            total = numbers[left] + numbers[right]
            if total == target:
                return [left + 1, right + 1]
            if total < target:
                left += 1
            else:
                right -= 1

        return []


if __name__ == "__main__":
    numbers = list(map(int, input("Enter a sorted list: ").split()))
    target = int(input("Enter target: "))
    print(Solution().twoSum(numbers, target))
