class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ast = ord('a')
        def to_arr(s):
            a = [0 for _ in range(26)]
            for c in s:
                a[ord(c) - ast] += 1
            return ','.join(str(z) for z in a)

        res = []
        dn = {}
        for s in strs:
            k = to_arr(s)
            if k in dn:
                res[dn[k]].append(s)
            else:
                res.append([s])
                dn[k] = len(res) - 1
        return res
            


            