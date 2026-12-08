# class Solution:
#     def majorityElement(self, nums: list[int]) -> int:
#         n=len(nums)
#         mf=n//2
#         hashMap={}
#         for i in range(0,n):
#             hashMap[nums[i]]= hashMap.get(nums[i],0)+1
        
#         for num in hashMap:
#             if hashMap[num]> mf:
#                 return num


class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        count=0
        res=0
        for n in nums:
            if count==0:
                res=n
            count+=(1 if n==res else -1)
        return res
        