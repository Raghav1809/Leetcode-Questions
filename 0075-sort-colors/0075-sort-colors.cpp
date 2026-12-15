class Solution {
public:
    void sortColors(vector<int>& nums) {
        
        int zero = 0;
        int one = 0;
        int two = 0;

        // Count 0, 1 and 2
        for(int x : nums) {
            if(x == 0)
                zero++;
            else if(x == 1)
                one++;
            else
                two++;
        }

        // Put 0s
        int i = 0;

        while(zero--) {
            nums[i++] = 0;
        }

        // Put 1s
        while(one--) {
            nums[i++] = 1;
        }

        // Put 2s
        while(two--) {
            nums[i++] = 2;
        }
    }
};