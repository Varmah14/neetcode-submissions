class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dp = [float("inf")] * (amount + 1)
        dp[0] = 0
        for i in coins:
            for den in range(i,amount+1):
                dp[den] = min(dp[den],dp[den-i] + 1)
        return dp[-1] if dp[-1] != float("inf") else -1
             
