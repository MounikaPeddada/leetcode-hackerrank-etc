class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        w=0
        for num in nums:
            if num!=0:
                nums[w]=num
                w+=1
        for i in range(w,len(nums)):
            nums[i]=0
        return nums
        