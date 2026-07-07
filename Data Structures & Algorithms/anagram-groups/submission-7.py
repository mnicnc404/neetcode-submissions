class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ast = ord('a')
        d = {}
        for s in strs:
            cnts = [0] * 26
            for c in s:
                cnts[ord(c) - ast] += 1
            k = tuple(cnts)
            if k in d:
                d[k].append(s)
            else:
                d[k] = [s]
        return list(d.values())
            


            