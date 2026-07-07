class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ast = ord('a')
        def to_arr(s):
            a = [0 for _ in range(26)]
            print('before', a)
            for c in s:
                print(c, ord(c) - ast)
                a[ord(c) - ast] += 1
            print('after', a)
            return ','.join(str(z) for z in a)

        res = []
        dn = {}
        for s in strs:
            k = to_arr(s)
            print(s, k)
            if k in dn:
                res[dn[k]].append(s)
            else:
                res.append([s])
                dn[k] = len(res) - 1
        print(dn)
        return res
            


            