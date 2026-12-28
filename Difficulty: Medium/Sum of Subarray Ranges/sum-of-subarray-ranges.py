class Solution:
    def subarrayRanges(self, arr):
        n = len(arr)
        max_sum = 0
        min_sum = 0
        stack = []

        # Sum of subarray maximums
        for i in range(n + 1):
            while stack and (i == n or arr[stack[-1]] < arr[i]):
                j = stack.pop()
                left = j - stack[-1] if stack else j + 1
                right = i - j
                max_sum += arr[j] * left * right

            if i < n:
                stack.append(i)

        stack = []

        # Sum of subarray minimums
        for i in range(n + 1):
            while stack and (i == n or arr[stack[-1]] > arr[i]):
                j = stack.pop()
                left = j - stack[-1] if stack else j + 1
                right = i - j
                min_sum += arr[j] * left * right

            if i < n:
                stack.append(i)

        return max_sum - min_sum