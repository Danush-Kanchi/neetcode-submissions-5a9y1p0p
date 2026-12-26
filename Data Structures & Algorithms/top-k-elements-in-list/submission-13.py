class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        bucket=[[] for _ in range(len(nums)+1)]
        result=[]
        freq={}
        for n in nums:
            freq[n]=freq.get(n,0)+1
        for n,f in freq.items():
            bucket[f].append(n)
        for i in range(len(nums),0,-1):
            for n in bucket[i]:
                result.append(n)
                if len(result)==k:
                    return result