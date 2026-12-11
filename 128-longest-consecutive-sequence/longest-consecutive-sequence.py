class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        num_set=set(nums)
        ml=0
        for num in num_set:
            if num-1 not in num_set:
                curr_num=num
                curr_len=1
                while curr_num+1 in num_set:
                    curr_num+=1
                    curr_len+=1
                ml=max(ml,curr_len)
        return ml
        