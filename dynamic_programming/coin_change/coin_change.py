import math


class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        coins_used = [math.inf] * (amount + 1)
        coins_used[0] = 0
        for i in range(1, amount + 1):
            min_amount_of_coins = math.inf
            for c in coins:
                if c <= i:
                    coins_used[i] = min(coins_used[i], coins_used[i-c] + 1)
        if coins_used[-1] == math.inf:
            return -1
        return coins_used[-1]


if __name__ == "__main__":
    s = Solution()
    for coins, amount, want in [([1, 2, 5], 11, 3), ([2], 3, -1), ([1], 0, 0), ([1, 3, 4], 6, 2), ([186, 419, 83, 408], 6249, 20)]:
        got = s.coinChange(coins, amount)
        print(got == want, got, want)
