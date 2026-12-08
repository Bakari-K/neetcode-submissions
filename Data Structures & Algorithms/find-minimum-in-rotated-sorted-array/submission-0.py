class Solution:
    def findMin(self, nums: List[int]) -> int:
        l = 0
        r = len(nums)-1
        mid = r // 2
        for _ in range(len(nums)):
            print("l:", nums[l], "mid:", nums[mid], "r:", nums[r])
            if r - l <= 2:
                return min(nums[l], nums[mid], nums[r])
            elif nums[r] > nums[l] and nums[r] >nums[mid]:
                return(nums[l])
            elif nums[mid] > nums[l] and nums[mid] > nums[r]:
                l = mid
                mid = (r+l)//2
            elif nums[l] > nums[mid] and nums[l] > nums[r]:
                r = mid
                mid = (r+l)//2
        return -1

# 1 2 3 4 5 6 7
# 7 1 2 3 4 5 6
# 3 4 5 6 7 1 2
# 2 3 4 5 6 7 1