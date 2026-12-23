class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        k = 1
        for i in range(1, len(nums)):
            if nums[i] != nums[k-1]:
                nums[k] = nums[i]
                k+=1
        return k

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