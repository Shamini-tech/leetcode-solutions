# LeetCode 20: Valid Parentheses
# Approach: push opening brackets on a stack and match each closing bracket.
# Time: O(n), Space: O(n)


class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        brackets = {")": "(", "]": "[", "}": "{"}

        for char in s:
            if char in brackets:
                if not stack or stack[-1] != brackets[char]:
                    return False
                stack.pop()
            else:
                stack.append(char)

        return len(stack) == 0


if __name__ == "__main__":
    s = input("Enter brackets: ")
    print(Solution().isValid(s))
