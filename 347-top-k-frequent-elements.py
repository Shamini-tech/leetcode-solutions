# LeetCode 347: Top K Frequent Elements (Medium)
# Approach: put each number in a bucket by frequency, then read from the top.
# Time: O(n), Space: O(n)

from collections import Counter


class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        n = len(nums)
        buckets = [[] for _ in range(n + 1)]

        for num, freq in Counter(nums).items():
            buckets[freq].append(num)

        result: list[int] = []
        for freq in range(n, 0, -1):
            for num in buckets[freq]:
                result.append(num)
                if len(result) == k:
                    return result

        return result


if __name__ == "__main__":
    nums = list(map(int, input("Enter numbers separated by spaces: ").split()))
    k = int(input("Enter k: "))
    print(Solution().topKFrequent(nums, k))
