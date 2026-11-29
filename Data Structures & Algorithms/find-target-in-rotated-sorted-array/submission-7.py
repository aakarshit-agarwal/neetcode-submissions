class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left = 0
        right = len(nums)-1

        while left < right:
            mid = (left+right)//2
            if nums[mid] <= nums[right]:
                right = mid
            else:
                left = mid + 1
        
        pivot = left

        if pivot > 0 and nums[0] <= target <= nums[pivot-1]:
            left, right = 0, pivot -1
        else:
            left, right = pivot, len(nums)-1

        while left <= right:
            mid = (left+right)//2
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1

        return -1