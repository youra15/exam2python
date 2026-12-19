def palindrome_partitioner(s: str) -> int:
    dp = [0] + [len(s)] * len(s)
    for i in range(1, len(s) + 1):
        for j in range(i):
            if s[j:i] == s[j:i][::-1]:
                dp[i] = min(dp[i], dp[j] + 1)
    return dp[-1] - 1
