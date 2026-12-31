# LeetCode 13: Roman to Integer
# Approach: subtract a symbol if the next one is larger, otherwise add it.
# Time: O(n), Space: O(1)


class Solution:
    def romanToInt(self, s: str) -> int:
        values = {
            "I": 1,
            "V": 5,
            "X": 10,
            "L": 50,
            "C": 100,
            "D": 500,
            "M": 1000,
        }

        total = 0
        n = len(s)

        for i in range(n):
            if i + 1 < n and values[s[i]] < values[s[i + 1]]:
                total -= values[s[i]]
            else:
                total += values[s[i]]

        return total


if __name__ == "__main__":
    s = input("Enter a Roman numeral: ").strip().upper()
    print(Solution().romanToInt(s))
