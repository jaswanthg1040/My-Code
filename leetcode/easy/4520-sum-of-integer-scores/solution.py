class Solution:
    def scoresSum(self, nums: list[int]) -> int:
        total = 0
        for n in nums:
            s = sorted(str(n))
            i = 0 
            while i < len(s):
                j = i
                while j < len(s) and s[j] == s[i]:
                    j += 1
                diff = j - i
                if diff >= 2:
                    total += int(s[i])* diff
                i = j
        return total