class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        """
        We want to find the longest increaitn subsequence then replace
        THe issue with this is that there can be two connecting ones
        1,2,3,0,7,8,9
        """
        n = len(nums)
        left,right = n*[1],n*[1]
        
        if n==1:
            return 1
        

        for i in range(1,len(nums)):
            if nums[i]>=nums[i-1]:
                left[i] = left[i-1]+1

        for i in range(len(nums)-2,-1,-1):
            if nums[i]<=nums[i+1]:
                right[i] = right[i+1]+1
        
        longest = max(left[n-2]+1,right[1]+1)

        for i in range(1,len(nums)-1):
            longest = max(longest,left[i-1]+1,right[i+1]+1)

            if nums[i-1]<=nums[i+1]:
                longest = max(longest,left[i-1]+1+right[i+1])
   

        
        return longest

