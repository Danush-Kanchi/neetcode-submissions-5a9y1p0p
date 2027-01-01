class Solution:
    def trap(self, height: List[int]) -> int:
        total=0
        prefix=[0]*len(height)
        postfix=[0]*len(height)
        max_val=0
        for i in range(len(height)):
            max_val=max(max_val,height[i])
            prefix[i]=max_val
        max_val=0
        for i in range(len(height)-1,-1,-1):
            max_val=max(max_val,height[i])
            postfix[i]=max_val
        for i in range(len(height)):
            water=min(prefix[i],postfix[i])-height[i]
            if water>0:
                total+=water
        return total