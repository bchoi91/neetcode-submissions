class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        dups = 0
        for num1 in nums:
            count = 0
            for num2 in nums:
                if num1 == num2:
                    count += 1
            if count > 1: 
                dups +=1
        if dups > 1:
            return True
        else:
            return False