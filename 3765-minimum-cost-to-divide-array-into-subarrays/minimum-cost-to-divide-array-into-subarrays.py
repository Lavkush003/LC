
class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)

        # Calculate prefix sums
        prefixNums = [0] * (n + 1)
        prefixCost = [0] * (n + 1)

        for i in range(n):
            prefixNums[i + 1] = prefixNums[i] + nums[i]
            prefixCost[i + 1] = prefixCost[i] + cost[i]

        # dp[i] = minimum cost to divide nums[i...n-1]
        dp = [float('inf')] * (n + 1)
        dp[n] = 0

        for i in range(n - 1, -1, -1):
            for j in range(i, n):

                numSum = prefixNums[j + 1]

                costSum = prefixCost[j + 1] - prefixCost[i]

                total = (
                    numSum * costSum
                    + k * (prefixCost[n] - prefixCost[i])
                    + dp[j + 1]
                )

                dp[i] = min(dp[i], total)

        return dp[0]
