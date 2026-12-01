class Solution:
    def increasingTriplet(self, nums: list[int]) -> bool:
        n = len(nums)
        first = second = float('inf')
        for i in range(n):
            if nums[i] < first:
                first = nums[i]
            elif first < nums[i] < second:
                second = nums[i]
            elif nums[i] > second:
                return True
        return False