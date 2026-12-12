
class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort()
        
        n = len(nums)
        a, b = nums[0], nums[1]
        c, d = nums[n - 2], nums[n - 1]
        
        x = 10**5
        
        return max(a * b * x, c * d * x, -a * d * x)
