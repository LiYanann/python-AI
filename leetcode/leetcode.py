# 最大面积
def maxArea(height1):
    left = 0
    right = len(height1) - 1
    max_area = 0
    
    while left < right:
        width = right - left
        current_height = min(height1[left], height1[right])
        current_area = width * current_height
        max_area = max(max_area, current_area)
        
        if height1[left] < height1[right]:
            left += 1
        else:
            right -= 1
    
    return max_area

# 直接调用测试
print(maxArea([1,8,6,2,5,4,8,3,7]))
print(maxArea([1,1]))