# LeetCode 739: Daily Temperatures (Medium)
# Approach: a stack holds the days still waiting for a warmer temperature.
# Time: O(n), Space: O(n)


class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        n = len(temperatures)
        answer = [0] * n
        stack: list[int] = []

        for i, temp in enumerate(temperatures):
            while stack and temp > temperatures[stack[-1]]:
                prev_idx = stack.pop()
                answer[prev_idx] = i - prev_idx
            stack.append(i)

        return answer


if __name__ == "__main__":
    temperatures = list(map(int, input("Enter temperatures: ").split()))
    print(Solution().dailyTemperatures(temperatures))
