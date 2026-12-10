class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        dic={v:i for i,v in enumerate(nums)}
        for old,new in operations:
            index=dic[old]
            nums[index]=new
            dic.pop(old)
            dic[new]=index
        return nums