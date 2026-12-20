class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        
        vowels = ['a','e','i','o','u']

        max_count = 0

        right = k
        left = 0
        count = 0
        for ch in range(right):

            if s[ch] in vowels:
                count +=1
        
        max_count = max(max_count,count)

        while right < len(s):

            if s[left] in vowels:
                count -=1
            
            left +=1
            
            if s[right] in vowels:
                count +=1
            right +=1

            max_count = max(max_count,count)
        

        return max_count

