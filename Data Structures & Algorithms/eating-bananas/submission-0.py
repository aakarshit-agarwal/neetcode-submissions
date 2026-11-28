class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        def get_eating_time(rate):
            time = 0
            for pile in piles:
                time += -(pile // -rate)
            return time
        
        maxPile = max(piles)
        start = 1
        end = maxPile

        while start <= end:
            mid = (start + end) // 2
            if get_eating_time(mid) <= h:
                end = mid -1
            else:
                start = mid + 1

        if start <= maxPile:
            return start



