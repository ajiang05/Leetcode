class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        We want all the zero to be at the left and we want all 2 to be on the right
        We keep a left and a right pointer for the zero and for the 2
        """
        l = 0
        r = len(nums)-1
        i = 0

        while i<=r:
            if nums[i]==0:
                nums[i],nums[l] = nums[l], nums[i]
                l+=1
                i+=1
            elif nums[i]==2:
                nums[i],nums[r] = nums[r],nums[i]
                r-=1
            else:
                i+=1
        
        return nums
        