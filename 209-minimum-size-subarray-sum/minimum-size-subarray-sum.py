class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        left = 0
        n = len(nums)
        min_len = float('inf')   
        window_sum = 0


        for right in range(n):

            window_sum += nums[right]

            while window_sum >= target:
                min_len = min(min_len,right-left+1)
                window_sum -=nums[left]
                left+=1

        return 0 if min_len == float('inf') else min_len