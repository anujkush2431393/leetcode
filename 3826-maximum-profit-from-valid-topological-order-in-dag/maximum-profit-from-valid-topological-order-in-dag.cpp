#include <vector>
#include <algorithm>
#include <climits>

using namespace std;

class Solution {
public:
    int maxProfit(int n, vector<vector<int>>& edges, vector<int>& score) {
        vector<int> prereq(n, 0);
        for (const auto& e : edges) {
            int u = e[0], v = e[1];
            prereq[v] |= (1 << u);
        }

        int full_mask = 1 << n;
        const long long NEG_INF = LLONG_MIN / 4;
        vector<long long> dp(full_mask, NEG_INF);
        dp[0] = 0;

        for (int mask = 0; mask < full_mask; ++mask) {
            if (dp[mask] == NEG_INF) continue;
            int pos = __builtin_popcount(static_cast<unsigned int>(mask)) + 1;

            for (int u = 0; u < n; ++u) {
                if ((mask & (1 << u)) == 0 && (prereq[u] & mask) == prereq[u]) {
                    int next_mask = mask | (1 << u);
                    long long gain = static_cast<long long>(score[u]) * pos;
                    dp[next_mask] = max(dp[next_mask], dp[mask] + gain);
                }
            }
        }

        return static_cast<int>(dp[full_mask - 1]);
    }
};