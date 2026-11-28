class Solution:
    def trap(self, height: List[int]) -> int:
        n=len(height)
        total=0
        left=0
        right=n-1
        left_max=height[left]
        right_max=height[right]

        for i in range(n):
            if height[left]<height[right]:
                left_max=max(left_max,height[left])
                total+=left_max-height[left]
                left+=1
            else:
                right_max=max(right_max,height[right])
                total+=right_max-height[right]
                right-=1
        return total