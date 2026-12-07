class Solution {
public:
    int trap(vector<int>& h) {
        if(h.size() < 2)
            return 0;

        int l = 0, r = h.size()-1;

        int lMost = h[l], rMost = h[r], ans = 0;


        while (l < r){

            if (lMost < rMost){
                l++;
                lMost= max(h[l],lMost);
                ans+=lMost - h[l];
            }
            else{
                r--;
                rMost= max(h[r],rMost);
                ans+= rMost - h[r];
            }
        }

        return ans;


    }
};
