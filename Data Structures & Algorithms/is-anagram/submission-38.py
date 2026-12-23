class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_freq = [0] * 26
        for c in s:
            s_freq[ord(c) - ord('a')] += 1
        
        t_freq = [0] * 26
        for c in t:
            t_freq[ord(c) - ord('a')] += 1
        
        for i in range(26):
            if s_freq[i] != t_freq[i]:
                return False
        
        return True