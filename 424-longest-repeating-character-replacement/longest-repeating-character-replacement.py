class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        left = 0

        freq = {}
        max_freq = 0
        max_len = 0
        for right in range(len(s)):

            if s[right] in freq:
                freq[s[right]] += 1
            else:
                freq[s[right]] = 1
            
            max_freq = max(freq.values())
            
            # current_len = right - left +1
            while (right - left + 1)-max_freq > k:

                freq[s[left]] -=1
                left +=1
            
            current_len = right - left +1
            max_len = max(current_len,max_len)
        
        return max_len