class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        
        max_avg = float('-inf')

        add = 0
        for e in range(0,k):
            add += nums[e]
        avg = add / k        
        if avg > max_avg:
            max_avg =avg


        i = 1
        j = k

        while j < len(nums):
            
            add -= nums[i-1]
            add += nums[j]
            avg = add / k

            if avg > max_avg:
                max_avg = avg
            
            i+=1
            j+=1
        
        return max_avg
