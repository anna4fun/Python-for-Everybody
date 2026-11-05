from typing import List

class Solution:
    def insertionSort(self, nums: List[int]) -> List[int]:
        # insertion sort: sort values in the list in ascending order from left to right
        # insertion sort requires 2 pointers
        # pointer 1: temp_loc, from 1 to last index of the list,
        #            every iteration we take the nums[temp_loc] out as bench,
        #            and compare every item LEFT of it with bench
        # pointer 2: lookback_loc, from temp_loc - 1 to 0 (right to left),
        #            if nums[lookback_loc] > bench, move it right;
        #            Key: since temp_loc move from left to right,
        #                 everything left of temp_loc should be ** sorted already **
        #            so when nums[lookback_loc] <= bench hit, it means this round of pointer 2's job is finished
        #            Remeber to put bench back to the right place after pointer 2's job is done
        
        for temp_loc in range(1, len(nums)):
            bench = nums[temp_loc]
            lookback_loc = temp_loc - 1
            # let's see where shall we insert bench into nums[0:temp_loc], from right(big) to left(small)
            while lookback_loc >= 0:
                if nums[lookback_loc] > bench:
                    nums[lookback_loc+1] = nums[lookback_loc]
                    lookback_loc -= 1
                else:
                    # nums[lookback_loc] <= bench
                    break
            # insert bench back to nums
            # if stop at lookback_loc >= 0 AND nums[lookback_loc] <= bench, bench should go to lookback_loc
            # else, lookback_loc = -1, then bench goes to 0
            # in both cases, bench goes to index lookback_loc+1
            nums[lookback_loc+1] = bench

        return nums 

s = Solution()
print(s.insertionSort([2,4,1,3]))
print(s.insertionSort([0]))
print(s.insertionSort([-1, 0]))
