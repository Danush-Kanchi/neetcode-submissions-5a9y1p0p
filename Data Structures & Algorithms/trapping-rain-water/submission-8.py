class Solution:
    def trap(self, height: List[int]) -> int:
        l=0
        r=len(height)-1
        lmax=height[l]
        rmax=height[r]
        res=0
        while l<=r:
            if lmax<rmax:
                lmax=max(lmax,height[l])
                res+=lmax-height[l]
                l+=1
            else:
                rmax=max(rmax,height[r])
                res+=rmax-height[r]
                r-=1
        return res