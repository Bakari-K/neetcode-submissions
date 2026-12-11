class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l = 0
        r = len(nums)-1
        mid = r // 2
        for _ in range(len(nums)):
            print("l:", nums[l], "mid:", nums[mid], "r:", nums[r])
            if nums[l] == target:
                return l
            if nums[mid] == target:
                return mid
            if nums[r] == target:
                return r
            if nums[mid] > nums[l] and target < nums[mid] and target > nums[l]:
                r = mid
                mid = (r+l)//2
            elif nums[l] > nums[mid] and (target > nums[l] or target < nums[mid]):
                r = mid
                mid = (r+l)//2                
            else:
                l = mid
                mid = (r+l)//2
        return -1
# 1 2 3 4 5 6 7
# 6 7 1 2 3 4 5
# 4 5 6 7 1 2 3
# 2 3 4 5 6 7 1
        
        