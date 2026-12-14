class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        count=0
        cs=0
        from collections import defaultdict
        freq=defaultdict(int)
        freq[0]=1
        for num in nums:
            cs+=num
            count+=freq[cs-k]
            freq[cs]+=1
        return count
        