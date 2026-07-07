class MinHeap:
    
    def __init__(self):
        self.heap = []
        # height: O(n) = log(2)n
        
    def _parent_idx(self, idx):
        return (idx - 1) // 2

    def _left_idx(self, idx):
        return idx * 2 + 1

    def _right_idx(self, idx):
        return idx * 2 + 2

    def push(self, val: int) -> None:
        self.heap.append(val)
        idx = len(self.heap) - 1
        while idx > 0:
            pidx = self._parent_idx(idx)
            if self.heap[idx] < self.heap[pidx]:
                self.heap[idx], self.heap[pidx] = self.heap[pidx], self.heap[idx]
                idx = pidx
            else:
                break

    def _heapify_down(self, idx):
        ismall = idx
        while True:
            lidx = self._left_idx(idx)
            ridx = self._right_idx(idx)
            if lidx < len(self.heap) and self.heap[lidx] < self.heap[ismall]:
                ismall = lidx
            if ridx < len(self.heap) and self.heap[ridx] < self.heap[ismall]:
                ismall = ridx
            if idx == ismall:
                break
            self.heap[idx], self.heap[ismall] = self.heap[ismall], self.heap[idx]
            idx = ismall

    def pop(self) -> int:
        if not self.heap:
            return -1
        res = self.heap[0]
        self.heap[0] = self.heap[-1]
        self.heap.pop(-1)
        if self.heap:
            self._heapify_down(0)
        return res

    def top(self) -> int:
        if not self.heap:
            return -1
        return self.heap[0]

    def heapify(self, nums: List[int]) -> None:
        self.heap = nums[:]
        for i in range(len(self.heap) // 2 - 1, -1, -1):
            self._heapify_down(i)
