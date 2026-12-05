class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = dict()
        longestString = 0
        left = 0
        maxFrequency = 0
        
        for right in range(len(s)):
            count[s[right]] = count.get(s[right], 0) + 1
            maxFrequency = max(maxFrequency, count[s[right]])
            while (right - left + 1) - maxFrequency > k:
                count[s[left]] -= 1
                left += 1
            longestString = max(longestString, right - left + 1)
            right += 1
        return longestString