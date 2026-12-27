# LeetCode 242: Valid Anagram
# Approach: count the letters in s, then use up those counts with t.
# Time: O(n), Space: O(k), where k is the number of distinct characters


class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        count = {}

        for char in s:
            count[char] = count.get(char, 0) + 1

        for char in t:
            if char not in count or count[char] == 0:
                return False

            count[char] -= 1

        return True


if __name__ == "__main__":
    s = input("Enter first string: ")
    t = input("Enter second string: ")
    print(Solution().isAnagram(s, t))
