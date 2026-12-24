class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        k=0

        for i in range(len(nums)):
            if nums[i] != val:
               nums[k]=nums[i]
               k+=1
        return k 


    # if nums[i] not equal to the given value
    # bring it to the first position 
