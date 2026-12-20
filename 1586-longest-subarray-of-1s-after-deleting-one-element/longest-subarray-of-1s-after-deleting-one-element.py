class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        
        left = 0

        zeros_count = 0
        max_len = 0
        for right in range(len(nums)):

            if nums[right] == 0:
                zeros_count +=1
            
            while nums[right] == 0 and zeros_count > 1:

                if nums[left] == 0:
                    zeros_count -=1
                
                left +=1
            
            current_window = right-left
            max_len = max(max_len,current_window)
        
        return max_len