# LeetCode 49: Group Anagrams (Medium)
# Approach: words with the same letter counts belong to the same group.
# Time: O(n * k), Space: O(n * k)

from collections import defaultdict


class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        groups = defaultdict(list)

        for s in strs:
            count = [0] * 26
            for ch in s:
                count[ord(ch) - ord("a")] += 1
            groups[tuple(count)].append(s)

        return list(groups.values())


if __name__ == "__main__":
    strs = input("Enter lowercase words separated by spaces: ").split()
    print(Solution().groupAnagrams(strs))
