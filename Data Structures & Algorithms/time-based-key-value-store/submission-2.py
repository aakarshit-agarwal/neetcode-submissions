class TimeMap:

    def __init__(self):
        self.store = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.store.keys():
            self.store[key] = []
        self.store[key].append((value, timestamp))

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.store.keys():
            return ""
        all_values = self.store[key]

        left = 0
        right = len(all_values)

        while left < right:
            mid = (left+right)//2
            if all_values[mid][1] <= timestamp:
                left = mid +1
            else:
                right = mid

        return all_values[left-1][0] if left > 0 else ""
