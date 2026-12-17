
class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)

        left = [1] + [2] * (n - 1)
        right = left[::-1]

        # Longest arithmetic subarray ending at i
        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left[i] = left[i - 1] + 1

        # Longest arithmetic subarray starting at i
        for i in range(n - 3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                right[i] = right[i + 1] + 1

        ans = max(left[n - 2], right[1]) + 1

        # Try changing each middle element
        for i in range(1, n - 1):
            d, rem = divmod(nums[i + 1] - nums[i - 1], 2)

            curr = max(left[i - 1], right[i + 1]) + 1

            if rem == 0:
                a = 1
                b = 1

                if i > 1 and nums[i - 1] - nums[i - 2] == d:
                    a = left[i - 1]

                if i + 2 < n and nums[i + 2] - nums[i + 1] == d:
                    b = right[i + 1]

                curr = max(curr, a + b + 1)

            ans = max(ans, curr)

        return ans
