"""
Given an array of integers nums and an integer target, return the indices i and j such that nums[i] + nums[j] == target and i != j.

You may assume that every input has exactly one pair of indices i and j that satisfy the condition.

Return the answer with the smaller index first.
"""



class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # keys are missing values, targets are indexes
        evil_hashmap = {}
        i = 0
        while i < len(nums):
            # is there another value which gives me this missing
            missing = target - nums[i]
            possible_pair = evil_hashmap.get(missing)
            if possible_pair is not None:
                # possible_pairs has been seen already, so it has to be smaller
                return [possible_pair, i]
            else:
                print(f"Val {missing} is not in hashmap")
                # there is nothing matching it yet, so we add 
                evil_hashmap[nums[i]] = i
            i += 1            
            print(evil_hashmap)


