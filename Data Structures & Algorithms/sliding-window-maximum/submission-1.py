class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        l = r = 0 

        qu = deque()
        ans = []


        while r < len(nums):
          

            while qu  and nums[qu[-1]] < nums[r]:
                qu.pop()
            qu.append(r)

            if l > qu[0]:
                qu.popleft()

            if (r + 1) >= k:
                ans.append(nums[qu[0]])
                l += 1
            r += 1




        return ans

