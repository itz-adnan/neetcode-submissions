from collections import Counter

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        target = Counter(s1)
        window = Counter(s2[:len(s1)])

        if target == window:
            return True

        for i in range(len(s1), len(s2)):
            window[s2[i]] += 1

            left_char = s2[i - len(s1)]
            window[left_char] -= 1
            if window[left_char] == 0:
                del window[left_char]

            if target == window:
                return True

        return False

        # for i in range(len(s2)-len(s1)+1):
        #     chars = list(s1)
        #     left = i
        #     right = left + len(s1)
        #     count = 0
        #     for c in range(left, right):
        #         if s2[c] not in chars:
        #             break
        #         else:
        #             count += 1
        #             chars.remove(s2[c])
        #             if count == len(s1):
        #                 return True

        # return False

        