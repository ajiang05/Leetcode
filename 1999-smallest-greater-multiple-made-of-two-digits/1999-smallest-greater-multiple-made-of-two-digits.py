class Solution:
    def findInteger(self, k: int, digit1: int, digit2: int) -> int:
        """
        We want to find the num that is divisible by using digit1 or digit2
        """
        limit = (2**31)-1

        def backtrack(num,base):
            if num>limit:
                return -1
            if num%k==0 and num>k:
                return num
            if base>limit:
                return -1

            
            
            one = backtrack(num*10+digit1,base*10)
            two = backtrack(num*10+digit2,base*10)

            if one==-1 or two==-1:
                return max(two,one)
            else:
                return min(one,two)
        
        return backtrack(0,1)
            

            
            