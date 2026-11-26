class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}

        for i in nums:
            freq[i] = freq.get(i,0) +1
        
        buckets = [[] for i in range(len(nums)+1)]

        for key,value in freq.items():
            buckets[value].append(key)
        
        result=[]
        for i in range(len(buckets)-1 , 0 , -1):
            for num in buckets[i]:
                result.append(num)
                if len(result)==k: return result
        
        return []

        
        



    
        