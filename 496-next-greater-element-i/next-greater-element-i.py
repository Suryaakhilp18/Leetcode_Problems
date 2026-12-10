class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:

        stack = []
        nge = {}

        for i in nums2:

            while stack and i >stack[-1]:
                nge[stack[-1]] = i
                stack.pop()

            stack.append(i)

        for i in stack:
            nge[i] = -1

        return [nge[i] for i in nums1]