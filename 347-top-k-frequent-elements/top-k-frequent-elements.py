class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        from collections import defaultdict
        ans=[]
        freq=defaultdict(int)
        for num in nums:
            freq[num]+=1
        sortedfreq=sorted(freq.items(),key=lambda x: x[1],reverse=True)
        list1=list(sortedfreq)
        for i in range(k):
            ans.append(list1[i][0])
        return ans



        