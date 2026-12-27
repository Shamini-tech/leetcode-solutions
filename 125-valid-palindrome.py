# LeetCode 125: Valid Palindrome
# Approach: two pointers move inward, skipping non-alphanumeric characters.
# Time: O(n), Space: O(1)


class Solution:
    def isPalindrome(self, s: str) -> bool:
        left = 0
        right = len(s) - 1

        while left < right:
            if not s[left].isalnum():
                left += 1
            elif not s[right].isalnum():
                right -= 1
            elif s[left].lower() != s[right].lower():
                return False
            else:
                left += 1
                right -= 1

        return True


if __name__ == "__main__":
    s = input("Enter a string: ")
    print(Solution().isPalindrome(s))
