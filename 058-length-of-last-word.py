# LeetCode 58: Length of Last Word
# Approach: skip trailing spaces, then count backwards to the next space.
# Time: O(n), Space: O(1)


class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        i = len(s) - 1
        length = 0

        while i >= 0 and s[i] == " ":
            i -= 1

        while i >= 0 and s[i] != " ":
            length += 1
            i -= 1

        return length


if __name__ == "__main__":
    s = input("Enter a sentence: ")
    print(Solution().lengthOfLastWord(s))
