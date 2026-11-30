class Solution:
    def secondsToRemoveOccurrences(self, s: str) -> int:
        """
        We keep track of a max 
        We keep track of once we hit a one
        """
        num_zero = 0
        max_sec = 0

        for c in s:
            if c=='0':
                num_zero+=1
            elif num_zero>0:
                max_sec = max(max_sec+1,num_zero)
        
        return max_sec