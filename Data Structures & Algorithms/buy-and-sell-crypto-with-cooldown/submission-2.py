class Solution:
    def bruteMaxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        def dfs(i, holding):
            if i >= n:                                    # no days left (i+2 can overshoot)
                return 0

            if holding:
                sell = prices[i] + dfs(i + 2, False)      # receive price, skip next day (cooldown)
                skip = dfs(i + 1, True)                   # keep holding
                return max(sell, skip)
            else:
                buy = -prices[i] + dfs(i + 1, True)       # pay price, now holding
                skip = dfs(i + 1, False)                  # stay empty-handed
                return max(buy, skip)

        return dfs(0, False)
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        memo_free = [None] * n
        memo_hold = [None] * n
        def dfs(i, holding):
            if i >= n:                                    # no days left (i+2 can overshoot)
                return 0
            if holding:
                if memo_hold[i] is not None:
                    return memo_hold[i]
                sell = prices[i] + dfs(i + 2, False)      # receive price, skip next day (cooldown)
                skip = dfs(i + 1, True)                   # keep holding
                memo_hold[i] = max(sell, skip)
                return memo_hold[i]
            else:
                if memo_free[i] is not None:
                    return memo_free[i]
                buy = -prices[i] + dfs(i + 1, True)       # pay price, now holding
                skip = dfs(i + 1, False)                  # stay empty-handed
                memo_free[i] = max(buy, skip)
                return memo_free[i]
        return dfs(0,False)