class BrowserHistory:

    def __init__(self, homepage: str):
        self.stack = [homepage]
        self.idx = 0
        

    def visit(self, url: str) -> None:
        self.stack = self.stack[:self.idx + 1]
        self.stack.append(url)
        self.idx += 1

    def back(self, steps: int) -> str:
        self.idx = max(0, self.idx - steps)
        return self.stack[self.idx]

    def forward(self, steps: int) -> str:
        self.idx = min(len(self.stack) - 1, self.idx + steps)
        return self.stack[self.idx]
        


# Your BrowserHistory object will be instantiated and called as such:
# obj = BrowserHistory(homepage)
# obj.visit(url)
# param_2 = obj.back(steps)
# param_3 = obj.forward(steps)