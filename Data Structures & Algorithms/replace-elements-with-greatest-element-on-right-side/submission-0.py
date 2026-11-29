class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        cur = -1
        for i in range(len(arr) - 1, -1, -1):
            tmp = arr[i]
            arr[i] = cur
            cur = max(tmp, cur)
        return arr