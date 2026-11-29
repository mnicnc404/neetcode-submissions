class Solution:
    def calPoints(self, operations: List[str]) -> int:
        res = 0
        s = []
        for o in operations:
            if o == '+':
                cur = sum(s[-2:])
                res += cur
                s.append(cur)
            elif o == 'D':
                cur = s[-1] * 2
                res += cur 
                s.append(cur)
            elif o == 'C':
                res -= s.pop()
            else:
                cur = int(o)
                res += cur
                s.append(cur)
        return res
        