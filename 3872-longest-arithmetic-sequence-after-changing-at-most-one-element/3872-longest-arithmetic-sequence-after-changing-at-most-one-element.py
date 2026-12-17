class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        pref, suff = [2] * n, [2] * n
        pref[0] = suff[-1] = 1
        d = nums[1] - nums[0]
        for i in range(2, n):
            cd = nums[i] - nums[i - 1]
            if cd == d:
                pref[i] = pref[i - 1] + 1
            else:
                d = cd
        d = nums[-1] - nums[-2]
        for i in range(n - 3, -1, -1):
            cd = nums[i + 1] - nums[i]
            if cd == d:
                suff[i] = suff[i + 1] + 1
            else:
                d = cd
        ans = max(pref)
        for i in range(n):
            l = pref[i - 1] if i > 0 else 0
            r = suff[i + 1] if i < n - 1 else 0
            ans = max(ans, l + 1, r + 1)
            if 0 < i < n - 1:
                diff = nums[i + 1] - nums[i - 1]
                if diff % 2 != 0:
                    continue
                d = diff // 2
                if i > 1 and nums[i - 1] - nums[i - 2] != d:
                    l = 1
                if i < n - 2 and nums[i + 2] - nums[i + 1] != d:
                    r = 1
                ans = max(ans, l + r + 1)
        return ans