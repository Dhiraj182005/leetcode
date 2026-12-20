class Solution:
    def minimumRecolors(self, blocks: str, k: int) -> int:
        
        left = 0
        right = k

        min_count = float('inf')

        current_count = 0
        for i in range(right):
            if blocks[i] == 'W':
                current_count +=1
        
        min_count = min(min_count,current_count)

        while right < len(blocks):

            if blocks[left] == 'W':
                current_count -=1
            left +=1

            if blocks[right] == 'W':
                current_count +=1
            right +=1

            min_count = min(current_count,min_count)
        
        return min_count