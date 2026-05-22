#Method 1 - Brute force (O(n^2))

class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        n = len(nums)

        for i in range(n-1):
            for j in range(i+1,n):
                if nums[i]==nums[j]:
                    return True
        return False
    
#Method 2 - Sort and compare adjacent element (O(nlogn))

class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        nums.sort()
        n = len(nums)

        for i in range(1,n):
            if nums[i]==nums[i-1]:
                return True
        return False
    
#Method 3 - hash set (O(n)) [OPTIMAL SOLUTION] - prefer this

class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        seen = set()

        for num in nums: 
            if num in seen:
                return True
            seen.add(num)
        return False

#method 4 - hash table (O(n)) [OPTIMAL SOLUTION]
    #gives more detail with the count of each element
    # used for frequency count, character count, grouping etc

class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        seen = {}

        for num in nums: 
            if num in seen and seen[num]>=1:
                return True
            seen[num] = seen.get(num,0) + 1 #0 bc if initially num dont have fcount, it returns 0
        return False