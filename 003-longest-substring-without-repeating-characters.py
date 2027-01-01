# LeetCode 3: Longest Substring Without Repeating Characters (Medium)
# Approach: sliding window; move left past the last copy of a repeated character.
# Time: O(n), Space: O(k), where k is the number of distinct characters


class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        last_seen = {}
        left = 0
        best = 0

        for right, ch in enumerate(s):
            if ch in last_seen and last_seen[ch] >= left:
                left = last_seen[ch] + 1
            last_seen[ch] = right
            best = max(best, right - left + 1)

        return best


if __name__ == "__main__":
    s = input("Enter a string: ")
    print(Solution().lengthOfLongestSubstring(s))
