class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        lst = []
        for idx, num in enumerate(nums):
            lst.append([num,idx])

        initial, final = 0, len(nums) - 1 
        lst.sort()

        while initial < final:
            if lst[initial][0] + lst[final][0] == target:
                return [min(lst[initial][1], lst[final][1]), max(lst[initial][1], lst[final][1])]
            elif lst[initial][0] + lst[final][0] > target:
                final -= 1
            else:
                initial += 1
    
        return []
                    
