class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        a = dict()
        for z in s:
            if z not in a:
                a[z] = 1
            else:
                a[z] += 1
        for z in t:
            if z not in a:
                return False
            a[z] -= 1
            if a[z] == 0:
                del a[z]
        return sum(a.values()) == 0
        