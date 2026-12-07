class Solution:
    def minimumBuckets(self, hamster: str) -> int:
        n = len(hamster)
        if n == 1:
            if hamster[0] == '.':
                return 0
            return -1
        dp = [0] * (n)
        if hamster[0] == 'H':
            if hamster[1] == '.':
                dp[1] = 1
            else:
                return -1
        if hamster[-1] == 'H':
            if hamster[-2] == '.':
                dp[-2] = 1
            else:
                return -1
        for i in range(n):
            if hamster[i] == 'H':
                dp[i] = -1
        for i in range(1, n - 1):
            if dp[i] == -1:
                if dp[i - 1] == 1:
                    continue
                if dp[i + 1] == 0:
                    dp[i + 1] = 1
                elif dp[i - 1] == 0 and dp[i + 1] == -1:
                    dp[i - 1] = 1
                elif dp[i - 1] == -1 and dp[i + 1] == -1:
                    return -1
        ans = 0
        for i in dp:
            if i == 1:
                ans += 1
        return ans