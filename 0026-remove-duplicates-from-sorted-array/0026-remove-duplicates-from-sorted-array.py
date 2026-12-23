class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        k = 1
        for i in range(1, len(nums)):
            if nums[i] != nums[k-1]:
                nums[k] = nums[i]
                k+=1
        return k

# How does it work?
# - i: Searches for the next unique element.
# - k: Tracks where the next unique element should be placed.
# - nums[k-1]: Represents the last unique element we have stored.

"""Naive approach"""
# class Solution:
#     def removeDuplicates(self, nums: list[int]) -> int:
#         ans = []

#         for i in range(len(nums)-1):
#             if nums[i] != nums[i+1]:
#                 ans.append(nums[i])

#         ans.append(nums[-1])

#         for i in range(len(ans)):
#             nums[i] = ans[i]

#         return len(ans)