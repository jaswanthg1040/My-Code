class Solution:
    def maxLevel(self, x: int, fastRate: int, slowRate: int, t: int) -> int:
        j = 0
        while j < t:
            if x < 70:
                a = (70 - x)*fastRate
                if j +a <= t:
                    j += a
                    x = 70
                else:
                    a = (t-j)//fastRate
                    x += a
                    j = t
            else:
                b =  (t-j)//slowRate
                b = min(b,100-x)
                x += b
                j += (b*slowRate)
                break
        return x