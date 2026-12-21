class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        
        left = 0
        right = len(s1)
        s1_freq = {}
        s2_freq = {}

        k = len(s1)
        if len(s1) > len(s2):
            return False
    
        for ch in range(k):
            if s1[ch] in s1_freq:
                s1_freq[s1[ch]] +=1
            else:
                s1_freq[s1[ch]] = 1
        

        for i in range(k):
            if s2[i] in s2_freq:
                s2_freq[s2[i]] +=1
            else:
                s2_freq[s2[i]] =1
        
        if s1_freq == s2_freq:
            return True
        
        while right < len(s2):

            s2_freq[s2[left]] -=1
            if s2_freq[s2[left]] == 0:
                del s2_freq[s2[left]]

            if s2[right] in s2_freq:
                s2_freq[s2[right]] +=1
            else:
                s2_freq[s2[right]] =1

            if s1_freq == s2_freq:
                return True
            left +=1
            right +=1



        return False





