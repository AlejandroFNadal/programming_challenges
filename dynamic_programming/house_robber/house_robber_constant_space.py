# O(1) space version
class Solution:
    def rob(self, nums: list[int]) -> int:
        """
        The solution can be expressed as a binary string, of robbing and not robbing.
        If I have robbed my current position, I cannot rob the next
        If I have not robber my current position, I can also decide to rob or not rob the next. robbing the next limits me for the uebernachste.
        """
        # acum = [0] * len(nums)
        first = 0
        second = 0
        for i in range(0, len(nums)):
            '''
            2 1 1 2
            f 2, s 1, c 1, c 3, f 1, s 3
            c 2, c 4
            '''
            if i == 0:
                first = nums[0]
                curr = first
            elif i == 1:
                second = nums[1] 
                curr = max(first, second)
            else:
                curr = nums[i]
                curr = max(curr + first, second)
                first = max(second, first) # from i + 1, first is i= i-1
                second = curr # and from i + 1, second is i 
        return curr
