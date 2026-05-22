# Method 1 - Brute Force approach (O(n^2))

class Solution:
    def twoSum_Brute_Force(self, nums: List[int], target: int) -> List[int]:
        n = len(nums)

        for i in range(n-1):
            for j in range(i+1,n):
                if nums[i]+nums[j] == target:
                    return [i,j]
        return[] #no solution 
    

# Method 2 - Two pass Hash Table 

    def twoSum_two_pass_hash_table(self, nums: List[int], target: int) -> List[int]:
        numMap = {} #hash table
        n = len(nums)

        for i in range(n):
            numMap[nums[i]] = i #initializing hash table
        
        for i in range(n):
            complement = target - nums[i]
            
            if complement in numMap and numMap[complement]!=i: #check duplicates
                return [i,numMap[complement]]
        return[]

# Method 3 - One pass Hash Table [OPTIMAL SOLUTION]

    def twoSum_one_pass_hash_table(self, nums: List[int], target: int) -> List[int]:
        numMap = {} #hash table
        n = len(nums)
        
        for i in range(n):
            complement = target - nums[i]
            
            if complement in numMap:
                return [numMap[complement],i] 
            numMap[nums[i]] = i
        return[]
