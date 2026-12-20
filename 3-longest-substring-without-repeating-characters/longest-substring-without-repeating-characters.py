class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        left = 0
        max_len = 0
        last_index = {}


        for right in range(len(s)):

            if s[right] in last_index and last_index[s[right]] >= left:
                left =last_index[s[right]] +1
            
            last_index[s[right]] =right
            
            current_len = right-left +1
            max_len = max(current_len,max_len)

        
        return max_len
