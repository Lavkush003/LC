
class Solution {
public:
    int maxProfit(int n, vector<vector<int>>& edges,
                  vector<int>& score) {

        vector<int> need(n, 0);

        // Store prerequisites for each node
        for (auto &e : edges) {
            int u = e[0];
            int v = e[1];

            need[v] |= (1 << u);
        }

        int total = 1 << n;

        // DP initialization
        vector<int> dp(total, -1);
        dp[0] = 0;

        // Iterate through all masks
        for (int mask = 0; mask < total; mask++) {

            if (dp[mask] == -1)
                continue;

            int pos = __builtin_popcount(mask) + 1;

            // Try selecting every unprocessed node
            for (int i = 0; i < n; i++) {

                // Check whether node is already processed
                if (mask & (1 << i))
                    continue;

                // Check whether all prerequisites are processed
                if ((mask & need[i]) == need[i]) {

                    int newMask = mask | (1 << i);

                    int profit = dp[mask] + score[i] * pos;

                    dp[newMask] = max(dp[newMask], profit);
                }
            }
        }

        return dp[total - 1];
    }
};
