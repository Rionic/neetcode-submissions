class MinStack:

    def __init__(self):
        self.s = []
        self.mins = []
        

    def push(self, val: int) -> None:
        if not self.mins or val <= self.mins[-1]:
            self.mins.append(val)
        self.s.append(val)
        

    def pop(self) -> None:
        if self.s[-1] == self.mins[-1]:
            self.mins.pop()
        self.s.pop()

    def top(self) -> int:
        return self.s[-1]
        

    def getMin(self) -> int:
        return self.mins[-1]
        
