class MyStack:

    def __init__(self):
        self.mq = deque()  # main
        self.sq = deque()  # support

    def push(self, x: int) -> None:
        self.sq.append(x)
        while self.mq:
            self.sq.append(self.mq.popleft())
        self.mq, self.sq = self.sq, self.mq

    def pop(self) -> int:
        return self.mq.popleft()

    def top(self) -> int:
        return self.mq[0]

    def empty(self) -> bool:
        return len(self.mq) == 0
        


# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()