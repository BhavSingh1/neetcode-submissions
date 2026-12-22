class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # nums.sort()
        # best, curr = 0, 1

        # for i in range(len(nums) - 1):
        #     if nums[i] + 1 == nums[i+1]:
        #         curr += 1
        #     elif nums[i] == nums[i]:
        #         continue
        #     else:
        #         curr = 1
        #     best = max(best, curr)
        # return best


        numSet = set(nums) #Remove duplicates
        longest = 0

        for n in numSet:
            if n - 1 not in numSet:
                length = 0
                while (n + length) in numSet:
                    length  += 1
                longest = max(longest, length)
        return longest

