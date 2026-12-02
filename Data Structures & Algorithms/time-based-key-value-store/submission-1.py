class TimeMap:

    def __init__(self):
        self.store = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.store.keys():
            self.store[key] = []
        self.store[key].insert(0, (value, timestamp))

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.store.keys():
            return ""
        all_values = self.store[key]

        left = 0
        right = len(all_values)-1

        while left < right:
            mid = (left+right)//2
            if all_values[mid][1] > timestamp:
                left = mid + 1
            else:
                right = mid

        return all_values[right][0] if right >= 0 and all_values[right][1] <= timestamp else ""
