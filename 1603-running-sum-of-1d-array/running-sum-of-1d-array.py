class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        new_list = []
        sum = 0
        for i in nums:
            sum += i
            new_list.append(sum)
        return new_list



