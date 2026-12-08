
class Solution:
    def minimumAverageDifference(self, nums: List[int]) -> int:
        total = sum(nums)
        prefix_sum = 0
        min_diff = float('inf')
        result = 0
        n = len(nums)

        for i in range(n):
            prefix_sum += nums[i]

            left_avg = prefix_sum // (i + 1)

            right_count = n - i - 1

            if right_count > 0:
                right_avg = (total - prefix_sum) // right_count
            else:
                right_avg = 0

            diff = abs(left_avg - right_avg)

            if diff < min_diff:
                min_diff = diff
                result = i

        return result
