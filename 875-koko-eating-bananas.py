# LeetCode 875: Koko Eating Bananas (Medium)
# Approach: binary search for the smallest speed that finishes within h hours.
# Time: O(n log m), where m is the largest pile; Space: O(1)


class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        left, right = 1, max(piles)

        while left < right:
            mid = left + (right - left) // 2
            hours = sum((pile + mid - 1) // mid for pile in piles)

            if hours <= h:
                right = mid
            else:
                left = mid + 1

        return left


if __name__ == "__main__":
    piles = list(map(int, input("Enter pile sizes: ").split()))
    h = int(input("Enter hours: "))
    print(Solution().minEatingSpeed(piles, h))
