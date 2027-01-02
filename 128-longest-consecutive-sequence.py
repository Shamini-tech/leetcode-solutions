# LeetCode 128: Longest Consecutive Sequence (Medium)
# Approach: count upward only from numbers that start a sequence.
# Time: O(n), Space: O(n)


class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        num_set = set(nums)
        best = 0

        for num in num_set:
            if num - 1 not in num_set:
                current = num
                length = 1
                while current + 1 in num_set:
                    current += 1
                    length += 1
                best = max(best, length)

        return best


if __name__ == "__main__":
    nums = list(map(int, input("Enter numbers separated by spaces: ").split()))
    print(Solution().longestConsecutive(nums))
