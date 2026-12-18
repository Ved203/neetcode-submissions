
class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        
        nums.sort()     # Need to sort the array it needfull in the TWO sum pattern 
        result = []     # We want to store the pairs

        for i in range(len(nums)-2):

            if i > 0 and nums[i] == nums[i - 1]:
                continue       # we can neglate the duplicate pair

            #initialize the pointers

            left = i + 1
            right = len(nums) - 1

            while left < right:

                total = nums[i] + nums[left] + nums[right]

                if total == 0:
                    result.append([nums[i], nums[left], nums[right]])

                    left += 1        # here when we got total at first then need to 
                    right -= 1       # move the both pointers    

                    
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1

                   
                    while left < right and nums[right] == nums[right + 1]:
                        right -= 1

                elif total < 0:
                    left += 1

                else:
                    right -= 1

        return result
        