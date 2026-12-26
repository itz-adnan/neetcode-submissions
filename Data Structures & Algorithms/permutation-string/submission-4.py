class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        for i in range(len(s2)-len(s1)+1):
            chars = list(s1)
            left = i
            right = left + len(s1)
            count = 0
            for c in range(left, right):
                if s2[c] not in chars:
                    break
                else:
                    count += 1
                    chars.remove(s2[c])
                    if count == len(s1):
                        return True

        return False

        