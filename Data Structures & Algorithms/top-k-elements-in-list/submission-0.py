class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        for num in nums:
            freq[num] = freq.get(num , 0)+1
        
        sorted_vals = sorted(freq.items()  , key=lambda val: val[1] , reverse=True )

        return ([val[0] for val in sorted_vals[:k]])
       
