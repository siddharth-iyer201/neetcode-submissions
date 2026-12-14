class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        distances = []
        for point in points:
            x1, y1 = point
            d = self.distance(x1, y1, 0, 0)
            distances.append((-1 * d, x1, y1))
        
        heapq.heapify(distances)
        while len(distances) > k:
            heapq.heappop(distances)
        
        result = []

        for d, x, y in distances:
            result.append([x, y])
        return result

    
    def distance(self, x1, y1, x2, y2):
        return math.sqrt((x1 - x2)**2 + (y1 - y2)**2)