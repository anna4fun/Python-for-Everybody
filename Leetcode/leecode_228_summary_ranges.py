class Solution:

    @staticmethod
    def range2str(range_list: list[int]) -> str:
        if len(range_list) == 1:
            return str(range_list[0])
        else:
            return str(range_list[0]) + '->' + str(range_list[-1])

    def summaryRanges(self, nums: list[int]) -> list[str]:
        output = []
        num_int = len(nums)
        if num_int == 0: 
            return output

        # start iterating nums with index i = 0
        start_index = 0
        current_range = []
        while start_index <= num_int-1:          
            current_range.append(nums[start_index])
            
            # now find the end number and index of the current_range
            end_index = start_index+1
            
            if end_index >= num_int:
                 # means start_index have iterate to the last element OR the only element of the nums and it's a start of a new range
                 # then we append this single element to the output array
                 output.append(self.range2str(current_range))
                 return output
            
            # this while loop is only responsible for finding end_index and add current_range numbers
            while end_index <= num_int-1:
                end_num_candidate = nums[end_index]
                if end_num_candidate == current_range[-1]+1:
                    # within the current range
                    current_range.append(end_num_candidate)
                    end_index += 1
                else:
                    # skip number found, end of current range
                    break
                
            # append the current_range str
            # has to happen outside the while loop or the last current_range will be lost
            output.append(self.range2str(current_range))

            # since end_index are already outside of the last current_range, let start_index take its value
            start_index = end_index
            current_range = []
        return output


            

        
