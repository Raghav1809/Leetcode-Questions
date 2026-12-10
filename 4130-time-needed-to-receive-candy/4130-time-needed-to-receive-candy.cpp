
class Solution {
public:
    int candyDistribution(int numAdults, int numChildren) {
        int adults = numAdults;
        int children = numChildren + 1;

        int time = 0;

        while (children > 0) {

            int childCandy = min(8, children);
            int adultCandy = min(4, adults);

            int remaining = 12 - childCandy - adultCandy;

            children -= childCandy;
            adults -= adultCandy;

            if (remaining > 0) {
                int extra = min(remaining, children);
                children -= extra;
                remaining -= extra;
            }

            if (remaining > 0) {
                adults -= min(remaining, adults);
            }

            if (children == 0)
                return time;

            time += 5;
        }

        return time;
    }
};
