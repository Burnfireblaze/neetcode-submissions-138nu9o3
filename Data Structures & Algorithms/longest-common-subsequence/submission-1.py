class Solution:
    def bruteForceLongestCommonSubsequence(self, text1, text2):
        def dfs(i, j):
            if i == len(text1) or j == len(text2):
                return 0
            if text1[i] == text2[j]:
                return 1 + dfs(i + 1, j + 1)
            return max(dfs(i + 1, j), dfs(i, j + 1))

        return dfs(0, 0)
    def longestCommonSubsequenceTopDown(self, text1, text2):
        """
        :type text1: str
        :type text2: str
        :rtype: int
        """
        m, n = len(text1), len(text2)
        memo = [[-1] * n for _ in range(m)]

        def dfs(i, j):
            if i == m or j == n:
                return 0
            if memo[i][j] != -1:
                return memo[i][j]

            if text1[i] == text2[j]:
                memo[i][j] = 1 + dfs(i + 1, j + 1)
            else:
                memo[i][j] = max(dfs(i + 1, j), dfs(i, j + 1))
            return memo[i][j]

        return dfs(0, 0)
    def lcs_top_down(self, text1, text2):
        sys.setrecursionlimit(5000)
        m, n = len(text1), len(text2)
        memo = [[-1] * n for _ in range(m)]                 # Step 1: memo

        def dfs(i, j):
            if i == m or j == n:                            # Step 2: base case
                return 0
            if memo[i][j] != -1:
                return memo[i][j]
            if text1[i] == text2[j]:
                memo[i][j] = 1 + dfs(i + 1, j + 1)          # Step 3: recursive calls
            else:
                memo[i][j] = max(dfs(i + 1, j), dfs(i, j + 1))
            return memo[i][j]

        return dfs(0, 0)                                    # Step 5: first call

    def lcs_bottom_up(self, text1, text2):
        m, n = len(text1), len(text2)
        dp = [[0] * (n + 1) for _ in range(m + 1)]
        # Steps 1 + 2: table, base cases = 0

        for i in range(m - 1, -1, -1):
            # Step 4: big -> small
            for j in range(n - 1, -1, -1):
                if text1[i] == text2[j]:
                    dp[i][j] = 1 + dp[i + 1][j + 1]
                    # Step 3: dfs(...) -> dp[...]
                else:
                    dp[i][j] = max(dp[i + 1][j], dp[i][j + 1])

        return dp[0][0]
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        """
        :type text1: str
        :type text2: str
        :rtype: int
        """
        m, n = len(text1), len(text2)
        prev = [0] * (n + 1)       # Steps 1 + 2: table, base cases = 0

        for i in range(m - 1, -1, -1):                      # Step 4: big -> small
            curr = [0] * (n + 1)
            for j in range(n - 1, -1, -1):
                if text1[i] == text2[j]:
                    curr[j] = 1 + prev[j + 1]         # Step 3: dfs(...) -> dp[...]
                else:
                    curr[j] = max(curr[j+1], prev[j])
            prev = curr
        return prev[0]