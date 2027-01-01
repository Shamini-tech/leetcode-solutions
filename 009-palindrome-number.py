# LeetCode 9: Palindrome Number
# Approach: reverse the second half of the digits and compare.
# Time: O(log n), Space: O(1)


class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0 or (x % 10 == 0 and x != 0):
            return False

        reverted_half = 0
        while x > reverted_half:
            reverted_half = reverted_half * 10 + x % 10
            x //= 10

        return x == reverted_half or x == reverted_half // 10


if __name__ == "__main__":
    x = int(input("Enter an integer: "))
    print(Solution().isPalindrome(x))
