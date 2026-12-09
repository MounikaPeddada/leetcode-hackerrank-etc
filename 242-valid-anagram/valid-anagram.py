class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if(len(s)!=len(t)):
            return False
        from collections import defaultdict
        freqs=defaultdict(int)
        freqt=defaultdict(int)
        for i in range(len(s)):
            freqs[s[i]]+=1
            freqt[t[i]]+=1
        if(freqs==freqt):
            return True
        else:
            return False
    
        