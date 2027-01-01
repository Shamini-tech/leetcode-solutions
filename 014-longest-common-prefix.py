# LeetCode 14: Longest Common Prefix
# Approach: check each character of the first word against all other words.
# Time: O(total characters), Space: O(number of words) for the slice


class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        if not strs:
            return ""

        for i, char in enumerate(strs[0]):
            for s in strs[1:]:
                if i >= len(s) or s[i] != char:
                    return strs[0][:i]

        return strs[0]


if __name__ == "__main__":
    strs = input("Enter words separated by spaces: ").split()
    print(Solution().longestCommonPrefix(strs))
