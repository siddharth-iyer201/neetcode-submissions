class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        result = set()
        for i in range(len(nums)):
            a = nums[i]
            seen = set()
            for j in range(i + 1, len(nums)):
                b = nums[j]
                c = -(a + b)
                if c in seen:
                    result.add(tuple(sorted([a, b, c])))
                seen.add(b)
        print(result)
        result = list(result)
        return [list(entry) for entry in result]