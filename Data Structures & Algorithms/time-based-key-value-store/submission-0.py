class TimeMap:
    def __init__(self):
        # Maps key -> list of [timestamp, value] in strictly increasing timestamp order
        self.store = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.store:
            self.store[key] = []
        self.store[key].append([timestamp, value])

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.store:
            return ""

        entries = self.store[key]
        left, right = 0, len(entries) - 1
        result = ""

        while left <= right:
            mid = (left + right) // 2
            mid_timestamp, mid_value = entries[mid]

            if mid_timestamp <= timestamp:
                
                result = mid_value
                left = mid + 1
            else:
                
                right = mid - 1

        return result