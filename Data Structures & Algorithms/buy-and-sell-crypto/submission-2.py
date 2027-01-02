class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l=prices[0]
        maxp=0
        for i in range(1,len(prices)):
            r=prices[i]
            maxp=max(maxp,r-l)
            if l>prices[i]:
                l=prices[i]
        return max(maxp,0)