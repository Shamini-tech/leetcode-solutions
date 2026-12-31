# LeetCode 136: Single Number
# Approach: XOR everything; matching pairs cancel out to 0.
# Time: O(n), Space: O(1)


class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        result = 0
        for num in nums:
            result ^= num
        return result


if __name__ == "__main__":
    nums = list(map(int, input("Enter numbers separated by spaces: ").split()))
    print(Solution().singleNumber(nums))
