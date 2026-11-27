class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        new_nums=set(nums)
        longest = 0

        for x in new_nums:
            if x-1 not in new_nums:
                length = 0

                while x+length in new_nums:
                    length+=1
                
                longest = max(length , longest)
        
        return longest 

     
    
