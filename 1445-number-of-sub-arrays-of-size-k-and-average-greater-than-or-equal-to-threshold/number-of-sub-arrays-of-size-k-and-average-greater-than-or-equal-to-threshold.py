class Solution:
    def numOfSubarrays(self, arr: list[int], k: int, threshold: int) -> int:
        
        left = 0
        right = k
        total_avg = 0

        current_total = 0
        for i in range(right):
            current_total += arr[i]
        
        avg = current_total/k

        if avg >= threshold:
            total_avg +=1
        
        while right < len(arr):
            current_total -= arr[left]
            left +=1

            current_total += arr[right]
            right +=1

            avg = current_total/k

            if avg >= threshold:
                total_avg +=1
        

        return total_avg
