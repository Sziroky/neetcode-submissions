class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # We will build a hashmap that stores value:index inside
        hashmap = {}
        # We will iterate over the nums
        for i in range(len(nums)):
            # Check what we are looking for
            look = target - nums[i]
            # If 'look' inside hashmap keys return 
            if look in hashmap.keys():
                return [hashmap[look], i]
            hashmap[nums[i]] = i


        
        
       