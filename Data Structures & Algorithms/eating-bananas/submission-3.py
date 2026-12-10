class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)

        def canFinish(piles, h, k):
            for pile in piles:
                if h < 0:
                    return False
                hours = math.ceil(pile / k)
                h -= hours

            return h >= 0

        while l <= r:
            k = (l + r) // 2
            print(l, k, r)
            if canFinish(piles, h, k):
                r = k - 1
            else:
                l = k + 1
        
        return l