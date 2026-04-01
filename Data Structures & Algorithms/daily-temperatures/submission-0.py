class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        res = [0 for i in range(len(temperatures))]
        for i in range(len(temperatures) - 1, -1, -1):
            if stack and temperatures[i] < stack[-1][0]:
                res[i] = stack[-1][1] - i
            else:
                while stack and temperatures[i] >= stack[-1][0]:
                    stack.pop()
                if stack:
                    res[i] = stack[-1][1] - i
            stack.append((temperatures[i], i))
        return res

    