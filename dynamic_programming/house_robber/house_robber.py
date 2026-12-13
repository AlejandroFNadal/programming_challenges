class Solution:
    def rob(self, nums: list[int]) -> int:
        """
        The solution can be expressed as a binary string, of robbing and not robbing.
        If I have robbed my current position, I cannot rob the next
        If I have not robber my current position, I can also decide to rob or not rob the next. robbing the next limits me for the uebernachste.
        """
        acum = [[] for num in nums]
        for i in range(len(nums)):
            acum[i] = nums[i]
            two_before = 0
            if i - 2 >= 0:
                two_before = acum[i - 2] 
            acum[i] = two_before + nums[i]
            if i - 1 >= 0:
                acum[i] = max(acum[i], acum[i-1])
        if len(acum) == 1:
            return acum[0]
        else:
            return max(acum[-1], acum[-2])
