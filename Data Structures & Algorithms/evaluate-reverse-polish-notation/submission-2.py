class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        nums = []
        for t in tokens:
            if t == '+':
                b = nums.pop()
                a = nums.pop()
                nums.append(a + b)
            elif t == '-':
                b = nums.pop()
                a = nums.pop()
                nums.append(a - b)
            elif t == '*':
                b = nums.pop()
                a = nums.pop()
                nums.append(a * b)
            elif t == '/':
                b = nums.pop()
                a = nums.pop()
                nums.append(int(a / b))
            else:
                nums.append(int(t))
            
        return nums[0]