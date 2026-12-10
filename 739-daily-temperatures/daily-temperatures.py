class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:

        stack = []

        n = len(temperatures)

        ans = [0] * n

        for i in range(n):

            while stack and temperatures[i] > temperatures[stack[-1]]:

                previous = stack.pop()

                ans[previous] = i - previous

            stack.append(i)

        return ans