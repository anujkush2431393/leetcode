from typing import List


class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)

        pref_nums = [0] * (n + 1)
        pref_cost = [0] * (n + 1)
        for i in range(n):
            pref_nums[i + 1] = pref_nums[i] + nums[i]
            pref_cost[i + 1] = pref_cost[i] + cost[i]

        total_cost = pref_cost[n]
        dp = [0] * (n + 1)

        # Compute bottom-up from right to left in O(n^2)
        for l in range(n - 1, -1, -1):
            base_cost = pref_cost[l]
            suffix_penalty = k * (total_cost - base_cost)
            best = float("inf")
            for r in range(l, n):
                cur = pref_nums[r + 1] * (pref_cost[r + 1] - base_cost) + dp[r + 1]
                if cur < best:
                    best = cur
            dp[l] = best + suffix_penalty

        return dp[0]