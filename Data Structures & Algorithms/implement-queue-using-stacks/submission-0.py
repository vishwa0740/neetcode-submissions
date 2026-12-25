class MyQueue:

    def __init__(self):
        self.l=[]
        self.m=[]
    def push(self, x: int) -> None:
        self.l.append(x)
    def pop(self) -> int:
        if not self.m:
            while self.l:
                self.m.append(self.l.pop())
        return self.m.pop()
    def peek(self) -> int:
        if not self.m:
            while self.l:
                self.m.append(self.l.pop())
        return self.m[-1]
        
    def empty(self) -> bool:
        return not self.m and not self.l


# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()