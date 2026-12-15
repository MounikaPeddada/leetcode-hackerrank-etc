class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        from collections import defaultdict
        freq=defaultdict(int)
        for i,num in enumerate(nums):
            cn=target-num
            if cn in freq:
                return [freq[cn],i]
            freq[num]=i
        return []

        