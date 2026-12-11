class Solution {
public:
    int sumOfUnique(vector<int>& nums) {
        sort(nums.begin(), nums.end());

        vector<int>ans;
        for(int i = 0; i < nums.size(); i++){
            if(i < nums.size() - 1 && nums[i] == nums[i+1]){
                continue;
            }else if(i == 0 || nums[i] != nums[i-1]){
                ans.push_back(nums[i]);
            }
        }

        int sum = 0;

        for(int i = 0; i < ans.size(); i++){
            sum += ans[i];
        }

        return sum;
    }
};