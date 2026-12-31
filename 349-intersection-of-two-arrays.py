# LeetCode 349: Intersection of Two Arrays
# Approach: keep values from nums2 that are also in a set of nums1.
# Time: O(n + m), Space: O(n + m)


class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        set1 = set(nums1)
        result = set()

        for num in nums2:
            if num in set1:
                result.add(num)

        return list(result)


if __name__ == "__main__":
    nums1 = list(map(int, input("Enter first list: ").split()))
    nums2 = list(map(int, input("Enter second list: ").split()))
    print(Solution().intersection(nums1, nums2))
