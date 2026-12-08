class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        freq={}
        for i,num in enumerate(nums):
            x=target-num
            if x in freq:
                return[i,freq[x]]
            freq[num]=i
            
        return []

        