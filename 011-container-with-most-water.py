# LeetCode 11: Container With Most Water (Medium)
# Approach: two pointers; move the one at the shorter line inward.
# Time: O(n), Space: O(1)


class Solution:
    def maxArea(self, height: list[int]) -> int:
        left, right = 0, len(height) - 1
        best = 0

        while left < right:
            width = right - left
            if height[left] < height[right]:
                best = max(best, width * height[left])
                left += 1
            else:
                best = max(best, width * height[right])
                right -= 1

        return best


if __name__ == "__main__":
    height = list(map(int, input("Enter heights separated by spaces: ").split()))
    print(Solution().maxArea(height))
