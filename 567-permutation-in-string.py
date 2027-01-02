# LeetCode 567: Permutation in String (Medium)
# Approach: fixed-size sliding window, tracking how many letter counts match.
# Time: O(n + m), Space: O(1)


class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        n, m = len(s1), len(s2)
        if n > m:
            return False

        delta = [0] * 26
        for i in range(n):
            delta[ord(s1[i]) - ord("a")] += 1
            delta[ord(s2[i]) - ord("a")] -= 1

        matches = delta.count(0)
        if matches == 26:
            return True

        for right in range(n, m):
            in_idx = ord(s2[right]) - ord("a")
            if delta[in_idx] == 0:
                matches -= 1
            delta[in_idx] -= 1
            if delta[in_idx] == 0:
                matches += 1

            out_idx = ord(s2[right - n]) - ord("a")
            if delta[out_idx] == 0:
                matches -= 1
            delta[out_idx] += 1
            if delta[out_idx] == 0:
                matches += 1

            if matches == 26:
                return True

        return False


if __name__ == "__main__":
    s1 = input("Enter s1 (lowercase): ")
    s2 = input("Enter s2 (lowercase): ")
    print(Solution().checkInclusion(s1, s2))
