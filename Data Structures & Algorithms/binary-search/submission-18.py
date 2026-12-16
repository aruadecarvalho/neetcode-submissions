class Solution:
    def binary_search(self, nums: List[int], target: int, l: int, r: int):
        if l > r:
            return -1

        m = (l + r) // 2
        if nums[m] == target:
            return m
        elif nums[m] > target:
            return self.binary_search(nums, target, l, m - 1)

        return self.binary_search(nums, target, m + 1, r)

    def search(self, nums: List[int], target: int) -> int:
        return self.binary_search(nums, target, 0, len(nums) - 1)