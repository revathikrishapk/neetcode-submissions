class Solution {
public:
    int climbStairs(int n) {
        if (n <= 1) return 1;
    
        int* dp = (int*)malloc((n + 1) * sizeof(int));
        dp[0] = 1; // 1 way to stay at the ground
        dp[1] = 1; // 1 way to reach the first step
    
        for (int i = 2; i <= n; i++) {
            dp[i] = dp[i - 1] + dp[i - 2];
        }
    
        int ans = dp[n];
        free(dp); 
        return ans;
    }
};
