
class Solution {
public:
    int minLights(vector<int>& lights) {
        int n = lights.size();

        vector<int> diff(n + 1, 0);

        // Step 1: Mark coverage of existing bulbs
        for (int i = 0; i < n; i++) {
            int v = lights[i];

            if (v > 0) {
                int l = max(0, i - v);
                int r = min(n - 1, i + v);

                diff[l]++;
                diff[r + 1]--;
            }
        }

        // Step 2: Greedy + Prefix Sum
        int curr = 0;
        int ans = 0;

        for (int i = 0; i < n; i++) {
            curr += diff[i];

            // Position is not illuminated
            if (curr == 0) {
                ans++;

                // New bulb at i + 1 covers i, i+1, i+2
                diff[i + 1]++;
                diff[min(n, i + 3)]--;
            }
        }

        return ans;
    }
};
