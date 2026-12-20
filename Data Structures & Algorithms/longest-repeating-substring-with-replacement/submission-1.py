class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = {}
        left = 0
        longest = 0

        for right, char in enumerate(s):
            if char not in count:
                count[char] = 0
            count[char] += 1

            to_be_replaced = (right - left + 1) - max(count.values())
            while to_be_replaced > k:
                count[s[left]] -= 1
                left += 1
                to_be_replaced = (right - left + 1) - max(count.values())

            longest = max(longest, right - left + 1)
            
        return longest